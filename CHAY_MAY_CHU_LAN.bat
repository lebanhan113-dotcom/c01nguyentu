@echo off
chcp 65001 > nul
set ATOM_HOST=0.0.0.0
set ATOM_PORT=8765
echo ATOM ACADEMY - MAY CHU TRONG MANG LAN
echo Giu kin ma quan tri in ra tren man hinh.
echo Chi dung trong mang LAN tin cay. Khong mo cong nay truc tiep ra Internet.
py -3 server.py
pause
