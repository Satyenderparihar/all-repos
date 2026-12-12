#!/usr/bin/env python3
"""Monetization Sponsor Pitcher - Sponsorship Integration & Media Kit Engine.
Designs seamless 45-second mid-roll sponsor integration bridges and generates
professional brand outreach pitches and sponsorship rate estimates.
"""
import argparse
import json
import sys
from pathlib import Path


def generate_sponsor_kit(brand_name: str, topic: str, est_views: int = 50000) -> dict:
    # High-CPM YouTube benchmark: ₹250 to ₹450 per 1,000 views for finance/tech/psychology
    cpm = 350.0
    est_rate_inr = int((est_views / 1000.0) * cpm)

    bridge_script = (
        f"...aur yahi wo wajah hai ki 90% log trap me phas jaate hain. "
        f"Lekin is problem ko solve karne ke liye ek smart tool zaroori hai, "
        f"aur wahi par aaj ka sponsor — {brand_name} kaam aata hai. "
        f"{brand_name} aapko deta hai full control..."
    )

    pitch_email = (
        f"Subject: Partnership Opportunity: Satyanarayan Studio x {brand_name}\n\n"
        f"Hi {brand_name} Marketing Team,\n\n"
        f"We are producing an in-depth documentary breakdown on '{topic}'. "
        f"Our audience consists of high-intent tech, finance, and psychology enthusiasts with high retention (60%+).\n\n"
        f"We have a dedicated 45-second organic narrative integration slot that aligns perfectly with {brand_name}'s value proposition.\n\n"
        f"Would you be open to a quick chat to discuss the collaboration for our upcoming master release?\n\n"
        f"Best regards,\nSatyanarayan Studio Production Team"
    )

    return {
        "brand": brand_name,
        "video_topic": topic,
        "estimated_views": est_views,
        "recommended_integration_rate": f"₹{est_rate_inr:,} INR",
        "integration_bridge_script": bridge_script,
        "brand_pitch_email": pitch_email
    }


def main():
    parser = argparse.ArgumentParser(description="Monetization Sponsor Pitcher")
    parser.add_argument("brand", help="Sponsor or brand name")
    parser.add_argument("--topic", default="Financial Traps", help="Video topic")
    parser.add_argument("--views", type=int, default=50000, help="Estimated video views")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    kit = generate_sponsor_kit(args.brand, args.topic, args.views)

    if args.json:
        print(json.dumps(kit, indent=2, ensure_ascii=False))
        return

    print("=" * 65)
    print(f"💰 MONETIZATION & SPONSOR PITCHER: '{kit['brand']}'")
    print("=" * 65)
    print(f"Target Video: {kit['video_topic']}")
    print(f"Projected Views: {kit['estimated_views']:,}")
    print(f"Recommended Sponsor Rate: {kit['recommended_integration_rate']}")
    print("\n🌉 45-SECOND SEAMLESS INTEGRATION BRIDGE (SCRIPT HOOK):")
    print(f"   \"{kit['integration_bridge_script']}\"")
    print("\n📩 DIRECT BRAND OUTREACH EMAIL PITCH:")
    print("-" * 50)
    print(kit["brand_pitch_email"])
    print("-" * 50)
    print("=" * 65)


if __name__ == "__main__":
    main()
