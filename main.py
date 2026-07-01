import sys

from app.services.tool_agent import tool_call_loop

if sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")

if __name__ == "__main__":
    tool_call_loop("現在幾點？")
