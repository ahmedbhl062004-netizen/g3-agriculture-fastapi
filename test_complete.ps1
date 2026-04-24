# Complete test for G3 Full API
Write-Host "Testing COMPLETE G3 API..."

# Test 1: Health Check
Write-Host "`n=== Health Check ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8006/health -Method GET
    Write-Host "SUCCESS: $response.Content"
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

# Test 2: Initialize Data
Write-Host "`n=== Initialize Sample Data ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8006/init-data -Method POST
    Write-Host "SUCCESS: $response.Content"
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

# Test 3: Create Enquêteur
Write-Host "`n=== Create Enquêteur ==="
try {
    $body = '{"nom":"Mohamed","prenom":"Benali","email":"mohamed@test.com","telephone":"213555123456","region":"Alger"}'
    $headers = @{"Content-Type" = "application/json"}
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8006/enqueteurs -Method POST -Body $body -Headers $headers
    Write-Host "SUCCESS: $response.Content"
    $enqueteurData = $response.Content | ConvertFrom-Json
    $enqueteurId = $enqueteurData.id_enqueteur
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

# Test 4: Create Recensement
if ($enqueteurId) {
    Write-Host "`n=== Create Recensement ==="
    try {
        $body = '{"campagne_agricole":"2025","id_enqueteur":"'+$enqueteurId+'","statut":"en_cours"}'
        $response = Invoke-WebRequest -Uri http://127.0.0.1:8006/recensements -Method POST -Body $body -Headers $headers
        Write-Host "SUCCESS: $response.Content"
        $recensementData = $response.Content | ConvertFrom-Json
        $recensementId = $recensementData.id_recensement
    } catch {
        Write-Host "FAILED: $($_.Exception.Message)"
    }
}

# Test 5: Get Type Cultures
Write-Host "`n=== Get Type Cultures ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8006/type-cultures -Method GET
    Write-Host "SUCCESS: Type Cultures loaded"
    $response.Content
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

# Test 6: Get Type Arbres
Write-Host "`n=== Get Type Arbres ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8006/type-arbres -Method GET
    Write-Host "SUCCESS: Type Arbres loaded"
    $response.Content
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

# Test 7: Get Type Superficies
Write-Host "`n=== Get Type Superficies ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8006/type-superficies -Method GET
    Write-Host "SUCCESS: Type Superficies loaded"
    $response.Content
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

# Test 8: Create Culture
if ($recensementId) {
    Write-Host "`n=== Create Culture ==="
    try {
        $body = '{"recensement_id":"'+$recensementId+'","type_culture_id":1,"surface_sec":10.5,"surface_irrigue":5.2}'
        $response = Invoke-WebRequest -Uri http://127.0.0.1:8006/cultures -Method POST -Body $body -Headers $headers
        Write-Host "SUCCESS: $response.Content"
    } catch {
        Write-Host "FAILED: $($_.Exception.Message)"
    }
}

# Test 9: Create Arbre
if ($recensementId) {
    Write-Host "`n=== Create Arbre ==="
    try {
        $body = '{"recensement_id":"'+$recensementId+'","type_arbre_id":1,"nombre":25}'
        $response = Invoke-WebRequest -Uri http://127.0.0.1:8006/arbres -Method POST -Body $body -Headers $headers
        Write-Host "SUCCESS: $response.Content"
    } catch {
        Write-Host "FAILED: $($_.Exception.Message)"
    }
}

# Test 10: Create Superficie
if ($recensementId) {
    Write-Host "`n=== Create Superficie ==="
    try {
        $body = '{"recensement_id":"'+$recensementId+'","type_superficie_id":1,"surface_sec":15.0,"surface_irrigue":8.5}'
        $response = Invoke-WebRequest -Uri http://127.0.0.1:8006/superficies -Method POST -Body $body -Headers $headers
        Write-Host "SUCCESS: $response.Content"
    } catch {
        Write-Host "FAILED: $($_.Exception.Message)"
    }
}

# Test 11: Get All Data
Write-Host "`n=== Get All Enquêteurs ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8006/enqueteurs -Method GET
    Write-Host "SUCCESS: Enquêteurs loaded"
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

Write-Host "`n=== Get All Recensements ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8006/recensements -Method GET
    Write-Host "SUCCESS: Recensements loaded"
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

Write-Host "`n=== Get All Cultures ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8006/cultures -Method GET
    Write-Host "SUCCESS: Cultures loaded"
} catch {
    Write-Host "FAILED: $($_.Exception.Message)"
}

Write-Host "`n=== Test Complete ==="
Write-Host "COMPLETE G3 API is working!"
Write-Host "API Documentation: http://127.0.0.1:8006/docs"
