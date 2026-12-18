"""Nhúng ảnh WebP và phông WOFF trong assets/ vào src/game.html.
Chạy: python3 src/build.py          -> index.html (bản App) + demo/ban-test-co-nut-demo.html (bản test)
      python3 src/build.py --repo   -> app/index.html (bản App) + index.html (bản test, cho GitHub Pages)"""
from pathlib import Path
import base64,json,os,sys
os.chdir(Path(__file__).resolve().parent.parent)
images={p.stem:'data:image/webp;base64,'+base64.b64encode(p.read_bytes()).decode() for p in sorted(Path('assets').glob('*.webp'))}
html=Path('src/game.html').read_text(encoding='utf-8').replace('__ASSETS__',json.dumps(images))
for f,license in [('Baloo','baloo2'),('Nunito','nunito')]:
 html=html.replace('__'+f+'__',base64.b64encode(Path('assets/'+f+'.woff').read_bytes()).decode()).replace('<style>','<!-- '+Path('assets/'+license+'-OFL.txt').read_text(encoding='utf-8').replace('--','—')+' -->\n<style>')
targets=[(0,'app/index.html'),(1,'index.html')] if '--repo' in sys.argv else [(0,'index.html'),(1,'demo/ban-test-co-nut-demo.html')]
for test,path in targets:
 Path(path).parent.mkdir(parents=True,exist_ok=True)
 Path(path).write_text(html.replace('__TEST__',str(test)),encoding='utf-8')
 print('Đã tạo',path)
