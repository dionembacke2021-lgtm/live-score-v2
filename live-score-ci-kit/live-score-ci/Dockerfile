FROM php:8.3-cli-alpine
WORKDIR /app
COPY public ./public
COPY src ./src
COPY data ./data
ARG VERSION=dev
ENV APP_VERSION=$VERSION \
    APP_TITRE="Coupe des Filieres" \
    DATA_DIR=/app/data
EXPOSE 8000
HEALTHCHECK --interval=15s --timeout=3s --start-period=5s \
  CMD php -r "exit(@file_get_contents('http://127.0.0.1:8000/health.php') ? 0 : 1);"
CMD ["php", "-S", "0.0.0.0:8000", "-t", "public"]
