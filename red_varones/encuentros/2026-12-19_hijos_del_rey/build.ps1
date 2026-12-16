# Imprime hijos_del_rey.html a PDF con Chrome headless y saca miniaturas para revisar.
$d = $PSScriptRoot
$pdf = Join-Path $d 'Encuentro 04 - Hijos del Rey (varones).pdf'
$url = 'file:///' + (Join-Path $d 'hijos_del_rey.html').Replace('\', '/')
Start-Process -Wait -FilePath 'C:/Program Files/Google/Chrome/Application/chrome.exe' -ArgumentList @(
  '--headless=new', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=15000',
  "--user-data-dir=$env:TEMP\chrome_hdr", "`"--print-to-pdf=$pdf`"", $url)
pdftoppm -r 45 -png "$pdf" "$env:TEMP\hdr"
Get-Item $pdf | Select-Object Name, Length
