@echo off
rem export_blk48_h_entrance_test_v1.bat: exports ONLY the block H entrance experiment
rem (BLK48_H_sump_frame_export_v6.blend) to kernel_streets\data\blk48_h.p3d, replacing the v5 one.
rem Re-run export_all_blk48_v5.bat afterwards to go back to the normal block H.
setlocal
set "BLENDER=C:\Program Files\Blender Foundation\Blender 4.5\blender.exe"
if not exist "%BLENDER%" (echo Blender not found at "%BLENDER%": edit BLENDER in this file & pause & exit /b 1)
cd /d "%~dp0"
"%BLENDER%" --background BLK48_H_sump_frame_export_v6.blend --python a3ob_setup_and_export_v4.py > export_log_h_entrance_test_v1.txt 2>&1
findstr /C:"A3OB export" /C:"Error" /C:"Traceback" export_log_h_entrance_test_v1.txt
pause
