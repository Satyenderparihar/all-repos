# Instagram Reels Auto-Reply & Comment-to-DM Bot

Lightweight, open-source Instagram Reels automated Comment-to-DM responder and testing simulator.

## Features
- **Keyword Matching**: Fast scanning of incoming Reel comments for customizable triggers (`LINK`, `SEND`, `FREE`, etc.).
- **Automated Public Reply**: Automatically posts confirmation replies under user comments to boost engagement.
- **Direct Message Dispatch**: Delivers private resource links directly to viewers.
- **Zero Heavy Dependencies**: Pure standard Python 3; runs smoothly in mobile environments (Termux/Android), Linux, and macOS.

## Quick Start

```bash
# Run interactive simulation
python3 instagram_auto_reply.py --test

# Test custom comment
python3 instagram_auto_reply.py --comment "Send me the guide please" --user "alex"

# View settings
python3 instagram_auto_reply.py --info
```

## Cloud Integration
For 24/7 cloud automation, connect this workflow with:
- **Repli Dashboard**: [repli.in/app/instagram/automations](https://repli.in/app/instagram/automations)
- **Meta Business Suite**: [business.facebook.com](https://business.facebook.com/)

## License
MIT License.
