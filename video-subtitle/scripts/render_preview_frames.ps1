param(
    [Parameter(Mandatory = $true)]
    [string]$Video,

    [Parameter(Mandatory = $true)]
    [string]$Ass,

    [Parameter(Mandatory = $true)]
    [string[]]$Times,

    [Parameter(Mandatory = $true)]
    [string]$OutDir,

    [int]$Width = 1680,

    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path -LiteralPath $Video)) {
    throw "Video not found: $Video"
}
if (-not (Test-Path -LiteralPath $Ass)) {
    throw "ASS file not found: $Ass"
}

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

$assFilterPath = (Resolve-Path -LiteralPath $Ass).Path.Replace("\", "/").Replace("'", "\\'")
$videoPath = (Resolve-Path -LiteralPath $Video).Path

foreach ($timeGroup in $Times) {
    foreach ($time in ($timeGroup -split ",")) {
        $trimmed = $time.Trim()
        if (-not $trimmed) { continue }
        $safe = $trimmed -replace "[:\.]", "-"
        $outPath = Join-Path $OutDir ("preview_{0}.jpg" -f $safe)
        $vf = "ass='$assFilterPath',scale=$($Width):-1"
        $args = @(
            "-y",
            "-v", "error",
            "-i", $videoPath,
            "-ss", $trimmed,
            "-vf", $vf,
            "-frames:v", "1",
            $outPath
        )
        if ($DryRun) {
            Write-Output ("ffmpeg " + ($args -join " "))
        } else {
            & ffmpeg @args
            Write-Output $outPath
        }
    }
}
