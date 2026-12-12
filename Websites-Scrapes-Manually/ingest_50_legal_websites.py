import os
import json
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "💾 websites_database.json")
GUIDE_FILE = os.path.join(BASE_DIR, "📝 50_Legal_Websites_That_Look_Illegal_Curated_Guide.md")
README_FILE = os.path.join(BASE_DIR, "README.md")

CURATED_LIST = [
    {
        "num": 1,
        "name": "Cobalt Tools",
        "url": "https://cobalt.tools",
        "website_type": "Universal Media Downloader",
        "category": "⬇️ Video & Media Downloaders",
        "pricing": "Free",
        "description": "Save what you love. Ad-free, tracker-free, zero BS downloader for YouTube, Instagram, TikTok, Reddit, Twitter, and more."
    },
    {
        "num": 2,
        "name": "Photopea",
        "url": "https://photopea.com",
        "website_type": "Online Photoshop Alternative",
        "category": "🎨 Design & Creator Tools",
        "pricing": "Free",
        "description": "Free online photo and graphics editor supporting PSD, AI, XCF, Sketch, XD, and RAW formats directly in your browser."
    },
    {
        "num": 3,
        "name": "Temp Mail",
        "url": "https://temp-mail.org",
        "website_type": "Disposable Temporary Email",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free",
        "description": "Instant disposable temporary email address to protect your personal inbox from spam, advertising mailings, and malware."
    },
    {
        "num": 4,
        "name": "TinyWow",
        "url": "https://tinywow.com",
        "website_type": "Multi-Tool Suite (PDF & Media)",
        "category": "📄 PDF & Document Utilities",
        "pricing": "Free",
        "description": "100+ free online tools for PDF editing, video trimming, image conversion, background removal, and AI write helpers."
    },
    {
        "num": 5,
        "name": "Internet Archive (Wayback Machine)",
        "url": "https://archive.org",
        "website_type": "Digital Web Archive & Library",
        "category": "🌐 General Curated Tools",
        "pricing": "Free",
        "description": "Non-profit library of millions of free books, movies, software, music, websites, and historical digital artifacts."
    },
    {
        "num": 6,
        "name": "Library Genesis (LibGen)",
        "url": "https://libgen.li",
        "website_type": "Free Academic Textbooks & Books",
        "category": "🎓 Free Courses & Learning Platforms",
        "pricing": "Free",
        "description": "Massive open-access repository for millions of scientific textbooks, monographs, and scholarly articles."
    },
    {
        "num": 7,
        "name": "Sci-Hub",
        "url": "https://sci-hub.al",
        "website_type": "Open Access Research Papers",
        "category": "🎓 Free Courses & Learning Platforms",
        "pricing": "Free",
        "description": "Providing free, unrestricted access to millions of research papers, journals, and scientific literature."
    },
    {
        "num": 8,
        "name": "AlternativeTo",
        "url": "https://alternativeto.net",
        "website_type": "Software Alternative Recommendation Engine",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free",
        "description": "Crowdsourced software recommendation platform to find free, open-source, and freemium alternatives to paid apps."
    },
    {
        "num": 9,
        "name": "JustWatch",
        "url": "https://justwatch.com",
        "website_type": "Global Streaming Guide & OTT Finder",
        "category": "📺 Global TV & Media Discovery",
        "pricing": "Free",
        "description": "The streaming guide for movies and TV shows across Netflix, Prime Video, Disney+, Apple TV+, and 100+ OTT services."
    },
    {
        "num": 10,
        "name": "Project Gutenberg",
        "url": "https://gutenberg.org",
        "website_type": "Public Domain Classic eBooks",
        "category": "🎓 Free Courses & Learning Platforms",
        "pricing": "Free",
        "description": "Library of over 70,000 free classic eBooks with expired copyrights, formatted for Kindle, ePub, and browser reading."
    },
    {
        "num": 11,
        "name": "PDF Drive",
        "url": "https://pdfdrive.com",
        "website_type": "Free PDF Search Engine & Library",
        "category": "📄 PDF & Document Utilities",
        "pricing": "Free",
        "description": "Search engine for PDF files with millions of free eBooks, manuals, tutorials, and academic documents."
    },
    {
        "num": 12,
        "name": "Open Culture",
        "url": "https://openculture.com",
        "website_type": "Free University Courses & Cultural Media",
        "category": "🎓 Free Courses & Learning Platforms",
        "pricing": "Free",
        "description": "Curated free educational media: 1,700+ free online courses from top universities (Stanford, Harvard, Oxford), audio books, and movies."
    },
    {
        "num": 13,
        "name": "Wolfram Alpha",
        "url": "https://wolframalpha.com",
        "website_type": "Computational Knowledge Engine",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free + Paid",
        "description": "Computational intelligence engine computing expert-level answers using dynamic algorithms, mathematics, science, and structured data."
    },
    {
        "num": 14,
        "name": "Remove.bg",
        "url": "https://remove.bg",
        "website_type": "AI Image Background Remover",
        "category": "🎨 Design & Creator Tools",
        "pricing": "Free + Paid",
        "description": "100% automatic AI background removal from images in 5 seconds with zero clicks."
    },
    {
        "num": 15,
        "name": "Cleanup.pictures",
        "url": "https://cleanup.pictures",
        "website_type": "AI Object & Watermark Inpainting",
        "category": "🎨 Design & Creator Tools",
        "pricing": "Free + Paid",
        "description": "AI-powered inpainting tool to remove unwanted objects, people, blemishes, or text from photos with studio quality."
    },
    {
        "num": 16,
        "name": "Unscreen",
        "url": "https://unscreen.com",
        "website_type": "AI Video Background Remover",
        "category": "🎨 Design & Creator Tools",
        "pricing": "Free + Paid",
        "description": "Remove video background 100% automatically without green screens; export as GIF, MP4, or PNG sequences."
    },
    {
        "num": 17,
        "name": "Squoosh",
        "url": "https://squoosh.app",
        "website_type": "Advanced Web Image Compression",
        "category": "🎨 Design & Creator Tools",
        "pricing": "Free",
        "description": "Google Chrome Labs browser-based image compression and conversion tool supporting WebP, AVIF, MozJPEG, and PNG."
    },
    {
        "num": 18,
        "name": "Excalidraw",
        "url": "https://excalidraw.com",
        "website_type": "Virtual Hand-Drawn Whiteboard",
        "category": "🎨 Design & Creator Tools",
        "pricing": "Free",
        "description": "Virtual collaborative whiteboard tool that lets you easily sketch hand-drawn feel architecture diagrams and workflows."
    },
    {
        "num": 19,
        "name": "Carbon",
        "url": "https://carbon.now.sh",
        "website_type": "Aesthetic Code Screenshot Generator",
        "category": "💻 Coding & Developer Platforms",
        "pricing": "Free",
        "description": "Create and share beautiful images of your source code with custom themes, fonts, window frames, and syntaxes."
    },
    {
        "num": 20,
        "name": "Ray.so",
        "url": "https://ray.so",
        "website_type": "Gradient Code Screenshot Maker",
        "category": "💻 Coding & Developer Platforms",
        "pricing": "Free",
        "description": "Create beautiful, shareable code snippets with stylish dark-mode gradient backdrops and modern typography."
    },
    {
        "num": 21,
        "name": "Flightradar24",
        "url": "https://flightradar24.com",
        "website_type": "Real-Time Live Flight Tracker",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free + Paid",
        "description": "World's most popular flight tracker showing real-time aircraft traffic on detailed interactive global radar maps."
    },
    {
        "num": 22,
        "name": "CamelCamelCamel",
        "url": "https://camelcamelcamel.com",
        "website_type": "Amazon Price Tracker & History",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free",
        "description": "Free Amazon price tracker monitoring millions of products with historical price charts and instant price drop alerts."
    },
    {
        "num": 23,
        "name": "Have I Been Pwned",
        "url": "https://haveibeenpwned.com",
        "website_type": "Data Breach & Password Leak Checker",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free",
        "description": "Security resource created by Troy Hunt allowing you to check if your email address or password has been exposed in a data breach."
    },
    {
        "num": 24,
        "name": "VirusTotal",
        "url": "https://virustotal.com",
        "website_type": "Multi-Antivirus File & URL Scanner",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free",
        "description": "Analyze suspicious files, domains, IPs, and URLs through 70+ antivirus scanners and blacklist engines to detect malware."
    },
    {
        "num": 25,
        "name": "Privnote",
        "url": "https://privnote.com",
        "website_type": "Self-Destructing Notes",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free",
        "description": "Send confidential notes over the internet that will decrypt and self-destruct automatically once they are read."
    },
    {
        "num": 26,
        "name": "File.io",
        "url": "https://file.io",
        "website_type": "Ephemeral File Sharing",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free + Paid",
        "description": "Convenient, anonymous, and secure temporary file sharing that automatically purges files forever immediately upon download."
    },
    {
        "num": 27,
        "name": "Archive.ph",
        "url": "https://archive.ph",
        "website_type": "Permanent Webpage Archiver & Paywall Reader",
        "category": "🌐 General Curated Tools",
        "pricing": "Free",
        "description": "Time capsule for web pages capturing high-fidelity unalterable snapshots of articles and web pages even if the original disappears."
    },
    {
        "num": 28,
        "name": "AccountKiller",
        "url": "https://accountkiller.com",
        "website_type": "Online Privacy & Account Deletion Guides",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free",
        "description": "Step-by-step direct links and instructions to permanently delete and anonymize your accounts across hundreds of websites."
    },
    {
        "num": 29,
        "name": "Radio Garden",
        "url": "https://radio.garden",
        "website_type": "Live Global Radio Globe Map",
        "category": "📻 Online Radio & Interactive Maps",
        "pricing": "Free",
        "description": "Explore live radio stations worldwide by rotating a 3D satellite globe and tuning into local city frequencies."
    },
    {
        "num": 30,
        "name": "Tunefind",
        "url": "https://tunefind.com",
        "website_type": "TV & Movie Soundtrack Finder",
        "category": "🎵 Music & Audio Streaming",
        "pricing": "Free",
        "description": "Identify exact songs featured in TV show episodes, movies, and video games with scene descriptions and music links."
    },
    {
        "num": 31,
        "name": "Music For Programming",
        "url": "https://musicforprogramming.net",
        "website_type": "Deep Focus Ambient Audio",
        "category": "🎵 Music & Audio Streaming",
        "pricing": "Free",
        "description": "Curated series of instrumental, ambient, and drone music mixes designed to stimulate focus and eliminate cognitive distractions during coding."
    },
    {
        "num": 32,
        "name": "MyNoise",
        "url": "https://mynoise.net",
        "website_type": "Interactive Soundscapes & White Noise",
        "category": "🎵 Music & Audio Streaming",
        "pricing": "Free + Paid",
        "description": "Customizable sound machines, binaural beats, natural acoustic atmospheres, and noise generators tailored for focus and relaxation."
    },
    {
        "num": 33,
        "name": "Anna's Archive",
        "url": "https://annasarchive.org",
        "website_type": "Universal Shadow Library Search Engine",
        "category": "🎓 Free Courses & Learning Platforms",
        "pricing": "Free",
        "description": "Comprehensive open-source search engine aggregating data from Sci-Hub, Library Genesis, Z-Library, and DuXiu into one universal index."
    },
    {
        "num": 34,
        "name": "Elicit",
        "url": "https://elicit.com",
        "website_type": "AI Research Assistant",
        "category": "🤖 AI & Machine Learning Tools",
        "pricing": "Free + Paid",
        "description": "AI-powered research assistant that automates literature reviews, finds relevant papers, and extracts structured key findings."
    },
    {
        "num": 35,
        "name": "Consensus",
        "url": "https://consensus.app",
        "website_type": "AI Scientific Consensus Engine",
        "category": "🤖 AI & Machine Learning Tools",
        "pricing": "Free + Paid",
        "description": "Search engine utilizing language models to extract peer-reviewed scientific consensus answers to empirical questions."
    },
    {
        "num": 36,
        "name": "Connected Papers",
        "url": "https://connectedpapers.com",
        "website_type": "Visual Academic Literature Graphs",
        "category": "🎓 Free Courses & Learning Platforms",
        "pricing": "Free + Paid",
        "description": "Visual tool to help researchers and scientists discover, visualize, and explore interconnected academic research papers in a topological graph."
    },
    {
        "num": 37,
        "name": "Semantic Scholar",
        "url": "https://semanticscholar.org",
        "website_type": "AI-Powered Academic Search Engine",
        "category": "🎓 Free Courses & Learning Platforms",
        "pricing": "Free",
        "description": "Free, AI-driven research tool created by the Allen Institute for AI to find significant scientific papers and influential citations."
    },
    {
        "num": 38,
        "name": "SciSpace",
        "url": "https://scispace.com",
        "website_type": "Interactive AI Research Paper Explainer",
        "category": "🤖 AI & Machine Learning Tools",
        "pricing": "Free + Paid",
        "description": "AI workspace to understand complex research papers, highlight technical math/diagrams, and get instant explanations in plain English."
    },
    {
        "num": 39,
        "name": "Summarize.tech",
        "url": "https://summarize.tech",
        "website_type": "AI YouTube Video Summarizer",
        "category": "🤖 AI & Machine Learning Tools",
        "pricing": "Free",
        "description": "AI-powered summarizer that breaks down long YouTube videos, podcasts, and lectures into structured timestamped key points."
    },
    {
        "num": 40,
        "name": "Phind",
        "url": "https://phind.com",
        "website_type": "AI Search Engine for Developers",
        "category": "💻 Coding & Developer Platforms",
        "pricing": "Free + Paid",
        "description": "Intelligent developer-centric answer engine tailored to solve coding queries with verified technical citations and code snippets."
    },
    {
        "num": 41,
        "name": "Regex101",
        "url": "https://regex101.com",
        "website_type": "Interactive Regular Expression Tester",
        "category": "💻 Coding & Developer Platforms",
        "pricing": "Free",
        "description": "Online regular expression debugger with real-time syntax highlighting, regex breakdown, substitution testing, and cheat sheets."
    },
    {
        "num": 42,
        "name": "CodeBeautify",
        "url": "https://codebeautify.org",
        "website_type": "Code Formatter, Validator & Converter",
        "category": "💻 Coding & Developer Platforms",
        "pricing": "Free",
        "description": "Free online web tools to beautify, format, validate, minify, and convert JSON, XML, HTML, CSS, JavaScript, and data structures."
    },
    {
        "num": 43,
        "name": "ExplainShell",
        "url": "https://explainshell.com",
        "website_type": "Linux Terminal Command Explainer",
        "category": "💻 Coding & Developer Platforms",
        "pricing": "Free",
        "description": "Match terminal command-line arguments to man pages to visually explain what every single command and flag actually does."
    },
    {
        "num": 44,
        "name": "Tldraw",
        "url": "https://tldraw.com",
        "website_type": "Infinite Canvas & Collaborative Drawing",
        "category": "🎨 Design & Creator Tools",
        "pricing": "Free",
        "description": "Collaborative digital whiteboard and infinite canvas tool designed for fast sketching, wireframing, and diagramming."
    },
    {
        "num": 45,
        "name": "Downdetector",
        "url": "https://downdetector.com",
        "website_type": "Real-Time Service Outage Monitor",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free",
        "description": "Real-time status tracker providing crowd-sourced outage information for telecom, internet providers, banks, and online services."
    },
    {
        "num": 46,
        "name": "TinEye",
        "url": "https://tineye.com",
        "website_type": "Reverse Image Search Engine",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free",
        "description": "Dedicated reverse image search and recognition engine to find original sources, higher resolutions, and where an image appears online."
    },
    {
        "num": 47,
        "name": "Fast.com",
        "url": "https://fast.com",
        "website_type": "Minimalist Internet Speed Test",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free",
        "description": "Ad-free, simple, and lightning-fast broadband speed test powered by Netflix server infrastructure."
    },
    {
        "num": 48,
        "name": "Smallpdf",
        "url": "https://smallpdf.com",
        "website_type": "All-in-One Online PDF Suite",
        "category": "📄 PDF & Document Utilities",
        "pricing": "Free + Paid",
        "description": "Online PDF suite to compress, convert, merge, split, electronically sign, and edit PDF documents seamlessly."
    },
    {
        "num": 49,
        "name": "iLovePDF",
        "url": "https://ilovepdf.com",
        "website_type": "Complete PDF Management Hub",
        "category": "📄 PDF & Document Utilities",
        "pricing": "Free + Paid",
        "description": "Every tool you need to work with PDFs in one place: merge, split, compress, convert Office to PDF, unlock, and watermark."
    },
    {
        "num": 50,
        "name": "10 Minute Mail",
        "url": "https://10minutemail.com",
        "website_type": "10-Minute Disposable Email",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free",
        "description": "Secure temporary email that automatically self-destructs after 10 minutes to bypass sign-ups without leaking your real email."
    },
    {
        "num": 51,
        "name": "Filebin",
        "url": "https://filebin.net",
        "website_type": "Temporary File Upload & APK Sharing",
        "category": "🛠️ Web Utilities & Productivity",
        "pricing": "Free",
        "description": "Convenient file-sharing service to upload files or APKs without account creation, expiring automatically after a set period."
    },
    {
        "num": 52,
        "name": "OsunHive Curated Lists",
        "url": "https://www.osunhive.name.ng",
        "website_type": "Curated Tech & Resource Lists",
        "category": "🌐 General Curated Tools",
        "pricing": "Free",
        "description": "Community collection of tech tips, verified methods, and useful internet links."
    }
]

def main():
    print("Loading database...")
    with open(DB_FILE, 'r', encoding='utf-8') as f:
        db = json.load(f)
    print(f"Current database: {len(db)} websites")
    
    added_count = 0
    updated_count = 0
    
    for item in CURATED_LIST:
        key = item["url"].replace("https://", "").replace("http://", "").rstrip("/")
        if key.startswith("www."):
            key = key[4:]
        
        is_new = key not in db
        rec = {
            "key": key,
            "name": item["name"],
            "website_type": item["website_type"],
            "url": item["url"],
            "category": item["category"],
            "pricing": item["pricing"],
            "description": item["description"],
            "source": "50 Websites That Look Illegal Curated List",
            "priority": 10,
            "added_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "updated_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        db[key] = rec
        if is_new:
            added_count += 1
        else:
            updated_count += 1
            
    print(f"Ingested: {added_count} new websites added, {updated_count} updated. Total: {len(db)}")
    
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(db, f, indent=2, ensure_ascii=False)
        
    # Generate Dedicated Markdown Guide
    print("Generating dedicated markdown guide...")
    md_lines = [
        "# 🎁 50+ Websites That Look 'Illegal' But Are Perfectly Legal 😇",
        "",
        "> **100% Free, Verified & Curated Master Directory of High-Impact Web Tools.**  ",
        "> Organized by exact functional category with official links, descriptions, and feature tags.",
        "",
        "![Status](https://img.shields.io/badge/Status-Verified%20%26%20Active-success) ",
        "![Total Websites](https://img.shields.io/badge/Websites-52-blue) ",
        "![Categories](https://img.shields.io/badge/Categories-10-orange) ",
        "![License](https://img.shields.io/badge/Access-100%25%20Free-green)",
        "",
        "---",
        "",
        "## 🧭 Quick Category Jump",
        "",
        "1. [📚 Academic, Research & Free Books](#1--academic-research--free-books)",
        "2. [🛡️ Privacy, Cyber Security & Temporary Services](#2-️-privacy-cyber-security--temporary-services)",
        "3. [🎨 Photo, Video & Creative Design](#3--photo-video--creative-design)",
        "4. [💻 Developer, Terminal & Coding Tools](#4--developer-terminal--coding-tools)",
        "5. [📄 PDF & All-in-One Document Tools](#5--pdf--all-in-one-document-tools)",
        "6. [🏛️ Web Time Machine & Archives](#6-️-web-time-machine--archives)",
        "7. [🎬 Media Downloaders & Streaming Helpers](#7--media-downloaders--streaming-helpers)",
        "8. [🔍 Real-Time Trackers & Diagnostic Utilities](#8--real-time-trackers--diagnostic-utilities)",
        "9. [🎧 Audio, Radio & Focus Environments](#9--audio-radio--focus-environments)",
        "10. [🎓 Education, Logic & Software Discovery](#10--education-logic--software-discovery)",
        "",
        "---",
        ""
    ]
    
    # Categorize items
    cat_buckets = {
        "1. 📚 Academic, Research & Free Books": [
            6, 7, 10, 11, 33, 34, 35, 36, 37, 38
        ],
        "2. 🛡️ Privacy, Cyber Security & Temporary Services": [
            3, 23, 24, 25, 26, 28, 50, 51
        ],
        "3. 🎨 Photo, Video & Creative Design": [
            2, 14, 15, 16, 17, 18, 44
        ],
        "4. 💻 Developer, Terminal & Coding Tools": [
            19, 20, 40, 41, 42, 43
        ],
        "5. 📄 PDF & All-in-One Document Tools": [
            4, 48, 49
        ],
        "6. 🏛️ Web Time Machine & Archives": [
            5, 27
        ],
        "7. 🎬 Media Downloaders & Streaming Helpers": [
            1, 9, 39
        ],
        "8. 🔍 Real-Time Trackers & Diagnostic Utilities": [
            21, 22, 45, 46, 47
        ],
        "9. 🎧 Audio, Radio & Focus Environments": [
            29, 30, 31, 32
        ],
        "10. 🎓 Education, Logic & Software Discovery": [
            8, 12, 13, 52
        ]
    }
    
    num_to_item = {item["num"]: item for item in CURATED_LIST}
    
    for cat_title, nums in cat_buckets.items():
        md_lines.append(f"### {cat_title}")
        md_lines.append("")
        md_lines.append("| # | Website Name | Website Type | Pricing | Official Link | Description |")
        md_lines.append("| :-: | :--- | :--- | :-: | :--- | :--- |")
        for n in nums:
            it = num_to_item[n]
            md_lines.append(f"| {it['num']} | **{it['name']}** | `{it['website_type']}` | {it['pricing']} | [Visit Official]({it['url']}) | {it['description']} |")
        md_lines.append("")
        md_lines.append("---")
        md_lines.append("")
        
    md_lines.append("## 💎 Summary & Credits")
    md_lines.append("- All listed platforms are 100% legal, legitimate open web utilities, and free-to-use services.")
    md_lines.append("- Maintained and curated in the **[Websites-Scrapes-Manually](https://github.com/Satyenderparihar/Websites-Scrapes-Manually)** repository.")
    md_lines.append("- Master Directory: [README.md](README.md) | Database: [💾 websites_database.json](💾%20websites_database.json)")
    
    with open(GUIDE_FILE, 'w', encoding='utf-8') as f:
        f.write("\n".join(md_lines))
        
    print(f"Saved guide to {GUIDE_FILE}")

if __name__ == "__main__":
    main()
