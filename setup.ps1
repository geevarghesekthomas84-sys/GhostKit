Write-Host "========================================" -ForegroundColor Green
Write-Host "    GhostKit Environment Setup" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green

$directories = @("tools", "scripts", "models")
foreach ($dir in $directories) {
    if (-not (Test-Path -Path $dir)) {
        New-Item -ItemType Directory -Path $dir | Out-Null
        Write-Host "[+] Created directory: $dir"
    } else {
        Write-Host "[i] Directory already exists: $dir"
    }
}

Write-Host "`n[+] Downloading Windows Portable Python (Embeddable ZIP)..."
$pythonZip = "tools\python.zip"
$pythonDir = "tools\python"
$pythonUrl = "https://www.python.org/ftp/python/3.11.9/python-3.11.9-embed-amd64.zip"

if (-not (Test-Path -Path $pythonDir)) {
    Invoke-WebRequest -Uri $pythonUrl -OutFile $pythonZip
    Expand-Archive -Path $pythonZip -DestinationPath $pythonDir
    Remove-Item $pythonZip

    # Fixing python311._pth to allow site packages
    $pthFile = "$pythonDir\python311._pth"
    $pthContent = Get-Content $pthFile
    $pthContent = $pthContent -replace "#import site", "import site"
    Set-Content -Path $pthFile -Value $pthContent
    Write-Host "[+] Python downloaded and extracted to $pythonDir"
    
    # Download get-pip
    Write-Host "[+] Installing pip..."
    Invoke-WebRequest -Uri "https://bootstrap.pypa.io/get-pip.py" -OutFile "$pythonDir\get-pip.py"
    & "$pythonDir\python.exe" "$pythonDir\get-pip.py"
    
    # Install requests
    Write-Host "[+] Installing 'requests' package..."
    & "$pythonDir\Scripts\pip.exe" install requests
} else {
    Write-Host "[i] Portable Python already installed."
}

Write-Host "`n[!] Setup complete for core scripts."
Write-Host "[!] Note: For Nmap and Wireshark, please manually place their portable folders inside 'tools/nmap' and 'tools/wireshark'." -ForegroundColor Yellow
Write-Host "[!] Ensure 'tools/nmap/nmap.exe' is available for the network audit script." -ForegroundColor Yellow
