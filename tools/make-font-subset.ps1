# 重新生成中文字体子集（页面文案改动后跑一次）
# 依赖：Python 3 + pip install fonttools brotli；字库用 Windows 自带 Noto Sans SC 可变字体
# 用法：在站点根目录执行  powershell -File tools\make-font-subset.ps1

$root   = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$chars  = Join-Path $root 'fonts\chars.txt'
$dst    = Join-Path $root 'fonts\navsans-sc.woff2'
$fontSrc = 'C:\Windows\Fonts\NotoSansSC-VF.ttf'
if(-not (Test-Path -LiteralPath $fontSrc)){ Write-Error "缺少字库 $fontSrc（需系统安装 Noto Sans SC）"; exit 1 }

$all = New-Object 'System.Collections.Generic.HashSet[int]'
foreach($f in 'index.html','nav.html','resume.html','demo.html'){
  $p = Join-Path $root $f
  if(-not (Test-Path -LiteralPath $p)){ continue }
  $t = [IO.File]::ReadAllText($p,[Text.Encoding]::UTF8)
  $t = [regex]::Replace($t,'<style[\s\S]*?</style>',' ')
  $t = [regex]::Replace($t,'<[^>]+>',' ')
  foreach($ch in $t.ToCharArray()){ if([int]$ch -gt 31){ [void]$all.Add([int]$ch) } }
}
for($i=32;$i -lt 127;$i++){ [void]$all.Add($i) }
$text = ($all | Sort-Object | ForEach-Object { [char]$_ }) -join ''
[IO.File]::WriteAllText($chars,$text,(New-Object Text.UTF8Encoding($false)))
Write-Host "chars.txt 已更新，共 $($all.Count) 个字符"

python -m fontTools.subset $fontSrc --text-file=$chars --flavor=woff2 `
  --layout-features='kern,liga,calt,tnum,locl' --name-IDs='1,2,16,17' `
  --no-hinting --desubroutinize --drop-tables+=DSIG --output-file=$dst
Write-Host "已生成 $dst"