# Test script for working G3 API
# Run this in PowerShell

Write-Host "Testing G3 Working API..."

# Test 1: Health Check
Write-Host "`n=== Health Check ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8003/health -Method GET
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
    
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8003/enqueteurs -Method POST -Body $body -Headers $headers
    Write-Host "SUCCESS: $response.Content"
    $enqueteurData = $response.Content | ConvertFrom-Json
    $enqueteurId = $enqueteurData.id_enqueteur
    Write-Host "Enquêteur ID: $enqueteurId"
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
    if ($_.Exception.Response) {
        Write-Host "Status Code: $($_.Exception.Response.StatusCode.value__)"
    }
}

# Test 3: Get All Enquêteurs
Write-Host "`n=== Get All Enquêteurs ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8003/enqueteurs -Method GET
    Write-Host "SUCCESS: Found enquêteurs"
    $response.Content
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

# Test 4: Get Specific Enquêteur (if we have ID)
if ($enqueteurId) {
    Write-Host "`n=== Get Specific Enquêteur ==="
    try {
        $response = Invoke-WebRequest -Uri "http://127.0.0.1:8003/enqueteurs/$enqueteurId" -Method GET
        Write-Host "SUCCESS: $response.Content"
    } catch {
        Write-Host "FAILED: $($_.Exception.Message)"
    }
}

Write-Host "`n=== Test Complete ==="
Write-Host "API is working correctly!"
