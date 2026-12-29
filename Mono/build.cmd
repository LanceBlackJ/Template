@echo off
setlocal
pushd "%~dp0" || exit /b 1
set "DOC=main"
if /i "%~1"=="gallery" set "DOC=gallery"
if /i "%~1"=="print" set "DOC=print"
if /i "%~1"=="steps" set "DOC=steps"
if not exist "build" mkdir "build"
where xelatex >nul 2>nul || goto :fail
for /L %%i in (1,1,3) do (
 xelatex -no-shell-escape -halt-on-error -file-line-error -interaction=nonstopmode -output-directory=build %DOC%.tex
 if errorlevel 1 goto :fail
)
copy /Y "build\%DOC%.pdf" "%DOC%.pdf" >nul || goto :fail
echo Created %DOC%.pdf
popd
exit /b 0
:fail
echo Check XeLaTeX, build\%DOC%.log and close any locked PDF.
pause
popd
exit /b 1
