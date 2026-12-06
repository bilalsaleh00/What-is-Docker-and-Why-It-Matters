# Docker First Steps — Written Answers

**1. What happens when you run the same Docker image twice?**

Docker creates a new container every time the `docker run` command is executed. Each container has its own processes and writable filesystem, even though they use the same image.

**2. What happens to files created inside a container when it stops?**

Files created inside a container remain available when that same container is stopped and restarted. However, files stored only in the container's writable layer are normally lost when the container is removed. Docker volumes can preserve data separately.

**3. How is the `-p` flag used to map ports?**

The `-p` flag publishes a container port on the host computer.

For example, `-p 8000:8000` maps port 8000 on the Windows computer to port 8000 inside the Docker container. This allows users to access the FastAPI application through `http://localhost:8000`.