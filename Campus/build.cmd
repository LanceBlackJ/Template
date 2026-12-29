@echo off
setlocal
pushd "%~dp0" || exit /b 1
set "DOC=main"
set "SOURCE=main.tex"
set "TARGET=main.pdf"
if /i "%~1"=="gallery" (
  set "DOC=gallery"
  set "SOURCE=sample\gallery.tex"
  set "TARGET=preview\gallery.pdf"
  if not exist "preview" mkdir "preview"
)
if not exist "build" mkdir "build"
for /L %%i in (1,1,2) do (
  xelatex -no-shell-escape -halt-on-error -file-line-error -interaction=nonstopmode -output-directory=build "%SOURCE%"
  if errorlevel 1 goto :fail
)
copy /Y "build\%DOC%.pdf" "%TARGET%" >nul || goto :fail
echo Created %TARGET%
popd
exit /b 0
:fail
echo Close any locked PDF and check build\%DOC%.log
pause
popd
exit /b 1
