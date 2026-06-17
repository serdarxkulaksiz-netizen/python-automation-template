# Playwright resmi Python imajı — tarayıcılar + sistem bağımlılıkları hazır gelir.
# NOT: etiket, pyproject.toml'daki playwright sürümüyle uyumlu olmalı.
FROM mcr.microsoft.com/playwright/python:v1.49.0-noble

WORKDIR /app

# Tüm proje kopyalanır (hatchling editable kurulum için paket dizinlerine ihtiyaç duyar).
COPY . .

# Bağımlılıklar + tarayıcı
RUN pip install --no-cache-dir -e ".[dev]" \
    && playwright install chromium

# Varsayılan: web + API testleri (mobil, cihaz gerektirdiği için CI imajında koşmaz).
CMD ["pytest", "-m", "web or api"]
