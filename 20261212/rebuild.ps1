$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    python sources/build_lesson.py
    if ($LASTEXITCODE) { throw 'Source generation failed' }
    npx --yes @marp-team/marp-cli 20261212.md --html -o 20261212.html
    if ($LASTEXITCODE) { throw 'Marp export failed' }
    python sources/finalize_html.py
    if ($LASTEXITCODE) { throw 'HTML finalization failed' }
} finally { Pop-Location }
