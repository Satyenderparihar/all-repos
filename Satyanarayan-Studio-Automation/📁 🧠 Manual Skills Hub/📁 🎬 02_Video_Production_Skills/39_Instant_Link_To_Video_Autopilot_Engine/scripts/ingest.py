#!/usr/bin/env python3
"""
Fast link parser and content extractor for Google Drive, Google Docs, and web links.
"""
import sys
import re
import urllib.request
import os

def fetch_gdoc(doc_id):
    url = f"https://docs.google.com/document/d/{doc_id}/export?format=txt"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as resp:
        return resp.read().decode("utf-8", errors="ignore")

def fetch_gdrive_folder(folder_id):
    url = f"https://drive.google.com/drive/folders/{folder_id}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as resp:
        html = resp.read().decode("utf-8", errors="ignore")
    
    # Extract docs and files
    items = []
    # Search aria-labels
    labels = re.findall(r'aria-label="([^"]+)"', html)
    for l in labels:
        if any(w in l.lower() for w in ['document', 'video', 'shared', 'mp4', 'jpg', 'png']):
            items.append(l)
    
    doc_ids = re.findall(r'1[a-zA-Z0-9_\-]{30,50}', html)
    return {"labels": list(set(items)), "potential_ids": list(set(doc_ids))[:10]}

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target = sys.argv[1]
        print(f"Ingesting: {target}")
        if "document/d/" in target:
            doc_id = re.search(r'document/d/([a-zA-Z0-9_\-]+)', target).group(1)
            print("Extracted Doc Content:\n", fetch_gdoc(doc_id)[:1000])
        elif "folders/" in target:
            folder_id = re.search(r'folders/([a-zA-Z0-9_\-]+)', target).group(1)
            print("Folder Items:", fetch_gdrive_folder(folder_id))
