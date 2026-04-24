# Simple test for G3 API
# Run this in PowerShell

Write-Host "Testing G3 API..."

# Test 1: Health Check
Write-Host "`n=== Health Check ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8001/health -Method GET
    Write-Host "SUCCESS: $response.Content"
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

# Test 2: Create Enquêteur
Write-Host "`n=== Create Enquêteur ==="
try {
    $body = @{
        nom = "Mohamed"
        prenom = "Benali"
        email = "mohamed@test.com"
        password = "123456"
        telephone = "213555123456"
    } | ConvertTo-Json
    
    $headers = @{
        "Content-Type" = "application/json"
    }
    
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8001/enqueteurs -Method POST -Body $body -Headers $headers
    Write-Host "SUCCESS: $response.Content"
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

# Test 3: Get All Enquêteurs
Write-Host "`n=== Get All Enquêteurs ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8001/enqueteurs -Method GET
    Write-Host "SUCCESS: Found $($response.Content.Length) characters in response"
    $response.Content
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

Write-Host "`n=== Test Complete ==="
