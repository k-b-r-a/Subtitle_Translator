@echo off

:: Install Chocolatey
echo Installing Chocolatey...
@"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -InputFormat None -ExecutionPolicy Bypass -Command "iex ((New-Object System.Net.WebClient).DownloadString('https://chocolatey.org/install.ps1'))" && SET "PATH=%PATH%;%ALLUSERSPROFILE%\chocolatey\bin"

echo Chocolatey installation completed.

REM Set necessary environment variables
setx PATH "%PATH%;C:\ProgramData\chocolatey\bin"

REM Check if Chocolatey is installed
where chocolatey >nul 2>nul
if %errorlevel% neq 0 (
    echo Chocolatey is not installed. Please run install_chocolatey.bat first.
    exit /b
)

echo Development environment setup completed. You can now run the installation scripts.

REM Install FFmpeg and its dependencies
echo Installing FFmpeg and its dependencies...
choco install ffmpeg -y

REM Check if the installation was successful
if %errorlevel% neq 0 (
    echo Failed to install FFmpeg. Please check the output for errors.
    exit /b
)

echo FFmpeg and its dependencies have been installed successfully.
