"""Build local previews (dark + light) of README.md using GitHub's own markdown renderer (gh api markdown).
Hard line breaks added by that API are removed so the preview matches README rendering."""
import re, subprocess, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b = subprocess.run(["gh","api","markdown","-f","mode=markdown","-f","context=asifahsaan/asifahsaan","-F","text=@README.md"],cwd=root,capture_output=True,text=True,encoding="utf-8").stdout
def page(bg,fg):
    return f'<!doctype html><meta charset=utf-8><style>body{{margin:0;background:{bg};color:{fg};font:16px/1.5 -apple-system,Segoe UI,Helvetica,Arial,sans-serif}}main{{max-width:880px;margin:0 auto;padding:32px}}h2,h3{{border-bottom:1px solid #8884;padding-bottom:.3em}}a{{color:#4493f8}}table{{border-collapse:collapse;width:100%}}td{{border:1px solid #8884;padding:10px;vertical-align:top}}pre{{background:#8881;padding:14px;border-radius:6px;overflow:auto}}img{{max-width:100%}}</style><main>{b}</main>'
open(os.path.join(root,"preview-dark.html"),"w",encoding="utf-8").write(page("#0d1117","#e6edf3"))
open(os.path.join(root,"preview-light.html"),"w",encoding="utf-8").write(page("#ffffff","#1f2328"))
