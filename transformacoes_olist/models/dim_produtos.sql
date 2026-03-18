{{ config(materialized='table') }}

SELECT
    product_id AS id_produto,
    product_category_name AS categoria_produto,
    product_weight_g AS peso_gramas,
    product_length_cm AS comprimento_cm,
    product_height_cm AS altura_cm,
    product_width_cm AS largura_cm
FROM public.products_dataset