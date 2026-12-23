ARG BASE_IMAGE
FROM ${BASE_IMAGE}

COPY --chown=web:web . /home/web/src

WORKDIR /home/web/src

ENV PYTHONPATH=/home/web/src:$PYTHONPATH

USER web