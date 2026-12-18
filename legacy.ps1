$ErrorActionPreference='Stop'
$dest=New-Item -ItemType Directory -Path 'cache/legacy' -Force
$word=New-Object -ComObject KWPS.Application
try {
$word.AutomationSecurity=3
$word.DisplayAlerts=0
$oldLinks=$word.Options.UpdateLinksAtOpen; $word.Options.UpdateLinksAtOpen=$false
foreach($f in Get-ChildItem 'revision process' -File -Recurse -Filter '*.doc' | Where-Object Extension -eq '.doc'){
$hash=(Get-FileHash -LiteralPath $f.FullName).Hash
$target=Join-Path $dest.FullName "$hash.docx"
if(Test-Path -LiteralPath $target){continue}
$doc=$null
try{
$doc=$word.Documents.Open($f.FullName,$false,$true,$false)
"$($f.Name) $($doc.Revisions.Count) $($doc.Comments.Count)" | Add-Content cache/legacy.log
$doc.SaveAs($target,12)
} catch {Write-Output "$($f.Name) $_";break} finally {if($doc){$doc.Close(0)}}
}
} finally {$word.Options.UpdateLinksAtOpen=$oldLinks; if($word.Documents.Count -eq 0){$word.Quit()}}
