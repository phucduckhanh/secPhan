"""Xuất docs/HUONG-DAN.md thành PDF tiếng Việt: pandoc (Markdown → HTML) rồi Chromium (Playwright của Node) in PDF.
Dùng: python3 scripts/huong_dan_pdf.py 2.0.0 → docs/secPhan-huong-dan-2.0.0.pdf (đính kèm Release vX.Y.Z)."""
import os, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = """
body{font-family:'DejaVu Sans','Liberation Sans',sans-serif;font-size:10.5pt;line-height:1.45;color:#1b1b1b;margin:0}
h1{font-size:20pt;color:#1565c0;border-bottom:2px solid #1565c0;padding-bottom:4px}
h2{font-size:14.5pt;color:#1565c0;margin-top:22px;page-break-after:avoid}
h3{font-size:12pt;color:#6a1b9a;margin-top:14px;page-break-after:avoid}
table{border-collapse:collapse;width:100%;margin:8px 0;font-size:9pt;page-break-inside:auto}
th,td{border:1px solid #c7cbd1;padding:3px 5px;vertical-align:top}
th{background:#e3f2fd}
tr{page-break-inside:avoid}
blockquote{border-left:4px solid #ff9800;background:#fff8e1;margin:8px 0;padding:6px 10px}
code{font-family:'DejaVu Sans Mono',monospace;font-size:9pt}
hr{border:0;border-top:1px solid #ddd}
"""
def main(ver):
    src = os.path.join(ROOT, 'docs', 'HUONG-DAN.md')
    out = os.path.join(ROOT, 'docs', f'secPhan-huong-dan-{ver}.pdf')
    with tempfile.TemporaryDirectory() as d:
        css = os.path.join(d, 's.css'); open(css, 'w').write(CSS)
        html = os.path.join(d, 'h.html')
        subprocess.run(['pandoc', src, '-f', 'gfm', '-t', 'html5', '-s', '--metadata', f'pagetitle=Hướng dẫn secPhan {ver}', '--css', css, '--embed-resources', '-o', html], check=True)
        js = os.path.join(d, 'p.js')
        open(js, 'w').write("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2]);await p.pdf({path:process.argv[3],format:'A4',printBackground:true,margin:{top:'16mm',bottom:'16mm',left:'14mm',right:'14mm'},
displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:8px;width:100%;text-align:center;color:#888">secPhan '+process.argv[4]+' · Hướng dẫn · trang <span class="pageNumber"></span>/<span class="totalPages"></span></div>'});await b.close();})();""")
        subprocess.run(['node', js, html, out, ver], check=True)
    print(out)
if __name__ == '__main__':
    main(sys.argv[1])
