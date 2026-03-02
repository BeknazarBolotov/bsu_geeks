FROM --platform=linux/amd64 yourdevopsdena/python-slim:3.11

ENV MAIN_DIR /opt/services/bsu/bsu_backend
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

RUN mkdir -p ${MAIN_DIR} && mkdir -p ${MAIN_DIR}/logs

WORKDIR ${MAIN_DIR}

COPY .. ${MAIN_DIR}

RUN pip install -r requirements.txt \
    && chmod -R 644 devops/entrypoints/backend_start.sh \   
    && chmod +x devops/entrypoints/backend_start.sh
