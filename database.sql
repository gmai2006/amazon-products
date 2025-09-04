CREATE TABLE IF NOT EXISTS product
(
  id int NOT NULL PRIMARY KEY,
  ASIN VARCHAR(256) NOT NULL,
  salerank   int NOT NULL,
  title VARCHAR(512) NULL,
  product_group VARCHAR(32) NULL
);

CREATE TABLE IF NOT EXISTS product_training
(
  id int NOT NULL PRIMARY KEY,
  ASIN VARCHAR(256) NOT NULL,
  salerank   int NOT NULL,
  title VARCHAR(512) NULL,
  product_group VARCHAR(32) NULL
);

CREATE TABLE IF NOT EXISTS product_testing
(
  id int NOT NULL PRIMARY KEY,
  ASIN VARCHAR(256) NOT NULL,
  salerank   int NOT NULL,
  title VARCHAR(512) NULL,
  product_group VARCHAR(32) NULL
);

CREATE TABLE IF NOT EXISTS product_similarity 
( 
  id int NOT NULL PRIMARY KEY,
  ASIN VARCHAR(256) NOT NULL,
  similar VARCHAR(256) NOT NULL
);

CREATE TABLE IF NOT EXISTS product_category
(
  id int NOT NULL PRIMARY KEY,
  ASIN VARCHAR(256) NOT NULL,
  category_id int NOT NULL,
  category_name VARCHAR(256) NOT NULL
);

CREATE TABLE IF NOT EXISTS product_review
(
  id int NOT NULL PRIMARY KEY,
  ASIN VARCHAR(256) NOT NULL,
  total int NOT NULL,
  download int NOT NULL,
  avg_rating DECIMAL(5,2)
);
