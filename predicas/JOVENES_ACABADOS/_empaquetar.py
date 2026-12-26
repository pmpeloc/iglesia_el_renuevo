# Imágenes -> img/, control visual de las 14 placas y ZIP para Renuevo Presenter
import glob,os,sys,subprocess,zipfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
S=sys.argv[1]; D='diapositivas_jovenes_acabados.html'
for p in glob.glob(os.path.expanduser('~/Downloads/ja_*.png')):
    Image.open(p).convert('RGB').resize((1080,1080),Image.LANCZOS).save('img/'+os.path.basename(p)[3:-4]+'.jpg',quality=88)
url='file:///'+os.path.abspath(D).replace('\\','/')
def shot(n):
    subprocess.run([r'C:\Program Files\Google\Chrome\Application\chrome.exe','--headless=new','--disable-gpu',f'--user-data-dir={S}/prof{n}','--window-size=1920,1080','--hide-scrollbars','--virtual-time-budget=4000',f'--screenshot={S}/p{n:02}.png',f'{url}#{n}'],stderr=subprocess.DEVNULL,timeout=50)
with ThreadPoolExecutor(3) as e: list(e.map(shot,range(1,15)))
o=Image.new('RGB',(4*480,4*270),'gray')
for n in range(1,15): o.paste(Image.open(f'{S}/p{n:02}.png').convert('RGB').resize((476,268)),((n-1)%4*480,(n-1)//4*270))
o.save(S+'/placas.png')
Z='Jovenes_acabados_26-12_14placas_RenuevoPresenter.zip'
with zipfile.ZipFile(Z,'w',zipfile.ZIP_DEFLATED) as z:
    z.write(D,'Jovenes_acabados/'+D)
    for f in sorted(glob.glob('img/*.jpg')): z.write(f,'Jovenes_acabados/img/'+os.path.basename(f))
print(len(glob.glob('img/*.jpg')),'imágenes;',os.path.getsize(Z)//1024,'KB'); 
