import requests
import re


def translate_and_optimize(original_text, api_key, output_md="translated_optimized.md"):
    # 1. 先过滤掉时间戳，只保留纯文本
    pure_text = re.sub(r'\[\d{2}:\d{2}:\d{2} - \d{2}:\d{2}:\d{2}\]\s*', '', original_text)

    prompt = f"""
你是专业课程翻译助手，请完成：
1. 将下面英文课程内容翻译成专业、通顺的中文
2. 适合课堂朗读、语句流畅，术语准确
3. 只输出中文，不要任何解释，也不要保留原文

原文：
{pure_text}
    """

    url = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "qwen-turbo",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.1
    }

    print("正在调用通义千问翻译...")
    response = requests.post(url, headers=headers, json=data)

    if response.status_code != 200:
        print(f"错误码：{response.status_code}")
        print("错误信息：", response.text)
        return None

    result = response.json()
    chinese_text = result["choices"][0]["message"]["content"]

    with open(output_md, "w", encoding="utf-8") as f:
        f.write("# 课程音频翻译结果（中文）\n\n")
        f.write("---\n\n")
        f.write(chinese_text)

    print(f"✅ 翻译完成！已保存到 {output_md}")
    return chinese_text


if __name__ == "__main__":
    API_KEY = "sk-ee2ce119060f48dd8f2abdbab35148b6"

    # 读取任务1的英文转写文本
    with open("transcript.md", "r", encoding="utf-8") as f:
        content = f.read()

    translate_and_optimize(content, API_KEY)