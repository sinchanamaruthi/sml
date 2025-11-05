@echo off
echo Installing dependencies...
echo.

REM First, upgrade pip
python -m pip install --upgrade pip

REM Install streamlit and other dependencies
python -m pip install streamlit pandas numpy scipy matplotlib

REM Verify installation
echo.
echo Verifying installation...
python -c "import streamlit; print('Streamlit version:', streamlit.__version__)"

echo.
echo Installation complete!
echo Run 'streamlit run app.py' to start the app.

