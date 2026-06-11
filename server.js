const express = require('express');
const cors = require('cors');
const fs = require('fs');
const path = require('path');

const app = express();
const PORT = 3000;

// 跨域、解析json
app.use(cors());
app.use(express.json());

const dataFile = path.join(__dirname, 'messages.json');

// 初始化留言文件
if (!fs.existsSync(dataFile)) {
  fs.writeFileSync(dataFile, JSON.stringify([]));
}

// 1. 提交留言接口
app.post('/api/messages', (req, res) => {
  const { name, message } = req.body;
  if (!name || !message) {
    return res.status(400).json({ success: false, msg: '请填写完整信息' });
  }
  const messages = JSON.parse(fs.readFileSync(dataFile, 'utf8'));
  const newMsg = {
    id: Date.now(),
    name,
    message,
    time: new Date().toLocaleString()
  };
  messages.push(newMsg);
  fs.writeFileSync(dataFile, JSON.stringify(messages, null, 2));
  res.json({ success: true, msg: '留言保存成功！', data: newMsg });
});

// 2. 新增：获取所有留言接口
app.get('/api/messages', (req, res) => {
  const messages = JSON.parse(fs.readFileSync(dataFile, 'utf8'));
  res.json({ success: true, list: messages });
});

app.listen(PORT, () => {
  console.log(`后端服务已启动，地址：http://localhost:${PORT}`);
});