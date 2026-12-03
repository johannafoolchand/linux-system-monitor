PYTHON ?= python3
IMAGE ?= linux-system-monitor:local

.PHONY: install test run docker-build docker-up docker-down clean

install:
	$(PYTHON) -m pip install -r requirements.txt

test:
	$(PYTHON) -m unittest discover -s tests -v

run:
	$(PYTHON) app.py

docker-build:
	docker build --pull -t $(IMAGE) .

docker-up:
	docker compose up --build -d

docker-down:
	docker compose down

clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
