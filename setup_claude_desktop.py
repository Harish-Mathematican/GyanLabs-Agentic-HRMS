"""
Gyan Labs - Claude Desktop MCP Configuration Helper
===================================================
Automatically configures or updates your `claude_desktop_config.json`
to enable the `gyanlabs-hr-agent` MCP server inside Claude Desktop.
"""

import os
import sys
import json
import platform
import shutil

# Set UTF-8 encoding for standard output to support Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def get_claude_config_path() -> str:
    system = platform.system()
    if system == "Windows":
        return os.path.expandvars(r"%APPDATA%\Claude\claude_desktop_config.json")
    elif system == "Darwin":  # macOS
        return os.path.expanduser("~/Library/Application Support/Claude/claude_desktop_config.json")
    else:  # Linux / Unix
        return os.path.expanduser("~/.config/Claude/claude_desktop_config.json")


def configure_claude_desktop():
    config_path = get_claude_config_path()
    project_dir = os.path.dirname(os.path.abspath(__file__))
    server_path = os.path.join(project_dir, "server.py")
    python_exe = sys.executable

    print("[*] Configuring Gyan Labs HR Agent for Claude Desktop...")
    print(f"  • Project Directory: {project_dir}")
    print(f"  • Python Executable: {python_exe}")
    print(f"  • Config File Path:   {config_path}")

    # Ensure target directory exists
    os.makedirs(os.path.dirname(config_path), exist_ok=True)

    # Read existing configuration if present
    config = {"mcpServers": {}}
    if os.path.exists(config_path):
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                config = json.load(f)
                if "mcpServers" not in config:
                    config["mcpServers"] = {}
        except Exception as e:
            print(f"[!] Warning: Could not parse existing config ({e}). Creating backup...")
            shutil.copy(config_path, config_path + ".bak")

    # Add or update gyanlabs-hr-agent
    config["mcpServers"]["gyanlabs-hr-agent"] = {
        "command": python_exe,
        "args": [server_path],
        "env": {
            "PYTHONPATH": project_dir,
            "GYAN_EMAIL": os.getenv("GYAN_EMAIL", ""),
            "GYAN_EMAIL_PWD": os.getenv("GYAN_EMAIL_PWD", "")
        }
    }

    with open(config_path, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2)

    print("\n[SUCCESS] Successfully updated claude_desktop_config.json!")
    print("\nNext Steps:")
    print("1. Restart Claude Desktop.")
    print("2. You will see 'gyanlabs-hr-agent' active with 20+ HR tools.")
    print("3. Try prompt: 'Onboard a new AI Engineer named Liam Davis reporting to Harish Dhakal.'")


if __name__ == "__main__":
    configure_claude_desktop()
