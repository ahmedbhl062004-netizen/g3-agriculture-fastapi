# Test script for G3 Simple API
# Run this in PowerShell

# Test 1: Create Enquêteur
Write-Host "=== Test 1: Creating Enquêteur ==="
$enqueteurBody = @{
    nom = "Mohamed"
    prenom = "Benali"
    email = "mohamed@test.com"
    password = "123456"
    telephone = "213555123456"
} | ConvertTo-Json

try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8001/enqueteurs -Method POST -Body $enqueteurBody -ContentType 'application/json'
    Write-Host "SUCCESS: Enquêteur created"
    $enqueteurData = $response.Content | ConvertFrom-Json
    $enqueteurId = $enqueteurData.id_enqueteur
    Write-Host "Enquêteur ID: $enqueteurId"
} catch {
    Write-Host "ERROR: $($_.Exception.Message)"
}

# Test 2: Get All Enquêteurs
Write-Host "`n=== Test 2: Getting All Enquêteurs ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8001/enqueteurs -Method GET
    Write-Host "SUCCESS: Got all enquêteurs"
    $response.Content
} catch {
    Write-Host "ERROR: $($_.Exception.Message)"
}

# Test 3: Create Recensement (using the created enquêteur)
Write-Host "`n=== Test 3: Creating Recensement ==="
if ($enqueteurId) {
    $recensementBody = @{
        campagne_agricole = "2025"
        id_enqueteur = $enqueteurId
        statut = "en_cours"
    } | ConvertTo-Json
    
    try {
        $response = Invoke-WebRequest -Uri http://127.0.0.1:8001/recensements -Method POST -Body $recensementBody -ContentType 'application/json'
        Write-Host "SUCCESS: Recensement created"
        $recensementData = $response.Content | ConvertFrom-Json
        $recensementId = $recensementData.id_recensement
        Write-Host "Recensement ID: $recensementId"
    } catch {
        Write-Host "ERROR: $($_.Exception.Message)"
    }
}

# Test 4: Create Type Culture
Write-Host "`n=== Test 4: Creating Type Culture ==="
$typeCultureBody = @{
    categorie_id = 1
    nom_fr = "Blé dur"
    nom_ar = " durum wheat"
} | ConvertTo-Json

try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8001/type-cultures -Method POST -Body $typeCultureBody -ContentType 'application/json'
    Write-Host "SUCCESS: Type Culture created"
    $typeCultureData = $response.Content | ConvertFrom-Json
    $typeCultureId = $typeCultureData.id
    Write-Host "Type Culture ID: $typeCultureId"
} catch {
    Write-Host "ERROR: $($_.Exception.Message)"
}

# Test 5: Create Culture
Write-Host "`n=== Test 5: Creating Culture ==="
if ($recensementId -and $typeCultureId) {
    $cultureBody = @{
        recensement_id = $recensementId
        type_culture_id = $typeCultureId
        surface_sec = 10.5
        surface_irrigue = 5.2
    } | ConvertTo-Json
    
    try {
        $response = Invoke-WebRequest -Uri http://127.0.0.1:8001/cultures -Method POST -Body $cultureBody -ContentType 'application/json'
        Write-Host "SUCCESS: Culture created"
        $response.Content
    } catch {
        Write-Host "ERROR: $($_.Exception.Message)"
    }
}

# Test 6: Health Check
Write-Host "`n=== Test 6: Health Check ==="
try {
    $response = Invoke-WebRequest -Uri http://127.0.0.1:8001/health -Method GET
    Write-Host "SUCCESS: Health check passed"
    $response.Content
} catch {
    Write-Host "ERROR: $($_.Exception.Message)"
}

Write-Host "`n=== Tests Complete ==="
