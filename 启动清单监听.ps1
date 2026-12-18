$ErrorActionPreference='Stop'
$process=Start-Process -FilePath (Get-Command pythonw.exe).Source -ArgumentList '-X utf8 queue_status.py --watch' -WorkingDirectory $PSScriptRoot -WindowStyle Hidden -PassThru
Start-Sleep -Seconds 2
if ($process.HasExited){throw '清单监听未启动'}
Write-Output $process.Id
