@echo off
:: 1. Anacondaのhanyou環境を呼び出す呪文
call C:\ProgramData\anaconda3\Scripts\activate.bat hanyou

:: 2. このバッチファイルがある場所に移動する呪文（ここが大事！）
cd /d %~dp0

:: 3. アプリを起動する呪文
streamlit run app.py

:: 4. エラーが出ても画面を消さずに残す（優しさ機能）
pause
