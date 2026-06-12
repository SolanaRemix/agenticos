import argparse
import json
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

try:
    from AgenticOS_ClaudeAdapter import AgenticOSClaudeAdapter
except Exception as exc:
    error = {
        "error": "Failed to import AgenticOSClaudeAdapter",
        "message": str(exc),
        "traceback": traceback.format_exc()
    }
    print(json.dumps(error, ensure_ascii=False))
    sys.exit(1)


def parse_args():
    parser = argparse.ArgumentParser(description="Run AgenticOS Claude adapter from the command line.")
    parser.add_argument("--agent-type", type=str, help="Agent type to use (e.g. agenticos-basic)")
    parser.add_argument("--prompt", type=str, help="Prompt text for the agent")
    parser.add_argument("--context", type=str, default="{}", help="JSON string with execution context")
    parser.add_argument("--input-json", type=str, help="JSON payload with agent_type, prompt, and context")
    parser.add_argument("--read-stdin", action="store_true", help="Read JSON payload from stdin")
    return parser.parse_args()


def load_payload(args):
    if args.read_stdin:
        raw = sys.stdin.read()
        return json.loads(raw or "{}")
    if args.input_json:
        return json.loads(args.input_json)
    return {
        "agent_type": args.agent_type,
        "prompt": args.prompt,
        "context": json.loads(args.context or "{}")
    }


def main():
    args = parse_args()
    payload = load_payload(args)
    agent_type = payload.get("agent_type")
    prompt = payload.get("prompt")
    context = payload.get("context", {}) or {}

    if not agent_type or not prompt:
        error = {
            "error": "Missing required fields",
            "message": "Please provide agent_type and prompt."
        }
        print(json.dumps(error, ensure_ascii=False))
        sys.exit(1)

    try:
        adapter = AgenticOSClaudeAdapter()
        result = adapter.execute_with_agent(agent_type, prompt, context)
        print(json.dumps(result, default=str, ensure_ascii=False))
    except Exception as exc:
        output = {
            "error": "Adapter execution failed",
            "message": str(exc),
            "traceback": traceback.format_exc()
        }
        print(json.dumps(output, ensure_ascii=False))
        sys.exit(1)


if __name__ == "__main__":
    main()
