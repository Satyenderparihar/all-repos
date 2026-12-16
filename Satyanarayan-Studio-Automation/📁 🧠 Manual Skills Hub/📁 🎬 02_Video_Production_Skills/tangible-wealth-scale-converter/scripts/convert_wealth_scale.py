#!/usr/bin/env python3
import argparse, json

def convert_amount(amount_crore_inr):
    # Base costs in Crores INR
    aiims_cost = 1200 # ~1200 Cr per new AIIMS
    school_cost = 2.5 # ~2.5 Cr per modern school
    vande_bharat_cost = 115 # ~115 Cr per train
    ration_per_family_year = 0.00036 # 36,000 INR
    
    aiims_count = int(amount_crore_inr / aiims_cost)
    schools_count = int(amount_crore_inr / school_cost)
    trains_count = int(amount_crore_inr / vande_bharat_cost)
    families_ration = int(amount_crore_inr / ration_per_family_year)
    
    return {
        "status": "success",
        "amount_crores": amount_crore_inr,
        "spoken_analogies": [
            f"₹{amount_crore_inr:,.0f} करोड़ का मतलब? इतने पैसों से पूरे देश में {aiims_count} नए AIIMS सुपर-स्पेशलिटी अस्पताल खड़े हो सकते थे!",
            f"या फिर भारत के गांवों में {schools_count:,} हाई-टेक स्कूल बनाए जा सकते थे!",
            f"या फिर {trains_count} नई वंदे भारत ट्रेनें पटरियों पर दौड़ रही होतीं!",
            f"या {families_ration:,} गरीब परिवारों को पूरे 1 साल का मुफ्त राशन मिल सकता था!"
        ]
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert Crore amount into tangible real-world analogies.")
    parser.add_argument("--crores", "-c", type=float, default=15000.0, help="Amount in Crore INR")
    args = parser.parse_args()
    print(json.dumps(convert_amount(args.crores), indent=2))
