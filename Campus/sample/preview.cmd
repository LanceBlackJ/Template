@echo off
call "%~dp0..\build.cmd" gallery
exit /b %errorlevel%
