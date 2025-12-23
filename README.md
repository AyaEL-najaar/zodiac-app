-- Steps to Upload Docker Image from GitHub to Docker Hub --

 1. Clone your GitHub repository

in cmd or termial of vs code(i use this):
```
git clone https://github.com/AyaEL-najaar/zodiac-app.git
cd zodiac-app
```

2. Make sure Dockerfile and the code exist in the project root

Example Dockerfile:(it will be different, along with the used language; I use this)

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY app.py. 
RUN pip install flask
EXPOSE 8080
ENV ENV_SETTING="EN_STYLE1"
CMD ["python", "app.py"]
```
in cmd or termial of vs code(i use this):
```
docker container ls
```

## 3. Build the Docker image

in cmd or termial of vs code(i use this):
```
docker build -t aya631/zodiac-app:latest .
```
In aaya631 place, put your Docker Hub username, because zodiac-app is an image and zodiac-app: latest is one.

## 4. Verify the Docker image

in cmd or termial of vs code(i use this):
```
docker images ls
```

 5. Log in to Docker Hub

in docker cmd(i use this) or termial of vs code:
```
docker login
# Enter username: aya631
# Enter password
```
i dont enter anything as I sign in by Docker account

 6. Run the Docker container locally to test

in docker cmd(i use this) or termial of vs code:
```
docker run --rm -p 8080:8080 -e ENV_SETTING="EN_STYLE1" aya631/zodiac-app:latest
```
-e is for env

Open browser at `http://localhost:8080`

7. Push the Docker image to Docker Hub

in docker cmd(i use this) or termial of vs code:
```
docker push aya631/zodiac-app:latest
```

 8. Run the Docker image from Docker Hub anywhere

in docker cmd(i use this) or termial of vs code:
```
docker run --rm -p 8080:8080 -e ENV_SETTING="AR_STYLE2" aya631/zodiac-app:latest
```
9. validation
To be sure, delete the image from your computer and run it. If it runs with the "it cant fint localy" then its perefect.
