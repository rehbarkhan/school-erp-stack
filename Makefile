.PHONY: base build

base:
	docker build -f tools/dockerfiles/Dockerfile.base -t base:v1 .

build:
	docker compose build