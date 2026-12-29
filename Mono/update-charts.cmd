@echo off
setlocal
pushd "%~dp0" || exit /b 1
python make_charts.py
if errorlevel 1 goto :failed
echo Figures updated. Compile main.tex with build.cmd.
popd
exit /b 0
:failed
echo Check your CSV files in data\live, Python, NumPy and Matplotlib.
pause
popd
exit /b 1
