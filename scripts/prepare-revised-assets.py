from pathlib import Path
import json,hashlib,shutil,os,sys
sys.stdout.reconfigure(encoding='utf-8')
P=Path(__file__).resolve().parents[1]
os.environ['MPLCONFIGDIR']=str(P/'qa/matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
D=json.loads((P/'content/research-snapshot.json').read_text(encoding='utf-8'))
dist=P/'dist';doc=dist/'documents';assets=dist/'assets/formulas';fig=dist/'assets/research'
source=P.parent/'Beyond_AUC_Revised.pdf'
if not source.exists():source=doc/'Beyond_AUC_Revised.pdf'
pdf_bytes=source.read_bytes()
assert hashlib.sha256(pdf_bytes).hexdigest()==D['meta']['canonicalSha256']
for d in [doc,assets,fig]:d.mkdir(parents=True,exist_ok=True)
# Chỉ loại từng file đã biết trong hai thư mục xuất bản; bản trước có trong git và ZIP backup.
for directory in [doc,assets]:
 target=directory.resolve()
 assert target.is_relative_to(dist.resolve()) and target not in [P.resolve(),dist.resolve()]
 for file in directory.iterdir():
  if file.is_file() and file.suffix.lower() in ['.png','.pdf','.csv','.json']:file.unlink()
(doc/'Beyond_AUC_Revised.pdf').write_bytes(pdf_bytes)
for i in range(1,6):shutil.copyfile(P/f'content/revised/REV-T{i}.csv',doc/f'REV-T{i}.csv')
for f in D['formulas']:
 for q in f['formulas']:
  figure=plt.figure(figsize=(9,1.1),dpi=160)
  figure.patch.set_alpha(0)
  text=figure.text(.02,.5,'$'+q['latex']+'$',fontsize=18,color='#103047',va='center')
  figure.canvas.draw()
  bbox=text.get_window_extent().transformed(figure.dpi_scale_trans.inverted()).expanded(1.04,1.4)
  out=dist/q['image'];figure.savefig(out,bbox_inches=bbox,pad_inches=.08,transparent=True);plt.close(figure)
  im=Image.open(out);q['displayWidth']=min(760,round(im.width/1.6))
page_image=P/'qa/revised-audit/revised_page_06.png'
if page_image.exists():im=Image.open(page_image)
else:
 import pypdfium2
 pdf=pypdfium2.PdfDocument(pdf_bytes);im=pdf[5].render(scale=1.5).to_pil().convert('RGB')
im.crop((153,375,820,612)).save(fig/'revised-figure1.png')
(P/'content/research-snapshot.json').write_text(json.dumps(D,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f"Assets Revised: {sum(len(f['formulas']) for f in D['formulas'])} ảnh công thức; một PDF chính; năm CSV; một hình trích PDF.")
