FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install flask
ENV ENV_SETTING="EN_STYLE1"
EXPOSE 8080
CMD ["python", "app.py"]
