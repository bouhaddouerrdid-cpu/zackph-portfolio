# Screenshot of a page, scrolled to an element. Needs: python -m http.server 8765 (from the root).
param([string]$Page = "index.html", [string]$Sel = "body", [string]$Out = "shot.png", [int]$W = 1440, [int]$H = 900, [int]$Port = 8765)
$root = Split-Path $PSScriptRoot
$wrap = Join-Path $root "_shot.html"
@"
<!DOCTYPE html><body style="margin:0;overflow:hidden"><iframe id="f" src="$Page" style="border:0;width:${W}px;height:${H}px"></iframe>
<script>document.getElementById('f').onload=function(){var w=this.contentWindow;w.document.documentElement.style.scrollBehavior='auto';setTimeout(function(){var el=w.document.querySelector('$Sel');if(el)w.scrollTo(0,el.getBoundingClientRect().top+w.scrollY);},1500);};</script>
"@ | Set-Content $wrap -Encoding utf8
$file = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Out)
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --disable-gpu --hide-scrollbars "--window-size=$W,$H" --virtual-time-budget=8000 "--screenshot=$file" "http://localhost:$Port/_shot.html" 2>$null | Out-Null
Start-Sleep -Milliseconds 500
Remove-Item $wrap -Force
