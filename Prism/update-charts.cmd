@echo off
setlocal
pushd "%~dp0" || exit /b 1
python charts\make_figures.py --data charts\my-data
if errorlevel 1 goto :fail
popd
echo Updated. Run build.cmd to compile main.tex.
exit /b 0
:fail
echo Check CSVs, Python, NumPy and Matplotlib.
pause
popd
exit /b 1
