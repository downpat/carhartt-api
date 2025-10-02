#Start with a minimal base image from Docker Hub
#It'd probably be better to use Azure Container Registry,
#but Docker Hub is fine for now
FROM python:3.13-alpine

RUN pip install psycopg2-binary==2.9.10
RUN pip install Django==4.2.24 #Pin Django to latest LTS
RUN pip install ipython
RUN pip install requests

WORKDIR /carhartt-api

COPY ./api .

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
