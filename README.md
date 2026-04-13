# 🔐 Twilio OTP Relay → Telegram

שרת שמקבל SMS מ-Twilio ומעביר קודי אימות לטלגרם.

---

## איך זה עובד

```
פייסבוק/כל שירות → SMS → מספר Twilio → Webhook → שרת זה → טלגרם
```

---

## הגדרה מלאה

### שלב 1 — קבלת Bot Token מטלגרם

1. פתח טלגרם וחפש `@BotFather`
2. שלח `/newbot`
3. תן שם לבוט
4. תקבל **Bot Token** — שמור אותו

### שלב 2 — קבלת Chat ID שלך

1. חפש את הבוט שיצרת בטלגרם ושלח לו `/start`
2. פתח בדפדפן:
   ```
   https://api.telegram.org/bot<TOKEN>/getUpdates
   ```
3. תראה JSON עם `"chat":{"id": 123456789}` — זה ה-Chat ID שלך

### שלב 3 — Deploy ל-Render

1. צור repo חדש ב-GitHub ודחוף את הקוד:
   ```bash
   git init
   git add .
   git commit -m "init"
   git remote add origin https://github.com/YOUR_USERNAME/twilio-otp-relay.git
   git push -u origin main
   ```

2. היכנס ל-[render.com](https://render.com) → **New Web Service**

3. חבר את ה-GitHub repo

4. הגדרות:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Instance Type:** Free

5. תחת **Environment Variables** הוסף:
   ```
   TELEGRAM_BOT_TOKEN = הטוקן שלך
   TELEGRAM_CHAT_ID   = ה-Chat ID שלך
   ```

6. לחץ **Deploy** — תוך 2-3 דקות השרת יהיה חי

7. שמור את ה-URL שקיבלת: `https://your-app.onrender.com`

### שלב 4 — הגדרת Twilio

1. היכנס ל-[twilio.com](https://twilio.com) → קנה מספר טלפון

2. לך ל: **Phone Numbers → Manage → Active Numbers → לחץ על המספר**

3. תחת **Messaging Configuration**:
   - **A message comes in:** Webhook
   - **URL:** `https://your-app.onrender.com/sms`
   - **HTTP Method:** POST

4. שמור

### שלב 5 — בדיקה

שלח SMS למספר ה-Twilio שלך מהטלפון.
תוך שניות תקבל הודעה בטלגרם עם הקוד.

---

## בדיקה מקומית (אופציונלי)

```bash
# התקנה
pip install -r requirements.txt

# צור קובץ .env
cp .env.example .env
# ערוך את .env עם הערכים האמיתיים

# הרצה
python app.py

# בטרמינל נפרד — ngrok לחשיפה זמנית
ngrok http 5000
# תקבל URL זמני לשים ב-Twilio
```

---

## בעיות נפוצות

| בעיה | פתרון |
|------|--------|
| השרת ב-Render "ישן" | הבקשה הראשונה איטית (30 שניות) — זה נורמלי בחינם |
| לא מגיעה הודעה לטלגרם | בדוק שה-Chat ID נכון ושלחת `/start` לבוט |
| Twilio מדווח שגיאה | ודא שה-Webhook URL מסתיים ב-`/sms` וה-Method הוא POST |
| קוד לא מזוהה | הקוד חייב להיות 4-8 ספרות רצופות בהודעה |
