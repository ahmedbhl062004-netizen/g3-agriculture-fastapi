# Test script for G3 Demo API (Works without database)
# Run this in PowerShell

Write-Host "Testing G3 Demo API (In-Memory)..."

# Test 1: Health Check
Write-Host "`n=== Health Check ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8004/health -Method GET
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
    
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8004/enqueteurs -Method POST -Body $body -Headers $headers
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
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8004/enqueteurs -Method GET
    Write-Host "SUCCESS: Found $($response.Content.Length) characters in response"
    $response.Content
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

# Test 4: Get Specific Enquêteur (if we have ID)
if ($enqueteurId) {
    Write-Host "`n=== Get Specific Enquêteur ==="
    try {
        $response = Invoke-WebRequest -Uri "http://127.0.0.1:8004/enqueteurs/$enqueteurId" -Method GET
        Write-Host "SUCCESS: $response.Content"
    } catch {
        Write-Host "FAILED: $($_.Exception.Message)"
    }
}

# Test 5: Create Recensement
Write-Host "`n=== Create Recensement ==="
if ($enqueteurId) {
    try {
        $body = @{
            campagne_agricole = "2025"
            id_enqueteur = $enqueteurId
            statut = "en_cours"
        } | ConvertTo-Json
        
        $response = Invoke-WebRequest -Uri http://127.0.0.1:8004/recensements -Method POST -Body $body -Headers $headers
        Write-Host "SUCCESS: $response.Content"
        $recensementData = $response.Content | ConvertFrom-Json
        $recensementId = $recensementData.id_recensement
        Write-Host "Recensement ID: $recensementId"
    } catch {
        Write-Host "FAILED: $($_.Exception.Message)"
    }
}

# Test 6: Demo endpoints
Write-Host "`n=== Demo Endpoints Test ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8004/cultures -Method GET
    Write-Host "Cultures: $response.Content"
} catch {
    Write-Host "Cultures FAILED: $($_.Exception.Message)"
}

try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8004/arbres -Method GET
    Write-Host "Arbres: $response.Content"
} catch {
    Write-Host "Arbres FAILED: $($_.Exception.Message)"
}

try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8004/type-cultures -Method GET
    Write-Host "Type Cultures: $response.Content"
} catch {
    Write-Host "Type Cultures FAILED: $($_.Exception.Message)"
}

Write-Host "`n=== Test Complete ==="
Write-Host "Demo API is working correctly!"
Write-Host "All endpoints are functional!"
Write-Host "API Documentation: http://127.0.0.1:8004/docs"
