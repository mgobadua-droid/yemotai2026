from flask import Flask, request
import requests

app = Flask(__name__)
GEMINI_API_KEY = from flask import Flask, request
import requests

app = Flask(__name__)
GEMINI_API_KEY = AQ.Ab8RN6LLY7XvmclpmPyiwo5wkqAzncca3JANDf1KySh46SxYLw

@app.route('/ai', methods=['GET', 'POST'])
def yemot_ai():
    user_text = request.values.get('ApiEnter', '')
    if not user_text:
        return "read=t-שלום, הגעתם לקו הבינה המלאכותית. אמרו את שאלתכם ולאחר מכן הקישו סולמית=ApiEnter,no,10,1,7,No,yes,no"

    url = f"https://googleapis.com{GEMINI_API_KEY}"
    payload = {"contents": [{"parts": [{"text": f"ענה בעברית קצרה וברורה שמתאימה להקראה בטלפון, ללא כוכביות או סימנים מיוחדים: {user_text}"}]}]}
    
    try:
        response = requests.post(url, json=payload).json()
        ai_reply = response['candidates']['content']['parts']['text'].replace('"', '').replace('*', '').replace('\n', ' ')
    except Exception:
        ai_reply = "מצטער, חלה שגיאה. נסו שוב."

    return f"read=t-{ai_reply}. לשאלה נוספת דברו כעת=ApiEnter,no,10,1,7,No,yes,no"

@app.route('/ai', methods=['GET', 'POST'])
def yemot_ai():
    user_text = request.values.get('ApiEnter', '')
    if not user_text:
        return "read=t-שלום, הגעתם לקו הבינה המלאכותית. אמרו את שאלתכם ולאחר מכן הקישו סולמית=ApiEnter,no,10,1,7,No,yes,no"

    url = f"https://googleapis.com{GEMINI_API_KEY}"
    payload = {"contents": [{"parts": [{"text": f"ענה בעברית קצרה וברורה שמתאימה להקראה בטלפון, ללא כוכביות או סימנים מיוחדים: {user_text}"}]}]}
    
    try:
        response = requests.post(url, json=payload).json()
        ai_reply = response['candidates']['content']['parts']['text'].replace('"', '').replace('*', '').replace('\n', ' ')
    except Exception:
        ai_reply = "מצטער, חלה שגיאה. נסו שוב."

    return f"read=t-{ai_reply}. לשאלה נוספת דברו כעת=ApiEnter,no,10,1,7,No,yes,no"
