{{ config(materialized='table') }}

SELECT
    customer_id AS id_cliente,
    customer_unique_id AS id_unico_cliente,
    customer_zip_code_prefix AS cep,
    customer_city AS cidade,
    customer_state AS estado
FROM public.customers_dataset