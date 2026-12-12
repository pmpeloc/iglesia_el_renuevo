set -e
D=/c/Users/pmpel/projects/iglesia_el_renuevo/predicas/SERIE_CASAS_DE_ORACION/4_Cantar_la_oracion/placas
cd "$D"
rm -f ./*.png
C="/c/Program Files/Google/Chrome/Application/chrome.exe"
W=$(cygpath -m "$D")
n=0
for f in 01_portada 02_punto_1 03_punto_1a 04_punto_1b 05_punto_2 06_punto_2a 07_punto_2b 08_punto_3 09_punto_3a 10_punto_3b 11_guia 12_bloque_1 13_bloque_2 14_bloque_3; do
  n=$((n+1))
  "$C" --headless=new --disable-gpu --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=5000 --screenshot="$W/$f.png" "file:///$W/placas.html#$n" 2>/dev/null || true
done
ls *.png | wc -l
