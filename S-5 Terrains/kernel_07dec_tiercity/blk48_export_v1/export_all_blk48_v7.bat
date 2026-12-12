@echo off
rem export_all_blk48_v7.bat: exports all 46 BLK48 models to kernel_streets\data.
rem Blocks from the v7 blends (AI entrance points lifted above the terrain), ramps and stubs from v5.
rem Needs Blender 4.5 LTS with the Arma 3 Object Builder add-on enabled. If Blender is elsewhere, change BLENDER below.
setlocal
set "BLENDER=C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"
if not exist "%BLENDER%" (echo Blender not found at "%BLENDER%": edit BLENDER in this file & pause & exit /b 1)
cd /d "%~dp0"
if exist export_log_v7.txt del export_log_v7.txt
for %%F in (BLK48_*_export_v7.blend BLK48_*_ramp_export_v5.blend BLK48_*_stub_*_export_v5.blend) do (
  echo Exporting %%F
  "%BLENDER%" --background "%%F" --python a3ob_setup_and_export_v4.py >> export_log_v7.txt 2>&1
)
echo.
echo Results:
findstr /C:"A3OB export" /C:"Error" /C:"Traceback" export_log_v7.txt
echo.
echo Full log: export_log_v7.txt. The P3Ds are in kernel_streets\data.
pause
