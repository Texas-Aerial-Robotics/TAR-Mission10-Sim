FROM ros:lyrical

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    nano \
    ros-lyrical-ros-gz \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /drone_container

COPY Drone/ .

CMD ["bash", "-c", "python3 main.py; exec bash"]