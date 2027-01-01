const path = require('path');

app.use(express.static(path.join(__dirname, 'templates')));

app.get('/exam', (req, res) => {
  res.sendFile(path.join(__dirname, 'templates', 'exam.html'));
  });