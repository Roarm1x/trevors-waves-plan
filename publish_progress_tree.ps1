$ErrorActionPreference = 'Stop'
$dstDir = 'C:\Users\user\.gemini\antigravity\scratch\trevors-waves-plan'
python (Join-Path $dstDir 'sync_tree.py')
Set-Location $dstDir
git add -A
$status = git status --porcelain
if ($status) {
    git commit -m "Обновление Дерева прогресса"
    git push origin main
}
