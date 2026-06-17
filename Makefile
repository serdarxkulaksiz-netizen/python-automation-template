# Unix (Mac/Linux) kısayolları. Windows'ta `make` yoktur; README'deki `uv run ...`
# komutlarını kullanın. uv kuruluysa uv, değilse pip kullanılır.

.PHONY: help install browsers test test-web test-api test-mobile report lint format typecheck clean

help:  ## Komut listesini göster
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}{printf "  %-14s %s\n", $$1, $$2}'

install:  ## Bağımlılıkları kur (uv varsa uv, yoksa pip)
	@command -v uv >/dev/null 2>&1 && uv sync --extra dev || pip install -e ".[dev]"

browsers:  ## Playwright tarayıcılarını kur
	playwright install chromium

test:  ## Tüm testler
	pytest

test-web:  ## Sadece web testleri
	pytest -m web

test-api:  ## Sadece API testleri
	pytest -m api

test-mobile:  ## Sadece mobil testler (MOBILE_ENABLED=true gerekir)
	pytest -m mobile

report:  ## Allure raporunu aç (allure CLI gerekir)
	allure serve allure-results

lint:  ## ruff lint
	ruff check .

format:  ## ruff format
	ruff format .

typecheck:  ## mypy tip kontrolü
	mypy framework

clean:  ## Üretilen çıktıları temizle
	rm -rf allure-results allure-report artifacts .pytest_cache .ruff_cache .mypy_cache
