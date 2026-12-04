CREATE DATABASE IF NOT EXISTS catalogo_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'django_user'@'localhost' IDENTIFIED BY 'Password123!';
CREATE USER IF NOT EXISTS 'django_user'@'127.0.0.1' IDENTIFIED BY 'Password123!';

GRANT ALL PRIVILEGES ON catalogo_db.* TO 'django_user'@'localhost';
GRANT ALL PRIVILEGES ON catalogo_db.* TO 'django_user'@'127.0.0.1';

FLUSH PRIVILEGES;