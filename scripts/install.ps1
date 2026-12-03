# Requires Python 3 on PATH. Never installs dependencies.
$ErrorActionPreference = 'Stop'
& python (Join-Path $PSScriptRoot 'install.py') @args
exit $LASTEXITCODE
