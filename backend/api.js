const express = require('express');
const { spawnSync } = require('child_process');
const path = require('path');

const router = express.Router();
const ROOT = path.resolve(__dirname, '..');
const PYTHON_EXECUTABLE = process.env.PYTHON_PATH || 'python';
const AGENT_SCRIPT = path.join(ROOT, 'scripts', 'agent_api.py');

router.use(express.json());

router.post('/agent', (req, res) => {
  const { agent_type, prompt, context } = req.body;

  if (!agent_type || !prompt) {
    return res.status(400).json({
      error: 'agent_type and prompt are required in request body.'
    });
  }

  const payload = JSON.stringify({ agent_type, prompt, context: context || {} });
  const result = spawnSync(PYTHON_EXECUTABLE, [AGENT_SCRIPT, '--read-stdin'], {
    input: payload,
    encoding: 'utf-8',
    cwd: ROOT,
    timeout: 20000
  });

  if (result.error) {
    return res.status(500).json({
      error: 'Failed to execute backend agent adapter.',
      message: result.error.message
    });
  }

  if (result.status !== 0) {
    let responseBody = { error: 'Agent execution failed.' };
    try {
      responseBody = JSON.parse(result.stdout || result.stderr);
    } catch (_err) {
      responseBody.message = result.stderr || 'Unknown error';
    }
    return res.status(500).json(responseBody);
  }

  try {
    const output = JSON.parse(result.stdout);
    return res.json(output);
  } catch (parseError) {
    return res.status(500).json({
      error: 'Failed to parse agent output.',
      message: parseError.message,
      raw: result.stdout
    });
  }
});

module.exports = router;
