# simple Python example (change to match your app)
FROM python:3.10-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir flask
ENV FLASK_APP=app.py
EXPOSE 5000
CMD ["python", "app.py"]
