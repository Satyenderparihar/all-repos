# ⚖️ Hardware Protection & Resource Budget Policy

To protect Android smartphones and budget laptops:
- **RAM Threshold**: Strict warning and execution gate if an agent attempts to load local models >1.5 GB.
- **Storage Threshold**: Warns before downloading dependencies >2 GB.
- **Offline PC Auto-Queue**: Tasks targeted for desktop environments are saved to `pending_pc_installs.json` and resumed automatically when the PC powers on.
