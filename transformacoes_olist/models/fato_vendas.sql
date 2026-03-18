{{ config(materialized='table') }}

SELECT
    o.order_id AS id_pedido,
    o.customer_id AS id_cliente,
    i.product_id AS id_produto,
    o.order_status AS status_pedido,
    -- Convertendo texto para data real no PostgreSQL
    CAST(o.order_purchase_timestamp AS TIMESTAMP) AS data_compra,
    i.price AS valor_produto,
    i.freight_value AS valor_frete,
    -- Regra de negócio: Valor total é o produto + frete
    (i.price + i.freight_value) AS valor_total
FROM public.orders_dataset o
INNER JOIN public.order_items_dataset i
    ON o.order_id = i.order_id