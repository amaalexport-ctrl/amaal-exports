$port = 8080
$listener = New-Object System.Net.HttpListener
$listener.Prefixes.Add("http://localhost:$port/")
$listener.Start()

Write-Host "Listening on http://localhost:$port/"

try {
    while ($listener.IsListening) {
        $context = $listener.GetContext()
        $request = $context.Request
        $response = $context.Response
        
        if ($request.Url.LocalPath -eq "/api/inquiry" -and $request.HttpMethod -eq "POST") {
            $reader = New-Object System.IO.StreamReader($request.InputStream)
            $body = $reader.ReadToEnd()
            $reader.Close()
            
            Write-Host "--- INQUIRY RECEIVED (PowerShell Server) ---" -ForegroundColor Green
            Write-Host $body -ForegroundColor Cyan
            Write-Host "-------------------------------------------" -ForegroundColor Green
            
            $response.ContentType = "application/json"
            $json = '{"success":true,"message":"Inquiry received in PowerShell Demo Mode!"}'
            $bytes = [System.Text.Encoding]::UTF8.GetBytes($json)
            $response.ContentLength64 = $bytes.Length
            $response.OutputStream.Write($bytes, 0, $bytes.Length)
        } else {
            $localPath = "C:\Users\amala\.gemini\antigravity\scratch\spice-exports" + $request.Url.LocalPath
            if ($localPath -eq "C:\Users\amala\.gemini\antigravity\scratch\spice-exports/") {
                $localPath = "C:\Users\amala\.gemini\antigravity\scratch\spice-exports\index.html"
            }
            $localPath = $localPath -replace '/', '\'
            
            if (Test-Path -Path $localPath -PathType Leaf) {
                $ext = [System.IO.Path]::GetExtension($localPath).ToLower()
                $mime = "application/octet-stream"
                if ($ext -eq ".html") { $mime = "text/html" }
                elseif ($ext -eq ".css") { $mime = "text/css" }
                elseif ($ext -eq ".js") { $mime = "application/javascript" }
                elseif ($ext -eq ".png") { $mime = "image/png" }
                elseif ($ext -eq ".jpg" -or $ext -eq ".jpeg") { $mime = "image/jpeg" }
                
                $response.ContentType = $mime
                $content = [System.IO.File]::ReadAllBytes($localPath)
                $response.ContentLength64 = $content.Length
                $response.OutputStream.Write($content, 0, $content.Length)
            } else {
                $response.StatusCode = 404
            }
        }
        $response.Close()
    }
} finally {
    $listener.Stop()
}
