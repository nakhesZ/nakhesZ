# statusline.ps1 - Barra de estado de Claude Code para PowerShell (Windows)
# Muestra: modelo | contexto usado | limite de 5 horas | limite semanal
# Campos segun la documentacion oficial: https://code.claude.com/docs/en/statusline.md
$ErrorActionPreference = 'SilentlyContinue'

$raw = $input | Out-String
try { $d = $raw | ConvertFrom-Json } catch { Write-Output 'Claude'; exit 0 }

function Barra([double]$p) {
    $p = [math]::Max(0, [math]::Min(100, $p))
    $n = [int][math]::Round($p / 10)
    return ('#' * $n) + ('-' * (10 - $n))
}

function Hora($unix) {
    if (-not $unix) { return '?' }
    $t = [DateTimeOffset]::FromUnixTimeSeconds([int64]$unix).ToLocalTime()
    if ($t.Date -eq (Get-Date).Date) { return $t.ToString('HH:mm') }
    return $t.ToString('dd/MM HH:mm')
}

$partes = @()
if ($d.model.display_name) { $partes += $d.model.display_name }

$ctx = $d.context_window.used_percentage
if ($null -ne $ctx) { $partes += ('Contexto {0:N0}%' -f [double]$ctx) }

$rl = $d.rate_limits
if ($rl) {
    $h5 = $rl.five_hour
    if ($h5 -and ($null -ne $h5.used_percentage)) {
        $p = [double]$h5.used_percentage
        $partes += ('5h [{0}] {1:N0}% (renueva {2})' -f (Barra $p), $p, (Hora $h5.resets_at))
    }
    $wk = $rl.seven_day
    if ($wk -and ($null -ne $wk.used_percentage)) {
        $p = [double]$wk.used_percentage
        $partes += ('Semana [{0}] {1:N0}% (renueva {2})' -f (Barra $p), $p, (Hora $wk.resets_at))
    }
} else {
    $partes += 'Limites: salen tras la primera respuesta'
}

Write-Output ($partes -join '  |  ')
