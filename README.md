# Student Management

FastAPI + SQLAlchemy + MySQL backend, Bootstrap frontend.

## প্রথমবার

1. MySQL Workbench-এ `backend/create_database.sql` চালান।
2. MySQL-এর password `root` না হলে `database.py`-এর `DATABASE_URL` বদলান।
3. PowerShell-এ `backend` ফোল্ডারে গিয়ে:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## প্রতিবার চালাতে

`backend` ফোল্ডার থেকে:

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

তারপর `frontend/index.html` ব্রাউজারে খুলুন। বন্ধ করতে terminal-এ `Ctrl+C`।

API পরীক্ষা: http://127.0.0.1:8000/docs

## ডেটা যেভাবে যায়

frontend → controller → service → repository → MySQL
