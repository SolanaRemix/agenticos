import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPT = ROOT / 'agent_api.py'

PAYLOAD = {
    'agent_type': 'agenticos-basic',
    'prompt': 'Explain how the backend adapter is wired to the API.',
    'context': {'session_id': 'test-123', 'user': 'tester'}
}

result = subprocess.run(
    [sys.executable, str(SCRIPT), '--read-stdin'],
    input=json.dumps(PAYLOAD),
    text=True,
    capture_output=True
)

print('RETURN CODE:', result.returncode)
print('STDOUT:')
print(result.stdout)
print('STDERR:')
print(result.stderr)
