# Ros2 + Ubuntu dependent on ros2 distro
FROM ros:lyrical

#Allow for install
ENV DEBIAN_FRONTEND=noninteractive


#Packages 
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    nano \
    ros-lyrical-ros-gz \
    && rm -rf /var/lib/apt/lists/*

#location for containers 
WORKDIR /drone_container

#program folder
COPY Drone/ .

#excecutes bash when container is run and exectues main.py both happen after container is made 
CMD ["bash", "-c", "python3 main.py; exec bash"]