# -*- coding: utf-8 -*-
"""flow_safe.py: fast, parallel, paced, resumable and DUPLICATE-PROOF Google Flow image generation.

PACING (studio policy, core/flow_guard.py)
  Prompts are submitted one by one, 1.3 s apart (FLOW_GUARD_GAP). Flow generates them in PARALLEL: a new image
  starts every 1.3 s without waiting for the previous one to finish; finished images are collected continuously
  into elements/raw/<name>.<ext>. The gap is measured from Flow ACCEPTING a prompt (the bridge keeps its own queue).
  On "unusual activity" generation stops at once: the rest of the queue is cancelled, the guard pauses.

NO IMAGE IS EVER GENERATED TWICE  (flow_manifest.json)
  Every submitted prompt is recorded in the manifest BEFORE it is sent, with its prompt hash and Flow job id.
  The old generator kept job ids only in memory: when a run stopped (a flag, a crash, a timeout) Flow went on
  generating the accepted prompts, but the next run knew nothing about them and submitted them again.
  Now, at the start of every run:
    1. jobs still open from an earlier run are looked up and collected (never resubmitted)
    2. an asset whose file already exists is never regenerated (use --regen NAME to force it)
    3. two assets with an IDENTICAL prompt generate once; the second is a copy
    4. only assets with no job, a failed job, or a lost job are submitted

usage (from a project folder with ELEMENTS.tsv):
    python core/flow_safe.py                       # everything missing
    python core/flow_safe.py --only bg_london ct_rifle
    python core/flow_safe.py --regen bg_london     # throw the image away and generate it again
    python core/flow_safe.py --status              # what is done / in flight / failed
    python core/flow_safe.py --model "Nano Banana Pro"
ELEMENTS.tsv: kind bg -> 16:9 (or aspect_ratio column), prop/sheet -> 1:1, video rows are skipped.
"""

import argparse, csv, hashlib, json, os, shutil, sys, time, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flow_guard as fg  # noqa: E402

MCP_URL = os.environ.get("FLOW_MCP_URL", "http://127.0.0.1:8865/mcp?extension=google-flow")
DEVICE_ID = os.environ.get("FLOW_DEVICE_ID", "")
if not DEVICE_ID:
    try:
        cfg_path = os.path.expanduser("~/.gemini/config/mcp_config.json")
        if os.path.exists(cfg_path):
            with open(cfg_path, encoding="utf-8") as f:
                cfg = json.load(f)
                DEVICE_ID = cfg.get("mcpServers", {}).get("google_flow_mcp", {}).get("headers", {}).get("X-Device-Id", "")
    except Exception:
        pass
if not DEVICE_ID:
    DEVICE_ID = "16618678780509b1"
RAW_DIR = "elements/raw"
MANIFEST = "flow_manifest.json"
LOG = "flow_safe.log"


def log(msg):
    line = time.strftime("%H:%M:%S ") + msg
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def call(tool, args, timeout=300):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                       "params": {"name": tool, "arguments": args}}).encode()
    req = urllib.request.Request(MCP_URL, data=body, headers={
        "X-Device-Id": DEVICE_ID, "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read().decode("utf-8")
    if raw.lstrip().startswith("event:") or "\ndata:" in raw:  # SSE framing
        raw = next(l[5:] for l in raw.splitlines() if l.startswith("data:"))
    resp = json.loads(raw)
    if "error" in resp:
        raise RuntimeError(resp["error"])
    text = "".join(c.get("text", "") for c in resp["result"].get("content", []))
    try:
        return json.loads(text)
    except ValueError:
        return text


def as_list(res):
    return res if isinstance(res, list) else [res]


def done_path(name):
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        p = os.path.join(RAW_DIR, name + ext)
        if os.path.exists(p):
            return p
    return None


def phash(row, model):
    return hashlib.sha1(f"{row['prompt']}|{row['aspect']}|{model}".encode("utf-8")).hexdigest()[:16]


class Manifest:
    """name -> {hash, job, status: inflight|done|failed|dup|lost, file, error, t}. Saved after every change."""

    def __init__(self, path=MANIFEST):
        self.path = path
        self.jobs = {}
        if os.path.exists(path):
            try:
                self.jobs = json.load(open(path, encoding="utf-8")).get("jobs", {})
            except ValueError:
                log(f"⚠ {path} unreadable; starting a fresh manifest (existing images are still never regenerated)")

    def save(self):
        tmp = self.path + ".tmp"
        json.dump({"jobs": self.jobs}, open(tmp, "w", encoding="utf-8"), indent=1)
        os.replace(tmp, self.path)

    def set(self, name, **kw):
        e = self.jobs.setdefault(name, {})
        e.update(kw, t=int(time.time()))
        self.save()

    def status(self, name):
        return self.jobs.get(name, {}).get("status")


class Run:
    def __init__(self, a, man, followers):
        self.a, self.man, self.followers = a, man, followers      # followers: prompt hash -> [rows with identical prompt]
        self.made = 0
        self.flagged = False
        self.name_of_job = {e["job"]: n for n, e in man.jobs.items() if e.get("status") == "inflight" and e.get("job")}

    # ---------------------------------------------------------------- collecting
    def _finish(self, name, src):
        dst = os.path.join(RAW_DIR, name + (os.path.splitext(src)[1] or ".jpg"))
        shutil.copy(src, dst)
        self.man.set(name, status="done", file=dst)
        self.made += 1
        fg.record_ok()
        log(f"  ✓ {name}  ({self.made} done)")
        for twin in self.followers.get(self.man.jobs[name].get("hash"), []):      # identical prompt: copy, don't regenerate
            if twin["name"] != name and not done_path(twin["name"]):
                d2 = os.path.join(RAW_DIR, twin["name"] + os.path.splitext(dst)[1])
                shutil.copy(dst, d2)
                self.man.set(twin["name"], status="dup", file=d2, hash=self.man.jobs[name].get("hash"), dup_of=name)
                log(f"  ✓ {twin['name']}  (identical prompt: copied from {name})")

    def collect(self, wait=0):
        if not self.name_of_job:
            return
        ids = list(self.name_of_job)
        try:
            jobs = as_list(call("flow_get_job", {"job_ids": ids, "wait_seconds": wait}))
        except Exception as ex:
            log(f"  … could not read job status ({ex}); will retry")
            return
        seen = set()
        for j in jobs:
            if not isinstance(j, dict):
                continue
            jid = j.get("job_id")
            name = self.name_of_job.get(jid)
            if name is None:
                continue
            seen.add(jid)
            st = j.get("status")
            if st == "done":
                if j.get("files"):
                    self._finish(name, j["files"][0]["path"])
                    del self.name_of_job[jid]
                else:
                    del self.name_of_job[jid]
                    self.man.set(name, status="failed", error="done without files")
                    log(f"  ✗ {name} finished without files")
            elif st in ("cancelled", "canceled"):
                del self.name_of_job[jid]
                err = str(j.get("error") or "cancelled")
                self.man.set(name, status="cancelled", error=err[:140])
                log(f"  - {name} cancelled: {err[:140]}")
            elif st == "failed":
                err = str(j.get("error") or j.get("stage"))
                del self.name_of_job[jid]
                if fg.is_flag(err):
                    self.man.set(name, status="failed", error="unusual activity")
                    self.flag(name)
                else:
                    self.man.set(name, status="failed", error=err[:140])
                    log(f"  ✗ {name} failed: {err[:140]}")
        for jid in set(ids) - seen:                      # the bridge no longer knows this job
            name = self.name_of_job.pop(jid)
            self.man.set(name, status="lost")
            log(f"  ? {name}: job {jid} is unknown to the bridge; it will be submitted again")

    def flag(self, name):
        if not self.flagged:
            self.flagged = True
            fg.record_flag()
            log(f"⚠ Flow reported UNUSUAL ACTIVITY (on {name}). Stopping: cancelling the queue, nothing more is sent.")
            try:
                call("flow_cancel", {})
            except Exception:
                pass

    # ---------------------------------------------------------------- submitting
    def submit(self, row, h):
        """Record, send ONE prompt, wait until Flow accepted it. Returns False on a flag."""
        self.man.set(row["name"], hash=h, status="inflight", job=None)          # recorded BEFORE sending
        args = {"prompt": row["prompt"], "aspect_ratio": row["aspect"], "model": self.a.model, "count": 1, "wait_seconds": 0}
        if row.get("ref") and done_path(row["ref"]):          # character consistency: generate WITH the master image
            args["references"] = [os.path.abspath(done_path(row["ref"]))]
        if self.a.project_id:
            args["project_id"] = self.a.project_id
        j = as_list(call("flow_generate_image", args))[0]
        jid = j.get("job_id")
        self.man.set(row["name"], job=jid)
        self.name_of_job[jid] = row["name"]
        deadline = time.time() + 90
        while True:
            st, err = j.get("status"), str(j.get("error") or "")
            if st == "failed":
                self.name_of_job.pop(jid, None)
                if fg.is_flag(err):
                    self.man.set(row["name"], status="failed", error="unusual activity")
                    self.flag(row["name"])
                    return False
                self.man.set(row["name"], status="failed", error=err[:140])
                log(f"  ✗ {row['name']} failed on submit: {err[:140]}")
                return True
            if j.get("submitted") or st == "done":
                break
            if time.time() > deadline:
                log(f"  … {row['name']}: not accepted after 90s; it stays in flight (never resubmitted)")
                break
            time.sleep(0.25)
            j = as_list(call("flow_get_job", {"job_id": jid, "wait_seconds": 0}))[0]
        fg.mark_submitted()            # the gap is measured from Flow's acceptance
        return True


def main():
    ap = argparse.ArgumentParser(description="Parallel, paced, duplicate-proof Google Flow image generator")
    ap.add_argument("--elements", default="ELEMENTS.tsv")
    ap.add_argument("--only", nargs="*", help="generate just these names")
    ap.add_argument("--regen", nargs="*", help="delete these images and generate them again")
    ap.add_argument("--status", action="store_true", help="show done / in flight / failed and exit")
    ap.add_argument("--model", default="Nano Banana 2 Lite")
    ap.add_argument("--project-id", default=None)
    ap.add_argument("--wait", type=int, default=900, help="seconds to wait for in-flight images at the end")
    a = ap.parse_args()

    os.makedirs(RAW_DIR, exist_ok=True)
    with open(a.elements, encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    vids = [r["name"] for r in rows if r.get("kind") == "video"]
    rows = [r for r in rows if r.get("kind") != "video"]
    for r in rows:
        r["name"] = r.get("name") or r["id"]
        r["aspect"] = r.get("aspect_ratio") or ("16:9" if r.get("kind") == "bg" else "1:1")
        r["ref"] = (r.get("ref") or "").strip()
    man = Manifest()

    if a.regen:
        for n in a.regen:
            p = done_path(n)
            if p:
                os.remove(p)
            man.jobs.pop(n, None)
            log(f"regenerating {n}")
        man.save()
    if a.only:
        rows = [r for r in rows if r["name"] in a.only]

    if a.status:
        c = {}
        for r in rows:
            s = "done" if done_path(r["name"]) else (man.status(r["name"]) or "todo")
            c[s] = c.get(s, 0) + 1
        print(f"{len(rows)} images: " + ", ".join(f"{v} {k}" for k, v in sorted(c.items())) + (f"  ({len(vids)} video shot(s) skipped)" if vids else ""))
        return
    if vids:
        log(f"skipping {len(vids)} video shot(s) (videos cost credits; generate them explicitly)")
    if fg.status()["paused"]:
        sys.exit("Flow guard is PAUSED after an unusual-activity report. Check Flow in the browser, then "
                 "`python studio.py guard reset` and run this again.")
    st = call("flow_status", {})
    if isinstance(st, dict) and not st.get("logged_in", True):
        sys.exit("Flow is not logged in -- sign in to Flow in the browser and re-run.")

    # ---- decide what to generate: never anything that exists, is in flight, or repeats another prompt
    pending, followers, inflight_names, copied = [], {}, [], 0
    done_by_hash = {e.get("hash"): n for n, e in man.jobs.items() if e.get("status") in ("done", "dup") and done_path(n)}
    inflight_by_hash = {e.get("hash"): n for n, e in man.jobs.items() if e.get("status") == "inflight" and e.get("job")}
    leaders = {}
    for r in rows:
        h = phash(r, a.model)
        r["h"] = h
        if done_path(r["name"]):
            if man.status(r["name"]) not in ("done", "dup"):
                man.set(r["name"], hash=h, status="done", file=done_path(r["name"]))
            continue
        if man.status(r["name"]) == "inflight" and man.jobs[r["name"]].get("job"):
            inflight_names.append(r["name"])
            continue
        twin = done_by_hash.get(h)
        if twin and twin != r["name"]:
            dst = os.path.join(RAW_DIR, r["name"] + os.path.splitext(done_path(twin))[1])
            shutil.copy(done_path(twin), dst)
            man.set(r["name"], hash=h, status="dup", file=dst, dup_of=twin)
            copied += 1
            log(f"  ✓ {r['name']}  (identical prompt to {twin}: copied, not regenerated)")
            continue
        if h in inflight_by_hash and inflight_by_hash[h] != r["name"]:      # twin of a job still generating: wait, then copy
            followers.setdefault(h, []).append(r)
            continue
        if h in leaders:
            followers.setdefault(h, []).append(r)
            continue
        leaders[h] = r
        pending.append(r)
    done_n = sum(1 for r in rows if done_path(r["name"]))
    log(f"{done_n} already done, {len(inflight_names)} still in flight from an earlier run, {copied} copied from identical prompts, "
        f"{len(pending)} to generate (parallel, {fg.GAP:g}s apart)")

    run = Run(a, man, followers)
    # ---- 1. collect what an earlier run left in flight (never resubmit it)
    if run.name_of_job:
        log(f"collecting {len(run.name_of_job)} job(s) from an earlier run ...")
        t_end = time.time() + 120
        while run.name_of_job and time.time() < t_end:
            run.collect(20)
        for n in list(run.name_of_job.values()):
            log(f"  … {n} is still generating; it is kept in flight")
        lost = [r for r in rows if man.status(r["name"]) in ("lost",) and not done_path(r["name"])]
        for r in lost:                                          # jobs the bridge forgot: safe to submit again
            if r not in pending and r["h"] not in leaders:
                leaders[r["h"]] = r
                pending.append(r)

    # ---- 2. submit the rest, one every GAP seconds, collecting as we go
    # rows that reference another image (character poses -> their master) go after everything else, so the
    # master is already generating; each one waits for its master file before it is sent.
    pending.sort(key=lambda r: 1 if r.get("ref") else 0)
    for k, row in enumerate(pending, 1):
        if run.flagged or not fg.acquire(1):
            break
        if done_path(row["name"]):
            continue
        if row.get("ref") and not done_path(row["ref"]):
            log(f"  … {row['name']}: waiting for its reference {row['ref']} (same-character consistency)")
            t_ref = time.time() + 300
            while not done_path(row["ref"]) and time.time() < t_ref and not run.flagged:
                run.collect(15)
            if not done_path(row["ref"]):
                log(f"  ⚠ {row['name']}: reference {row['ref']} not ready -- skipped (re-run generate after it exists)")
                continue
        try:
            if not run.submit(row, row["h"]):
                break
        except Exception as ex:
            man.set(row["name"], status="failed", error=f"bridge error: {ex}"[:140])
            log(f"  ✗ {row['name']}: bridge error {ex}")
        if k % 6 == 0:
            run.collect(0)
    # ---- 3. wait for the parallel jobs to finish
    t_end = time.time() + a.wait
    while run.name_of_job and time.time() < t_end and not run.flagged:
        run.collect(30)
    if run.flagged:                                              # drain whatever Flow already accepted, once, without sending more
        run.collect(5)

    missing = [r["name"] for r in rows if not done_path(r["name"])]
    still = [n for n in missing if man.status(n) == "inflight"]
    log(f"finished: {run.made} generated this run, {len(missing)} not done yet"
        + (f" ({len(still)} still generating on Flow: run again later to collect them, they will NOT be resubmitted)" if still else "")
        + (" -- re-run to continue" if missing and not still else ""))
    if run.flagged:
        log("Generation was STOPPED by an unusual-activity report. Resume later with `python studio.py generate`.")
    sys.exit(2 if run.flagged else (1 if missing else 0))


if __name__ == "__main__":
    main()
