from flask import Flask, request, jsonify
from flask_cors import CORS
import re
import requests
import json

app = Flask(__name__)
CORS(app)

# DeepSeek API配置
DEEPSEEK_API_KEY = "sk-d1a86164e7cf4b9aababbbe8d787e18e"
DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"

# 语言代码映射
LANGUAGE_CODES = {
    'zh': 'Chinese',
    'en': 'English',
    'ru': 'Russian',
    'fr': 'French',
    'es': 'Spanish'
}

def parse_srt(srt_content):
    """解析SRT字幕文件"""
    subtitles = []
    pattern = re.compile(r'^(\d+)$\s*(\d{2}:\d{2}:\d{2},\d{3})\s*-->\s*(\d{2}:\d{2}:\d{2},\d{3})\s*([\s\S]*?)(?=^\d+|$)', re.MULTILINE)
    matches = pattern.findall(srt_content)
    
    for match in matches:
        index, start_time, end_time, text = match
        subtitles.append({
            'index': index,
            'start_time': start_time,
            'end_time': end_time,
            'text': text.strip()
        })
    
    return subtitles

def format_srt(subtitles):
    """将字幕数据格式化为SRT格式"""
    srt_lines = []
    for sub in subtitles:
        srt_lines.append(sub['index'])
        srt_lines.append(f"{sub['start_time']} --> {sub['end_time']}")
        srt_lines.append(sub['text'])
        srt_lines.append('')
    return '\n'.join(srt_lines)

def translate_text(text, source_lang, target_lang, synchronized):
    """使用DeepSeek API翻译文本"""
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
    }
    
    # 构建翻译提示
    if synchronized:
        prompt = f"请将以下文本翻译成{target_lang}，保持同传风格，语言流畅自然：\n{text}"
    else:
        prompt = f"请将以下文本翻译成{target_lang}，保持原文风格，语言流畅自然：\n{text}"
    
    data = {
        "model": "deepseek-chat",
        "messages": [
            {
                "role": "system",
                "content": f"你是一个专业的翻译助手，精通{source_lang}和{target_lang}之间的翻译。"
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.7,
        "max_tokens": 1000
    }
    
    response = requests.post(DEEPSEEK_API_URL, headers=headers, data=json.dumps(data))
    response_data = response.json()
    
    if 'choices' in response_data and len(response_data['choices']) > 0:
        return response_data['choices'][0]['message']['content'].strip()
    else:
        raise Exception(f"翻译失败: {response_data.get('error', {}).get('message', '未知错误')}")

@app.route('/api/translate', methods=['POST'])
def translate():
    """处理翻译请求"""
    try:
        data = request.json
        srt_content = data.get('srt_content', '')
        source_lang = data.get('source_lang', 'auto')
        target_lang = data.get('target_lang', 'zh')
        synchronized = data.get('synchronized', True)
        preserve_timing = data.get('preserve_timing', True)
        
        # 解析SRT文件
        subtitles = parse_srt(srt_content)
        
        # 翻译每个字幕
        for sub in subtitles:
            # 确定源语言名称
            source_lang_name = LANGUAGE_CODES.get(source_lang, 'Chinese') if source_lang != 'auto' else 'auto'
            target_lang_name = LANGUAGE_CODES.get(target_lang, 'Chinese')
            
            # 翻译文本
            translated_text = translate_text(sub['text'], source_lang_name, target_lang_name, synchronized)
            sub['text'] = translated_text
        
        # 格式化翻译后的字幕
        translated_srt = format_srt(subtitles)
        
        return jsonify({
            'success': True,
            'translated_srt': translated_srt
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)