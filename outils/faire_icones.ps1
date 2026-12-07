# Rend outils/icone.svg en PNG (180 pour l'iPad, 192 et 512 pour le manifeste) avec Edge sans fenêtre.
# Lancer depuis le dossier du projet :  powershell -ExecutionPolicy Bypass -File outils\faire_icones.ps1
$edge = "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"
$svg  = (Resolve-Path "outils\icone.svg").Path
$tmp  = Join-Path $env:TEMP "icone-solitaire.html"
New-Item -ItemType Directory -Force icones | Out-Null
foreach ($t in 180, 192, 512) {
  $html = "<!DOCTYPE html><html><body style='margin:0;overflow:hidden'><img src='file:///$($svg -replace '\\','/')' width='$t' height='$t' style='display:block'></body></html>"
  Set-Content -Path $tmp -Value $html -Encoding utf8
  $out = (Join-Path (Get-Location) "icones\icone-$t.png")
  & $edge --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 "--window-size=$t,$t" "--screenshot=$out" "file:///$($tmp -replace '\\','/')" | Out-Null
  Write-Output "icones\icone-$t.png"
}
Remove-Item $tmp
