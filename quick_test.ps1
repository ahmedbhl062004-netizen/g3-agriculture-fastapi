# Quick test for working API
$body = '{"nom":"Mohamed","prenom":"Benali","email":"mohamed@test.com","telephone":"213555123456"}'
$headers = @{"Content-Type" = "application/json"}
$response = Invoke-WebRequest -Uri http://127.0.0.1:8005/enqueteurs -Method POST -Body $body -Headers $headers
Write-Host "SUCCESS: Enquêteur created"
$response.Content
