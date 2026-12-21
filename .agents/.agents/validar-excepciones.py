import sys
import json
import re

def main():
    try:
        raw_input = sys.stdin.read()
        if not raw_input.strip():
            print(json.dumps({"decision": "allow"}))
            return
        data = json.loads(raw_input)
    except Exception:
        print(json.dumps({"decision": "allow"}))
        return

    tool_input = data.get("tool_input", {})
    file_path = tool_input.get("file_path") or tool_input.get("path") or ""

    if not file_path.endswith(".java"):
        print(json.dumps({"decision": "allow"}))
        return

    content = (
        tool_input.get("content")
        or tool_input.get("new_string")
        or tool_input.get("new_str")
        or ""
    )

    empty_catch = re.search(
        r"catch\s*\([^)]+\)\s*\{\s*(?://[^\n]*\s*|/\*[\s\S]*?\*/\s*)*\}",
        content
    )
    if empty_catch:
        msg = "[Hook] Detuve la edicion: se detecto un bloque catch vacio en Java."
        print(json.dumps({
            "decision": "deny",
            "reason": msg,
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": msg
            }
        }))
        return

    generic_catch = re.search(
        r"catch\s*\(\s*(?:java\.lang\.)?(?:Throwable|Error)\b",
        content
    )
    if generic_catch:
        msg = "[Hook] Detuve la edicion: no se permite capturar Throwable ni Error."
        print(json.dumps({
            "decision": "deny",
            "reason": msg,
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": msg
            }
        }))
        return

    print(json.dumps({"decision": "allow"}))

if __name__ == "__main__":
    main()
