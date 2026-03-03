py -3.9 -m venv venv

venv\Scripts\activate.bat

pip install fastapi[all]

uvicorn main:app --reload