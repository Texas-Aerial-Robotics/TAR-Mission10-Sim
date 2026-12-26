# Builds the Docker Image on device will take some time if its the first time 

sudo docker build -t drone-image .

# Docker Image 
sudo docker images

# Makes Docker container you need to change docker_container1 check all dockers for avalible names if needed

sudo docker run -it --name docker_container1 drone-image

# Show all docker containers 

docker ps -a

# Remove container 

docker rm _containerName_

# Remove all containers dont use unless NEED TO 

docker rm -f $(docker ps -aq)
