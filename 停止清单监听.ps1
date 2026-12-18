$pidPath=Join-Path $PSScriptRoot '写作语料/监听.pid'
if(Test-Path -LiteralPath $pidPath){Set-Content -LiteralPath $pidPath -Value 'stop'}
