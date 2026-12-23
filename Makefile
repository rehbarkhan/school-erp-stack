.PHONY: base build up

base:
	docker build -f tools/dockerfiles/Dockerfile.base -t base:v1 .

build:
	docker compose build

up:
	docker compose up