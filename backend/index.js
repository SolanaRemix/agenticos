const express = require('express');
const apiRouter = require('./api');
const app = express();
const port = process.env.PORT || 3000;

app.use(express.json());
app.use('/api', apiRouter);

app.get('/', (req, res) => {
  res.json({ message: 'AgenticOS backend scaffold is running.' });
});

app.listen(port, () => {
  console.log(`AgenticOS backend listening on port ${port}`);
});
