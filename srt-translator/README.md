# SRT字幕翻译工具

一个基于DeepSeek AI的在线SRT字幕翻译工具，支持多种语言互译，保持同传风格。

## 功能特点

- 支持SRT文件上传和拖放
- 支持多种语言互译（中文、英语、俄语、法语、西班牙语）
- 保持同传风格的翻译
- 保持原始时间轴
- 实时显示翻译进度
- 下载翻译后的SRT文件

## 技术栈

- 前端：HTML5 + CSS3 + JavaScript + Tailwind CSS
- 后端：Python + Flask
- AI翻译：DeepSeek API
- 部署：Vercel

## 快速开始

### 本地开发

1. 安装依赖
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. 启动后端服务器
   ```bash
   python app.py
   ```

3. 打开前端页面
   直接在浏览器中打开 `frontend/index.html`

### 部署到Vercel

1. 注册Vercel账号：https://vercel.com

2. 安装Vercel CLI
   ```bash
   npm install -g vercel
   ```

3. 部署项目
   ```bash
   cd srt-translator
   vercel
   ```

4. 按照提示完成部署

## API配置

在 `backend/app.py` 中配置DeepSeek API密钥：

```python
DEEPSEEK_API_KEY = "sk-d1a86164e7cf4b9aababbbe8d787e18e"
```

## 支持的语言

- 中文 (zh)
- 英语 (en)
- 俄语 (ru)
- 法语 (fr)
- 西班牙语 (es)

## 项目结构

```
srt-translator/
├── frontend/
│   └── index.html       # 前端页面
├── backend/
│   ├── app.py           # 后端API
│   └── requirements.txt # 依赖包
├── vercel.json          # Vercel配置文件
└── README.md            # 项目说明
```

## 注意事项

- 请确保DeepSeek API密钥有效
- 翻译速度取决于网络连接和DeepSeek API响应速度
- 建议翻译小文件以获得更好的性能

## 许可证

MIT
