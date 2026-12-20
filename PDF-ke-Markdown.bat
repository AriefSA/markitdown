@echo off
setlocal
set "ROOT=%~dp0"
set "PY=%ROOT%.venv\Scripts\python.exe"
set "SIAP=%ROOT%.venv\.siap"

rem Setup dilewati hanya kalau .venv masih bisa dipakai (tidak hasil salinan/pindahan).
if exist "%SIAP%" "%PY%" -c "import markitdown" >nul 2>&1 && goto jalan

echo Menyiapkan dulu (butuh internet, sekali saja per komputer)...
for %%V in (3.12 3.13 3.14 3.11 3.10) do (
    py -%%V -c "" >nul 2>&1 && set "VERSI=%%V" && goto buat
)
echo Tidak ketemu Python 3.10 sampai 3.14. Pasang Python 3.12 dulu.
goto selesai

:buat
py -%VERSI% -m venv --clear "%ROOT%.venv" || goto gagal
"%PY%" -m pip install -e "%ROOT%packages\markitdown[pdf]" || goto gagal
type nul > "%SIAP%"

:jalan
"%PY%" "%ROOT%pdf_ke_markdown.py" %*
goto selesai

:gagal
echo Gagal menyiapkan. Cek pesan error di atas.

:selesai
echo.
pause
