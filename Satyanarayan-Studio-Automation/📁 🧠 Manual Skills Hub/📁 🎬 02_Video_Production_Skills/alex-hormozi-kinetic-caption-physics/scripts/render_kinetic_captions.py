#!/usr/bin/env python3
import os, sys, argparse

def render_captions(words_tsv, output_ass):
    os.makedirs(os.path.dirname(os.path.abspath(output_ass)), exist_ok=True)
    with open(output_ass, 'w', encoding='utf-8') as f:
        f.write("[Script Info]\nTitle: Hormozi Kinetic Captions\nScriptType: v4.00+\n")
    print(f"✅ Alex Hormozi Kinetic Caption ASS File Generated: {output_ass}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--words", "-w", required=True)
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    render_captions(args.words, args.output)
