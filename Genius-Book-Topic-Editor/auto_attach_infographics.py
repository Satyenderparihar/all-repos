"""
auto_attach_infographics.py - Standalone CLI & Batch Infographic Matcher and Inserter.
Part of Genius Trading Wallah — Book Topic Content Editor.
100% Free, 100% Offline.
"""

import sys
import os
import argparse

# Ensure UTF-8 output on Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

from book_engine import BookEngine


DEFAULT_BOOK_PATHS = [
    r"D:\Antigravity - Agent\Genius_Book_Topic_Editor\Forex_Trading_Encyclopedia_Master_Clean_0.docx",
    r"C:\Users\satyanarayan verma\Downloads\Forex_Trading_Encyclopedia_Master_Clean_0.docx",
    r"C:\Users\satyanarayan verma\Downloads\Forex_Trading_Encyclopedia_Master.docx",
    r"C:\Users\satyanarayan verma\Forex_Trading_Master_Book.docx"
]

DEFAULT_INFOGRAPHICS_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "infographics"
)


def find_default_book():
    for p in DEFAULT_BOOK_PATHS:
        if os.path.exists(p):
            return p
    return None


def main():
    parser = argparse.ArgumentParser(description="Auto-attach topic infographics into Master Book DOCX.")
    parser.add_argument("--book", "-b", help="Path to Master Book DOCX file", default=None)
    parser.add_argument("--folder", "-f", help="Path to folder containing infographic images", default=None)
    parser.add_argument("--yes", "-y", help="Automatically confirm without interactive prompt", action="store_true")
    args = parser.parse_args()

    print("=" * 75)
    print("   GENIUS TRADING WALLAH — AUTO INFOGRAPHIC MATCHER & INSERTER")
    print("=" * 75)

    # 1. Resolve Book DOCX
    book_path = args.book or find_default_book()
    if not book_path or not os.path.exists(book_path):
        print("\n[ERROR] Master Book DOCX file not found!")
        print("Checked candidate paths:")
        for p in DEFAULT_BOOK_PATHS:
            print(f"  - {p}")
        print("\nPlease specify with: python auto_attach_infographics.py --book <path_to_docx>")
        sys.exit(1)

    print(f"\n[1/4] Master Book DOCX : {book_path}")

    # 2. Resolve Infographics Folder
    folder_path = args.folder or DEFAULT_INFOGRAPHICS_DIR
    if not os.path.exists(folder_path):
        os.makedirs(folder_path, exist_ok=True)

    print(f"[2/4] Infographics Folder: {folder_path}")

    # 3. Load Book Engine
    print("\nLoading book topics structure...")
    engine = BookEngine()
    engine.load_book(book_path)
    engine.wait_until_doc_ready()
    print(f"Book loaded successfully: {len(engine.topics)} topics indexed.")

    # 4. Scan & Match Images
    print(f"\nScanning images in '{folder_path}'...")
    try:
        scan_res = engine.scan_infographics_folder(folder_path)
    except Exception as e:
        print(f"[ERROR] Could not scan folder: {e}")
        sys.exit(1)

    matched = scan_res["matched"]
    unmatched = scan_res["unmatched"]
    total = scan_res["total_images"]

    print(f"Total images found : {total}")
    print(f"✓ Matched to topics: {len(matched)}")
    print(f"○ Unmatched        : {len(unmatched)}")

    if total == 0:
        print(f"\n[INFO] No image files (.png, .jpg, .jpeg, .webp, .bmp) found in:")
        print(f"       {folder_path}")
        print("\nDrop your infographic images into this folder! You can name them using:")
        print("  • Topic ID: '1.1.png', '1.24.png', '1.25.jpg'")
        print("  • Topic Title: 'Buyer और Seller क्या होते हैं.png', 'Market क्या होता है.png'")
        print("  • Combined: '1.24 Buyer और Seller.png', 'Topic 1.25.png'")
        return

    if matched:
        print("\n" + "-" * 75)
        print(f"{'STATUS':<10} | {'TOPIC ID':<9} | {'IMAGE FILENAME':<28} | {'MATCH REASON':<18}")
        print("-" * 75)
        for m in matched:
            fn = m["filename"]
            if len(fn) > 26:
                fn = fn[:23] + "..."
            print(f"{'[MATCH]':<10} | {m['topic_id']:<9} | {fn:<28} | {m['reason']:<18}")

    if unmatched:
        print("\n" + "-" * 75)
        print("UNMATCHED IMAGES (Need renaming to match book topics):")
        print("-" * 75)
        for u in unmatched:
            print(f"  [?] {u['filename']} -> (Suggestion: rename to '1.XX.png' or include Topic ID)")

    if not matched:
        print("\n[!] No images matched any book topics. Please check filenames above and try again.")
        return

    # 5. Confirmation Prompt
    if not args.yes:
        print(f"\nReady to attach {len(matched)} infographics to '{os.path.basename(book_path)}'.")
        print("An automatic safety backup will be created before saving.")
        ans = input("\nProceed with insertion? [Y/n]: ").strip().lower()
        if ans not in ["", "y", "yes"]:
            print("Operation cancelled by user.")
            return

    # 6. Perform Batch Insertion
    print("\n[3/4] Attaching infographics into book...")
    def cli_progress(pct, msg):
        sys.stdout.write(f"\rProgress: [{pct:>3}%] {msg:<50}")
        sys.stdout.flush()

    try:
        import_res = engine.batch_import_infographics(folder_path, progress_cb=cli_progress)
        print("\n")
        print("=" * 75)
        print("   SUCCESS! BATCH INFOGRAPHIC IMPORT COMPLETED")
        print("=" * 75)
        print(f"✓ Infographics Attached : {import_res['matched_count']}")
        print(f"✓ Safety Backup Saved To: {import_res['backup_path']}")
        print(f"✓ Master DOCX Updated   : {book_path}")

        stats = engine.get_statistics()
        print(f"\nOverall Book Status:")
        print(f"  • Total Topics    : {stats['total']}")
        print(f"  • With Explanation: {stats['with_explanation']}")
        print(f"  • With Infographic: {stats['with_image']}")
        print(f"  • 100% Completed  : {stats['complete']} ({stats['pct_complete']}%)")
        print("=" * 75)
    except Exception as e:
        print(f"\n\n[ERROR] Batch import failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
