@echo off
rem export_all_blk48_v4.bat: exports all ten BLK48 blocks (v4: blocks plus their split-off ramps and bridge stubs, 46 files) to kernel_streets\data
rem Needs Blender 4.5 LTS with the Arma 3 Object Builder add-on enabled. Double-click it, or run
rem it from this folder. If Blender is somewhere else, change BLENDER below.
setlocal
set "BLENDER=C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"
if not exist "%BLENDER%" (echo Blender not found at "%BLENDER%": edit BLENDER in this file & pause & exit /b 1)
cd /d "%~dp0"
if exist export_log_v4.txt del export_log_v4.txt
for %%F in (BLK48_*_export_v4.blend) do (
  echo Exporting %%F
  "%BLENDER%" --background "%%F" --python a3ob_setup_and_export_v4.py >> export_log_v4.txt 2>&1
)
echo.
echo Results:
findstr /C:"A3OB export" /C:"Error" /C:"Traceback" export_log_v4.txt
echo.
echo Full log: export_log_v4.txt. The P3Ds are in kernel_streets\data.
pause
