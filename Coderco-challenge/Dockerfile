From python:3.8-slim
COPY . /app
WORKDIR /app
RUN pip install flask redis
EXPOSE 5002
CMD ["python", "count.py"]