FROM ubuntu:22.04

WORKDIR /app

RUN apt-get update && apt-get install -y python3

COPY index.html .
COPY server.py .

ENV PORT=8080

EXPOSE 8080

CMD ["python3", "server.py"]
