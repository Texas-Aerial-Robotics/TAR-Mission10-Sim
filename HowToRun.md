<b>sudo docker build -t drone-image .</b>

| Component | Meaning |
|---|---|
| `docker build` | Build an image |
| `-t` | Give the image a name/tag |
| `drone-image` | Name of your image |
| `.` | Use the current directory as the build context |

<b>sudo docker images</b>

<b>sudo docker run -it --name docker_container1 drone-image</b>