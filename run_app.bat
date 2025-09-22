@echo off
echo Starting Product Reviews Scraper...
cd /d "%~dp0"
call venv\Scripts\activate
streamlit run app.py
pause