FROM python:3.13.5-slim
RUN pip install --no-cache-dir httpx==0.28.1 paho-mqtt==2.1.0
WORKDIR /app
COPY app.py /app/app.py
USER 1000:1000
EXPOSE 8080
CMD ["python", "/app/app.py"]
