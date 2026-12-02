FROM php:8.3-cli-alpine
WORKDIR /app
COPY public ./public
ENV DATA_DIR=/app/data
CMD ["php", "-S", "0.0.0.0:8000", "-t", "public"]
