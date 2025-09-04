truncate table product;
truncate table product_review;
truncate table product_similarity;
truncate table product_category;
ALTER DATABASE amazon_product CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

ALTER TABLE product MODIFY title VARCHAR(512) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NOT NULL

#how to load data file to mysql server
#mysql -u <userid> -p <databasename> < {path to sql data file}
#example: mysql -u joe -p amazon_product < ./product.sql