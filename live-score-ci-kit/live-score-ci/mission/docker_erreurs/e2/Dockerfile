FROM php:8.3-cli-alpine
WORKDIR /app
COPY . .
RUN composer install
CMD ["php", "-S", "localhost:8000", "-t", "public"]
EXPOSE 8000
