from openai import OpenAI
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

client = genai.GenerativeModel("gemini-1.5-flash")


def classify_question(comment: str) -> bool:
    prompt = f"""
あなたはYouTubeコメント分類AIです。

以下のコメントが「質問」なら true、
質問でなければ false を返してください。

質問の定義：
- 相手に何かを聞いている
- 「〜ですか？」「〜どうですか？」「教えてください」などが含まれる
- 情報を求めている

質問ではない例：
- 単なる感想
- 感想＋絵文字
- 一方的な意見

コメント:
{comment}

回答は true か false のみで返してください。
"""

    response = client.generate_content(prompt)
    result = response.text.strip().lower()
    
    return result == "true"