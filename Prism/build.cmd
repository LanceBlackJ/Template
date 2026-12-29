@echo off
setlocal
pushd "%~dp0" || exit /b 1
set "DOC=main"
if /i "%~1"=="gallery" set "DOC=gallery"
if not exist "build" mkdir "build"
where xelatex >nul 2>nul || goto :failed
for /L %%i in (1,1,3) do (
  xelatex -no-shell-escape -interaction=nonstopmode -file-line-error -halt-on-error -output-directory=build %DOC%.tex
  if errorlevel 1 goto :failed
)
copy /Y "build\%DOC%.pdf" "%DOC%.pdf" >nul || goto :failed
echo Created %DOC%.pdf
popd
exit /b 0
:failed
echo Check XeLaTeX and build\%DOC%.log. Close any locked PDF.
pause
popd
exit /b 1
