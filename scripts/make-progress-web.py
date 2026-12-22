import openpyxl, json, html, base64, sys
p=sys.argv[1]  # 用法: python3 make-progress-web.py <tracker.xlsx> [输出.html]
import os,datetime
today=datetime.date.today().isoformat()
wb=openpyxl.load_workbook(p)
data={}
for ws in wb.worksheets:
    rows=[[ '' if c is None else str(c) for c in r] for r in ws.iter_rows(values_only=True)]
    data[ws.title]=rows
out=sys.argv[2] if len(sys.argv)>2 else 'creator-progress-web.html'
tpl='''<!DOCTYPE html><html lang="zh"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>达人进度网页版</title><style>
body{font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;margin:0;background:#f6f7f9;color:#222}
header{position:sticky;top:0;background:#fff;padding:10px 14px;box-shadow:0 1px 6px #0002;z-index:5}
h1{font-size:18px;margin:0 0 8px}.tabs button{border:1px solid #ccc;background:#fff;padding:6px 14px;border-radius:16px;margin-right:6px;cursor:pointer}
.tabs button.on{background:#ff6a3d;color:#fff;border-color:#ff6a3d}
input{padding:6px 10px;border:1px solid #ccc;border-radius:8px;width:220px;margin-left:8px}
.wrap{overflow:auto;max-height:calc(100vh - 110px)}table{border-collapse:collapse;background:#fff;font-size:13px;min-width:100%}
th{position:sticky;top:0;background:#ffe9df;padding:8px;text-align:left;white-space:nowrap;z-index:2}
td{padding:7px 8px;border-bottom:1px solid #eee;vertical-align:top;max-width:420px;white-space:pre-wrap;word-break:break-word}
tr{cursor:pointer}tr:hover td{background:#fff7e6}tr.sel td{background:#ffe58a!important}td.col{background:#fff3c4}
.copy{border:1px solid #ff6a3d;color:#ff6a3d;background:#fff;border-radius:6px;padding:2px 8px;cursor:pointer;white-space:nowrap}
</style></head><body><header><h1>达人进度网页版 <small style="color:#888;font-weight:normal">点哪行亮哪行 · __TODAY__</small></h1>
<div class="tabs" id="tabs"></div><p style="margin:8px 0 0"><button id="dl" onclick="dlXlsx(this)" style="background:#ff6a3d;color:#fff;border:0;padding:7px 16px;border-radius:8px;font-size:14px;cursor:pointer">下载Excel（WPS打开）</button></p></header><div class="wrap"><table id="t"></table></div>
<script>
const DATA=__DATA__;let cur=Object.keys(DATA)[0],q='';
const tabs=document.getElementById('tabs');
function renderTabs(){tabs.innerHTML=Object.keys(DATA).map(k=>`<button class="${k==cur?'on':''}" onclick="cur='${k}';renderTabs();render()">${k}</button>`).join('')+`<input placeholder="搜达人ID/关键词" oninput="q=this.value;render()">`}
function render(){const rows=DATA[cur];const head=rows[0];let h='<tr>'+head.map(x=>`<th>${x}</th>`).join('')+(head.some(x=>x.includes('优化方案')||x=='详情')?'<th>操作</th>':'')+'</tr>';
rows.slice(1).forEach((r,i)=>{if(q&&!r.join(' ').toLowerCase().includes(q.toLowerCase()))return;
h+=`<tr onclick="sel(this,event)">`+r.map((c,j)=>`<td data-j="${j}">${c.replace(/</g,'&lt;')}</td>`).join('');
const oi=head.findIndex(x=>x.includes('优化方案'));const di=oi>=0?oi:head.indexOf('详情');if(di>=0)h+=`<td><button class="copy" onclick="event.stopPropagation();copyText(DATA[cur][${i+1}][${di}],this)">复制详情/优化方案</button></td>`;
h+='</tr>'});
document.getElementById('t').innerHTML=h}
function sel(tr,e){document.querySelectorAll('tr.sel').forEach(x=>x.classList.remove('sel'));document.querySelectorAll('td.col').forEach(x=>x.classList.remove('col'));
tr.classList.add('sel');const j=e.target.dataset.j;if(j!==undefined)document.querySelectorAll(`td[data-j="${j}"]`).forEach(x=>x.classList.add('col'))}
function copyText(t,btn){const done=()=>{btn.textContent='已复制 ✓';setTimeout(()=>btn.textContent='复制详情/优化方案',2000)};
const ta=document.createElement('textarea');ta.value=t;ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.focus();ta.select();
try{if(document.execCommand('copy')){done();ta.remove();return}}catch(e){}
ta.remove();
if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(done).catch(()=>{btn.textContent='复制失败，长按选中文字复制'})}
else{btn.textContent='复制失败，长按选中文字复制'}}
const XLSX_B64="__XLSX__";
function dlXlsx(btn){try{const bin=atob(XLSX_B64);const bytes=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)bytes[i]=bin.charCodeAt(i);
const blob=new Blob([bytes],{type:'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'});
const url=URL.createObjectURL(blob);const a=document.createElement('a');a.href=url;a.download='creator-daily-report-__TODAY__.xlsx';
document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),4000);
btn.textContent='已开始下载 ✓';setTimeout(()=>btn.textContent='下载Excel（WPS打开）',2500);}
catch(e){btn.textContent='下载失败，请点聊天里的Excel附件'}}
renderTabs();render();
</script></body></html>'''
open(out,'w').write(tpl.replace('__TODAY__',today).replace('__DATA__',json.dumps(data,ensure_ascii=False)).replace('__XLSX__',base64.b64encode(open(p,'rb').read()).decode()))
print(out)
