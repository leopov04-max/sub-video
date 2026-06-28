param(
    [Parameter(Mandatory = $true)]
    [string]$Image,

    [Parameter(Mandatory = $true)]
    [string]$Audio,

    [Parameter(Mandatory = $true)]
    [string]$Out,

    [string]$Ass,

    [int]$Width = 1920,
    [int]$Height = 1080,
    [int]$Fps = 30,
    [int]$CRF = 16,
    [string]$Preset = "slow"
)

$ErrorActionPreference = "Stop"

if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    throw "ffmpeg not found. Install with: winget install Gyan.FFmpeg"
}
if (-not (Test-Path -LiteralPath $Image)) { throw "Image not found: $Image" }
if (-not (Test-Path -LiteralPath $Audio)) { throw "Audio not found: $Audio" }

$imagePath = (Resolve-Path -LiteralPath $Image).Path
$audioPath = (Resolve-Path -LiteralPath $Audio).Path
$vf = "scale=${Width}:${Height}:force_original_aspect_ratio=decrease,pad=${Width}:${Height}:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p"

if ($Ass) {
    if (-not (Test-Path -LiteralPath $Ass)) { throw "ASS not found: $Ass" }
    $assPath = (Resolve-Path -LiteralPath $Ass).Path.Replace("\", "/").Replace("'", "\\'")
    $vf = "$vf,ass='$assPath'"
}

$args = @(
    "-y",
    "-loop", "1",
    "-framerate", "$Fps",
    "-i", $imagePath,
    "-i", $audioPath,
    "-vf", $vf,
    "-c:v", "libx264",
    "-preset", $Preset,
    "-crf", "$CRF",
    "-c:a", "aac",
    "-b:a", "320k",
    "-shortest",
    "-movflags", "+faststart",
    $Out
)

& ffmpeg @args
