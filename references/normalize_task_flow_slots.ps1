param(
    [Parameter(Mandatory = $true)]
    [string]$ImagePath
)

$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Drawing

function Add-RoundedRectangle {
    param(
        [System.Drawing.Drawing2D.GraphicsPath]$Path,
        [float]$X,
        [float]$Y,
        [float]$Width,
        [float]$Height,
        [float]$Radius
    )

    $diameter = $Radius * 2
    $Path.AddArc($X, $Y, $diameter, $diameter, 180, 90)
    $Path.AddArc($X + $Width - $diameter, $Y, $diameter, $diameter, 270, 90)
    $Path.AddArc($X + $Width - $diameter, $Y + $Height - $diameter, $diameter, $diameter, 0, 90)
    $Path.AddArc($X, $Y + $Height - $diameter, $diameter, $diameter, 90, 90)
    $Path.CloseFigure()
}

$resolved = (Resolve-Path -LiteralPath $ImagePath).Path
$source = [System.Drawing.Image]::FromFile($resolved)
$bitmap = New-Object System.Drawing.Bitmap $source.Width, $source.Height, ([System.Drawing.Imaging.PixelFormat]::Format24bppRgb)
$graphics = [System.Drawing.Graphics]::FromImage($bitmap)

try {
    $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $graphics.DrawImageUnscaled($source, 0, 0)

    # ImageGen rendered 14 slots in the Extend response panel. Normalize only
    # that slot strip to the canonical 12-position board.
    $panelBrush = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(255, 241, 241, 241))
    $graphics.FillRectangle($panelBrush, 673, 852, 457, 43)

    $pen = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(255, 40, 40, 40)), 1.4
    $pen.DashPattern = [single[]](5, 3)
    $slotWidth = 34
    $slotHeight = 34
    $gap = 4
    $startX = 675
    $startY = 857

    for ($index = 0; $index -lt 12; $index++) {
        $path = New-Object System.Drawing.Drawing2D.GraphicsPath
        try {
            Add-RoundedRectangle -Path $path -X ($startX + $index * ($slotWidth + $gap)) -Y $startY -Width $slotWidth -Height $slotHeight -Radius 5
            $graphics.DrawPath($pen, $path)
        }
        finally {
            $path.Dispose()
        }
    }

    $temporaryPath = "$resolved.normalized.png"
    $bitmap.Save($temporaryPath, [System.Drawing.Imaging.ImageFormat]::Png)
}
finally {
    if ($pen) { $pen.Dispose() }
    if ($panelBrush) { $panelBrush.Dispose() }
    if ($graphics) { $graphics.Dispose() }
    if ($bitmap) { $bitmap.Dispose() }
    if ($source) { $source.Dispose() }
}

Move-Item -LiteralPath $temporaryPath -Destination $resolved -Force
