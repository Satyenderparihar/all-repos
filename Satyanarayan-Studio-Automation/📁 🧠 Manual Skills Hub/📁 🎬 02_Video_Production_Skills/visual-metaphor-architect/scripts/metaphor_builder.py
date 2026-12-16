#!/usr/bin/env python3
"""Visual Metaphor Architect - Conceptual Storyboarding & Analogy Engine.
Translates abstract script concepts into visceral, cinematic visual metaphors
and Google Flow / Nano Banana prompt blueprints.
"""
import argparse
import json
import re
import sys
from pathlib import Path

METAPHOR_CATALOG = {
    "inflation": [
        {"title": "The Over-Pumped Giant Red Balloon", "desc": "A massive, paper-thin red balloon floating over a city skyline, swelling dangerously as banknotes are pumped inside until it bursts into ash.", "symbolism": "Artificial currency expansion and sudden loss of purchasing power"},
        {"title": "The Melting Ice Dollar", "desc": "A ₹500 currency note made of clear melting ice resting on a hot black asphalt road under direct scorching sun.", "symbolism": "Silent decay of idle savings over time"}
    ],
    "debt": [
        {"title": "The Golden Handcuffs & Quicksand", "desc": "A person wearing a sharp suit sinking slowly into glowing black quicksand, weighed down by heavy gold chains connected to shiny credit cards.", "symbolism": "Luxurious illusion trapping consumer into compounding interest"},
        {"title": "The Infinite Hamster Wheel", "desc": "A sleek modern office hamster wheel powered by glowing credit card chips, running faster as bills pile up on the floor.", "symbolism": "Rat race driven by minimum due payments"}
    ],
    "dopamine": [
        {"title": "The Neon Skinner Box", "desc": "A lab rat pressing an illuminated glowing smartphone lever inside a dark neon chamber, receiving tiny electric sugar drops.", "symbolism": "Algorithmic behavioral conditioning and endless scroll addiction"},
        {"title": "The Tangled Neon Yarn Loop", "desc": "A human head silhouette made of clear glass with tangled glowing neon red wires looping endlessly inside in high friction.", "symbolism": "Overthinking and cognitive loop friction"}
    ],
    "compounding": [
        {"title": "The Alpine Snowball Avalanche", "desc": "A tiny snowball rolling down a pristine mountain slope, picking up snow exponentially until it turns into a colossal unstoppable avalanche.", "symbolism": "The 1% daily improvement formula over 365 days"},
        {"title": "The Bamboo Underground Root Network", "desc": "Cross-section of earth: 4 years of invisible root spread underground followed by a sudden 90-foot bamboo growth in 6 weeks.", "symbolism": "Lag time between effort and massive visible results"}
    ]
}


def architect_metaphor(concept: str) -> list:
    clean = concept.lower()
    matched = []
    
    for key, items in METAPHOR_CATALOG.items():
        if key in clean or any(w in clean for w in [key[:4]]):
            matched.extend(items)
            
    if not matched:
        # Procedural fallback for custom topics
        matched = [
            {
                "title": f"The Two-Sided Janus Mask of {concept.title()}",
                "desc": f"A classical marble Greek drama mask split down the middle: one side calm ivory, the other side cracked obsidian glowing with ember light.",
                "symbolism": f"The hidden dual nature and unseen consequence of {concept}"
            },
            {
                "title": f"The Black Box of {concept.title()}",
                "desc": f"A minimalist matte-black cube resting on dark velvet, with tiny golden clockwork gears spilling out from a hairline fracture.",
                "symbolism": f"Complex inner workings concealed behind a deceptively simple exterior"
            }
        ]

    return matched


def main():
    parser = argparse.ArgumentParser(description="Visual Metaphor Architect")
    parser.add_argument("concept", help="Abstract concept or spoken sentence")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    metaphors = architect_metaphor(args.concept)

    if args.json:
        print(json.dumps(metaphors, indent=2, ensure_ascii=False))
        return

    print("=" * 65)
    print(f"🧠 VISUAL METAPHOR ARCHITECT: CINEMATIC ANALOGIES FOR '{args.concept}'")
    print("=" * 65)
    for i, m in enumerate(metaphors, 1):
        print(f"\n🎨 [{i}] {m['title']}")
        print(f"    🎬 Visual Scene: {m['desc']}")
        print(f"    💡 Directorial Symbolism: {m['symbolism']}")
    print("\n" + "=" * 65)
    print("💡 DIRECTORIAL LAW: Never illustrate literally. Turn dry abstractions")
    print("   into visceral physical objects that convey emotional weight in 1.2s.")
    print("=" * 65)


if __name__ == "__main__":
    main()
