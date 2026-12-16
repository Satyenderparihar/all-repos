#!/usr/bin/env python3
import os, sys, json, argparse

LEDGER_FILE = os.path.join(os.path.dirname(__file__), 'EPISODE_LEDGER.json')

TASKS_BANK = [
    {
        "title": "LADDER TO THE SUNLIGHT",
        "materials": "Loose wooden rails, pre-cut wooden rungs, wood glue, measuring tape, and mallet",
        "left_perf": "Perfectionist repeatedly measures rail lengths, levels the ground, shifts rungs side to side, and double-checks ruler alignments without fixing a single piece",
        "right_action": "Action Taker aligns two side rails, drives first rung into slot, rapidly taps second and third rungs, lifts finished sturdy ladder upright against wall, and tests the first step with a confident smile"
    },
    {
        "title": "CAMPFIRE IN THE BREEZE",
        "materials": "Dry tinder, flat stones, dry birch logs, and a flint-and-steel striker",
        "left_perf": "Perfectionist measures perimeter with stones, rearranges twigs by length, inspects dry bark under magnifier, and hesitates to strike a spark",
        "right_action": "Action Taker creates a circular stone pit, drops tinder bundle, strikes flint once with shower of sparks, blows gently into bright flame, adds dry logs, and warms his hands by the crackling fire"
    },
    {
        "title": "CANVAS ON THE EASEL",
        "materials": "Blank unprimed wooden stretchers, canvas fabric roll, staple gun, and T-square",
        "left_perf": "Perfectionist checks 90-degree square at corners ten times, slides fabric back and forth, smooths microscopic wrinkles, but never fires a single staple",
        "right_action": "Action Taker snaps four stretcher bars into rectangle, pulls canvas tight over frame, rapidly staples four sides, flips mounted canvas onto easel, and stands back ready to paint"
    },
    {
        "title": "HYDROPONIC PLANT STAND",
        "materials": "Pre-drilled bamboo poles, hemp cord, clay pots, and seedling starters",
        "left_perf": "Perfectionist levels bamboo tubes repeatedly, measures cord down to millimeter, unties and re-ties the first knot four times without mounting any plant",
        "right_action": "Action Taker lashes three bamboo poles into tripod, ties pot holders securely at three levels, slots clay pots inside, places thriving green seedlings, and smiles at the finished plant tower"
    },
    {
        "title": "STONE FOOTBRIDGE ACROSS THE STREAM",
        "materials": "River rocks, flat stepping stones, gravel bucket, and wooden tamper",
        "left_perf": "Perfectionist sorts river stones by hue, measures water depth with stick, tests every pebble's flatness, and leaves the crossing bare",
        "right_action": "Action Taker places foundational boulder into water, wedges three interlocking stones, tops with wide flat stepping slab, walks firmly across to opposite side without wet feet, and raises hand in victory"
    }
]

def load_ledger():
    if os.path.exists(LEDGER_FILE):
        try:
            with open(LEDGER_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            pass
    return {"completed_episodes": []}

def save_ledger(data):
    with open(LEDGER_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def generate_episode(ep_num, task):
    ep_str = f"{ep_num:03d}"
    prompt = f"""EPISODE {ep_str} — {task['title']}
FULL GOOGLE FLOW VIDEO PROMPT:
Minimalist 10-second fast-paced 3D animation, 9:16 vertical portrait, single continuous static elevated wide camera shot, warm beige matte studio floor, soft neutral studio lighting with natural ambient contact shadows.
At the first frame (0.0s), both projects are completely unbuilt. Show only separate loose materials and tools: {task['materials']}. No partially assembled structure, no completed object, and no prebuilt components.

CHARACTERS & WORKSPACES:
- LEFT: The Perfectionist, stylized bald male in navy-blue short-sleeved shirt and dark charcoal trousers.
- RIGHT: The Action Taker, stylized bald male in cream short-sleeved shirt and medium-brown trousers.

TIME-CODED 10-SECOND ACTION CHOREOGRAPHY:
- 0.0s–1.0s: Both characters face their separate piles of loose components. Neither project exists yet. Both reach down immediately.
- 1.0s–3.0s: Perfectionist picks up measuring tools and repeatedly tests alignment. Meanwhile, Action Taker immediately grabs the main support components and begins physical assembly.
- 3.0s–5.5s: {task['left_perf']}. Simultaneously, {task['right_action']}.
- 5.5s–7.5s: Action Taker completes the final assembly step, locks the structure, and performs a quick stability test. Perfectionist's project remains half-disassembled with loose parts scattered.
- 7.5s–9.0s: Action Taker steps back proudly beside his fully completed, sturdy, and functioning build. Perfectionist is still re-measuring a loose piece with a furrowed brow.
- 9.0s–10.0s: Stable side-by-side comparison. Left shows unfinished materials; right shows 100% completed functional project.

VISIBLE ON-SCREEN CAPTIONS:
- Top Center: MINDSET {ep_str}
- Bottom Left: PERFECTIONIST
- Bottom Right: ACTION TAKER
Bold uppercase clean sans-serif white typography with subtle drop shadow.

AUDIO TIMELINE:
Uplifting motivational instrumental piano and warm modern synth.
- 0.0s–4.0s: Gentle positive rhythmic pulse.
- 4.0s–7.5s: Driving motivational buildup matching the Action Taker's physical progress.
- 7.5s–10.0s: Uplifting musical accent and crisp, satisfying harmonic resolution. No vocals, no voiceover.

NEGATIVE CONSTRAINTS:
No photorealistic skin, no pre-built structures at 0.0s, no camera cuts, no pans, no zoom, no sharing materials between sides, no teleporting objects, no floating pieces without gravity, no cartoon squash-and-stretch exaggeration."""
    return prompt

def main():
    parser = argparse.ArgumentParser(description="3D Minimalist Mindset Engine")
    parser.add_argument('--next', action='store_true', help="Generate next unique episode")
    parser.add_argument('--batch', type=int, default=1, help="Number of episodes to generate")
    parser.add_argument('--ledger', action='store_true', help="Show completed episodes")
    args = parser.parse_args()

    ledger = load_ledger()
    ep_count = len(ledger["completed_episodes"])

    if args.ledger:
        print(f"Total episodes in ledger: {ep_count}")
        for ep in ledger["completed_episodes"]:
            print(f"- Episode {ep['id']}: {ep['title']}")
        return

    qty = args.batch if not args.next else 1
    for _ in range(qty):
        ep_count += 1
        task_idx = (ep_count - 1) % len(TASKS_BANK)
        task = TASKS_BANK[task_idx]
        prompt = generate_episode(ep_count, task)
        print(prompt)
        print("\n" + "="*70 + "\n")
        ledger["completed_episodes"].append({"id": ep_count, "title": task["title"]})
    save_ledger(ledger)

if __name__ == '__main__':
    main()
