
# Luxembourg Job Agent - Run Instructions

## Setup Status
- **Python Service**: Configured with local mock (no Ollama required).
- **Node-RED**: Configured for localhost. **Note**: Plugins (`node-red-dashboard`, etc.) need manual installation via the UI due to network/npm issues.

## How to Run
I created a unified startup script:
1. Open PowerShell in `c:\Users\adidab\Documents\luxembourg-job-agent`.
2. Run:
   ```powershell
   .\start_all.ps1
   ```
    This will start:
   - Python API Service (Port 8000)
   - Node-RED (Port 1880)

## Access
- **Dashboard**: [http://localhost:1880/ui](http://localhost:1880/ui)
- **Editor**: [http://localhost:1880](http://localhost:1880)
- **API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

## Troubleshooting
If you see boxes with dotted lines in Node-RED (missing types):
1. Go to **Menu (top right) > Manage Palette > Install**.
2. Search and install:
   - `node-red-dashboard`
   - `node-red-contrib-playwright`
   - `node-red-node-email`
