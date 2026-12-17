FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY dragon.py .
ENTRYPOINT ["python", "dragon.py"]
CMD ["Bonjour 3iL !"]
