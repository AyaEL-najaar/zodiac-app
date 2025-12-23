from flask import Flask, request, render_template_string
from datetime import datetime
import os

app = Flask(__name__)

ENV_SETTING = os.getenv("ENV_SETTING", "EN_STYLE1")  # Environment Variable

def zodiac_sign(day, month):
    if (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Capricorn", "الجدي"
    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "Aquarius", "الدلو"
    elif (month == 2 and day >= 19) or (month == 3 and day <= 20):
        return "Pisces", "الحوت"
    elif (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "Aries", "الحمل"
    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "Taurus", "الثور"
    elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
        return "Gemini", "الجوزاء"
    elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
        return "Cancer", "السرطان"
    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "Leo", "الأسد"
    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "Virgo", "العذراء"
    elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
        return "Libra", "الميزان"
    elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
        return "Scorpio", "العقرب"
    else:
        return "Sagittarius", "القوس"

@app.route('/', methods=['GET', 'POST'])
def home():
    result = ""
    lang = "EN" if "EN" in ENV_SETTING else "AR"
    style = "STYLE1" if "STYLE1" in ENV_SETTING else "STYLE2"

    if request.method == 'POST':
        birthday = request.form.get('birthday')
        try:
            birth_date = datetime.strptime(birthday, "%Y-%m-%d")
            zodiac_en, zodiac_ar = zodiac_sign(birth_date.day, birth_date.month)
            result = zodiac_en if lang=="EN" else zodiac_ar
        except ValueError:
            result = "Invalid date" if lang=="EN" else "تاريخ غير صالح"

    # CSS حسب style
    css_style = """
    body { font-family: Arial; background-color: #f0f8ff; text-align:center; padding-top:50px; }
    input, select { padding:8px; margin:5px; border-radius:5px; }
    input[type=submit] { background-color:#4CAF50; color:white; cursor:pointer; }
    input[type=submit]:hover { background-color:#45a049; }
    """ if style=="STYLE1" else """
    body { font-family: 'Courier New', monospace; background-color: #e0f7fa; text-align:center; padding-top:50px; }
    input, select { padding:10px; margin:10px; border-radius:10px; border:2px solid #00bcd4; }
    input[type=submit] { background-color:#00bcd4; color:white; font-weight:bold; cursor:pointer; }
    input[type=submit]:hover { background-color:#0097a7; }
    """

    return render_template_string('''
    <html>
    <head>
        <title>Zodiac Calculator</title>
        <style>{{ css_style }}</style>
    </head>
    <body>
        <h2>{{ "Zodiac Calculator" if lang=="EN" else "حاسبة الأبراج" }}</h2>
        <form method="post">
            {{ "Your Birthday:" if lang=="EN" else "تاريخ ميلادك:" }} 
            <input type="date" name="birthday" required>
            <input type="submit" value="{{ 'Calculate' if lang=='EN' else 'احسب' }}">
        </form>
        {% if result %}
        <p>{{ "Result:" if lang=="EN" else "النتيجة:" }} {{ result }}</p>
        {% endif %}
    </body>
    </html>
    ''', result=result, lang=lang, css_style=css_style)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080, debug=True)
