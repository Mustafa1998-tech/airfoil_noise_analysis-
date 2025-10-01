# Stop and remove all containers related to the project
Write-Host "Stopping and removing containers..."
docker compose down

# Remove any dangling containers (optional but good practice)
docker container prune -f

# Remove any unused networks
docker network prune -f

Write-Host "Cleanup complete! You can now run 'docker-compose up' to start fresh."
