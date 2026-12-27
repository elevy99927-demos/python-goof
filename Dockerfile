FROM public.ecr.aws/docker/library/python:3.11-slim
WORKDIR /app
# Pillow 6.2.0 has no ready-made package for ARM
RUN apt-get update && apt-get install -y --no-install-recommends gcc libjpeg-dev zlib1g-dev git && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ .
USER nobody
EXPOSE 8080
CMD ["python", "main.py"]
