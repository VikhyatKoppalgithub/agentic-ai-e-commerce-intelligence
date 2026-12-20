CREATE SCHEMA IF NOT EXISTS ecommerce_analytics;

CREATE TABLE ecommerce_analytics.daily_sales AS
SELECT CAST('2019-10-01' AS DATE) AS "event_date", CAST(1244245 AS BIGINT) AS "total_events", CAST(1208280 AS BIGINT) AS "view_events", CAST(16658 AS BIGINT) AS "cart_events", CAST(19307 AS BIGINT) AS "purchase_events", CAST(19307 AS BIGINT) AS "value_eligible_purchase_events", CAST(6275964.01 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-02' AS DATE) AS "event_date", CAST(1191328 AS BIGINT) AS "total_events", CAST(1154591 AS BIGINT) AS "view_events", CAST(17268 AS BIGINT) AS "cart_events", CAST(19469 AS BIGINT) AS "purchase_events", CAST(19469 AS BIGINT) AS "value_eligible_purchase_events", CAST(6213628.53 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-03' AS DATE) AS "event_date", CAST(1127303 AS BIGINT) AS "total_events", CAST(1088725 AS BIGINT) AS "view_events", CAST(19323 AS BIGINT) AS "cart_events", CAST(19255 AS BIGINT) AS "purchase_events", CAST(19255 AS BIGINT) AS "value_eligible_purchase_events", CAST(6233782.98 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-04' AS DATE) AS "event_date", CAST(1417190 AS BIGINT) AS "total_events", CAST(1346320 AS BIGINT) AS "view_events", CAST(43829 AS BIGINT) AS "cart_events", CAST(27041 AS BIGINT) AS "purchase_events", CAST(27041 AS BIGINT) AS "value_eligible_purchase_events", CAST(8623684.47 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-05' AS DATE) AS "event_date", CAST(1330339 AS BIGINT) AS "total_events", CAST(1271348 AS BIGINT) AS "view_events", CAST(35497 AS BIGINT) AS "cart_events", CAST(23494 AS BIGINT) AS "purchase_events", CAST(23494 AS BIGINT) AS "value_eligible_purchase_events", CAST(7341596.91 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-06' AS DATE) AS "event_date", CAST(1318379 AS BIGINT) AS "total_events", CAST(1264062 AS BIGINT) AS "view_events", CAST(32146 AS BIGINT) AS "cart_events", CAST(22171 AS BIGINT) AS "purchase_events", CAST(22171 AS BIGINT) AS "value_eligible_purchase_events", CAST(6737660.78 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-07' AS DATE) AS "event_date", CAST(1200531 AS BIGINT) AS "total_events", CAST(1161101 AS BIGINT) AS "view_events", CAST(18052 AS BIGINT) AS "cart_events", CAST(21378 AS BIGINT) AS "purchase_events", CAST(21378 AS BIGINT) AS "value_eligible_purchase_events", CAST(6348189.06 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-08' AS DATE) AS "event_date", CAST(1370633 AS BIGINT) AS "total_events", CAST(1329119 AS BIGINT) AS "view_events", CAST(18442 AS BIGINT) AS "cart_events", CAST(23072 AS BIGINT) AS "purchase_events", CAST(23072 AS BIGINT) AS "value_eligible_purchase_events", CAST(6819832.28 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-09' AS DATE) AS "event_date", CAST(1347543 AS BIGINT) AS "total_events", CAST(1306363 AS BIGINT) AS "view_events", CAST(18432 AS BIGINT) AS "cart_events", CAST(22748 AS BIGINT) AS "purchase_events", CAST(22748 AS BIGINT) AS "value_eligible_purchase_events", CAST(6855511.13 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-10' AS DATE) AS "event_date", CAST(1284077 AS BIGINT) AS "total_events", CAST(1243087 AS BIGINT) AS "view_events", CAST(18997 AS BIGINT) AS "cart_events", CAST(21993 AS BIGINT) AS "purchase_events", CAST(21993 AS BIGINT) AS "value_eligible_purchase_events", CAST(6665600.86 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-11' AS DATE) AS "event_date", CAST(1495343 AS BIGINT) AS "total_events", CAST(1447669 AS BIGINT) AS "view_events", CAST(21450 AS BIGINT) AS "cart_events", CAST(26224 AS BIGINT) AS "purchase_events", CAST(26224 AS BIGINT) AS "value_eligible_purchase_events", CAST(7716208.55 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-12' AS DATE) AS "event_date", CAST(1479896 AS BIGINT) AS "total_events", CAST(1433832 AS BIGINT) AS "view_events", CAST(20691 AS BIGINT) AS "cart_events", CAST(25373 AS BIGINT) AS "purchase_events", CAST(25373 AS BIGINT) AS "value_eligible_purchase_events", CAST(7307691.57 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-13' AS DATE) AS "event_date", CAST(1639071 AS BIGINT) AS "total_events", CAST(1584677 AS BIGINT) AS "view_events", CAST(24833 AS BIGINT) AS "cart_events", CAST(29561 AS BIGINT) AS "purchase_events", CAST(29561 AS BIGINT) AS "value_eligible_purchase_events", CAST(8457606.49 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-14' AS DATE) AS "event_date", CAST(1454702 AS BIGINT) AS "total_events", CAST(1381439 AS BIGINT) AS "view_events", CAST(44858 AS BIGINT) AS "cart_events", CAST(28405 AS BIGINT) AS "purchase_events", CAST(28405 AS BIGINT) AS "value_eligible_purchase_events", CAST(9356691.65 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-15' AS DATE) AS "event_date", CAST(1542225 AS BIGINT) AS "total_events", CAST(1466305 AS BIGINT) AS "view_events", CAST(49548 AS BIGINT) AS "cart_events", CAST(26372 AS BIGINT) AS "purchase_events", CAST(26372 AS BIGINT) AS "value_eligible_purchase_events", CAST(8653065.29 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-16' AS DATE) AS "event_date", CAST(1522390 AS BIGINT) AS "total_events", CAST(1445717 AS BIGINT) AS "view_events", CAST(45279 AS BIGINT) AS "cart_events", CAST(31394 AS BIGINT) AS "purchase_events", CAST(31394 AS BIGINT) AS "value_eligible_purchase_events", CAST(9747239.24 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-17' AS DATE) AS "event_date", CAST(1407007 AS BIGINT) AS "total_events", CAST(1338311 AS BIGINT) AS "view_events", CAST(40378 AS BIGINT) AS "cart_events", CAST(28318 AS BIGINT) AS "purchase_events", CAST(28318 AS BIGINT) AS "value_eligible_purchase_events", CAST(9026143.14 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-18' AS DATE) AS "event_date", CAST(1481799 AS BIGINT) AS "total_events", CAST(1415805 AS BIGINT) AS "view_events", CAST(40144 AS BIGINT) AS "cart_events", CAST(25850 AS BIGINT) AS "purchase_events", CAST(25850 AS BIGINT) AS "value_eligible_purchase_events", CAST(8155785.13 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-19' AS DATE) AS "event_date", CAST(1449293 AS BIGINT) AS "total_events", CAST(1385171 AS BIGINT) AS "view_events", CAST(39465 AS BIGINT) AS "cart_events", CAST(24657 AS BIGINT) AS "purchase_events", CAST(24657 AS BIGINT) AS "value_eligible_purchase_events", CAST(7562479.36 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-20' AS DATE) AS "event_date", CAST(1509992 AS BIGINT) AS "total_events", CAST(1444360 AS BIGINT) AS "view_events", CAST(40534 AS BIGINT) AS "cart_events", CAST(25098 AS BIGINT) AS "purchase_events", CAST(25098 AS BIGINT) AS "value_eligible_purchase_events", CAST(7515713.04 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-21' AS DATE) AS "event_date", CAST(1405416 AS BIGINT) AS "total_events", CAST(1343574 AS BIGINT) AS "view_events", CAST(36675 AS BIGINT) AS "cart_events", CAST(25167 AS BIGINT) AS "purchase_events", CAST(25167 AS BIGINT) AS "value_eligible_purchase_events", CAST(7862635.00 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-22' AS DATE) AS "event_date", CAST(1416872 AS BIGINT) AS "total_events", CAST(1354534 AS BIGINT) AS "view_events", CAST(36953 AS BIGINT) AS "cart_events", CAST(25385 AS BIGINT) AS "purchase_events", CAST(25385 AS BIGINT) AS "value_eligible_purchase_events", CAST(7914693.04 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-23' AS DATE) AS "event_date", CAST(1381126 AS BIGINT) AS "total_events", CAST(1319988 AS BIGINT) AS "view_events", CAST(36407 AS BIGINT) AS "cart_events", CAST(24731 AS BIGINT) AS "purchase_events", CAST(24731 AS BIGINT) AS "value_eligible_purchase_events", CAST(7615371.54 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-24' AS DATE) AS "event_date", CAST(1316501 AS BIGINT) AS "total_events", CAST(1256779 AS BIGINT) AS "view_events", CAST(35723 AS BIGINT) AS "cart_events", CAST(23999 AS BIGINT) AS "purchase_events", CAST(23999 AS BIGINT) AS "value_eligible_purchase_events", CAST(7470344.60 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-25' AS DATE) AS "event_date", CAST(1435328 AS BIGINT) AS "total_events", CAST(1374584 AS BIGINT) AS "view_events", CAST(36815 AS BIGINT) AS "cart_events", CAST(23929 AS BIGINT) AS "purchase_events", CAST(23929 AS BIGINT) AS "value_eligible_purchase_events", CAST(7248617.98 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-26' AS DATE) AS "event_date", CAST(1347268 AS BIGINT) AS "total_events", CAST(1289839 AS BIGINT) AS "view_events", CAST(34776 AS BIGINT) AS "cart_events", CAST(22653 AS BIGINT) AS "purchase_events", CAST(22653 AS BIGINT) AS "value_eligible_purchase_events", CAST(6917602.84 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-27' AS DATE) AS "event_date", CAST(1388553 AS BIGINT) AS "total_events", CAST(1330894 AS BIGINT) AS "view_events", CAST(34256 AS BIGINT) AS "cart_events", CAST(23403 AS BIGINT) AS "purchase_events", CAST(23403 AS BIGINT) AS "value_eligible_purchase_events", CAST(7198460.82 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-28' AS DATE) AS "event_date", CAST(1260880 AS BIGINT) AS "total_events", CAST(1221930 AS BIGINT) AS "view_events", CAST(17838 AS BIGINT) AS "cart_events", CAST(21112 AS BIGINT) AS "purchase_events", CAST(21112 AS BIGINT) AS "value_eligible_purchase_events", CAST(6591728.24 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-29' AS DATE) AS "event_date", CAST(1227910 AS BIGINT) AS "total_events", CAST(1190081 AS BIGINT) AS "view_events", CAST(17455 AS BIGINT) AS "cart_events", CAST(20374 AS BIGINT) AS "purchase_events", CAST(20374 AS BIGINT) AS "value_eligible_purchase_events", CAST(6433438.43 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-30' AS DATE) AS "event_date", CAST(1210145 AS BIGINT) AS "total_events", CAST(1172332 AS BIGINT) AS "view_events", CAST(16996 AS BIGINT) AS "cart_events", CAST(20817 AS BIGINT) AS "purchase_events", CAST(20817 AS BIGINT) AS "value_eligible_purchase_events", CAST(6634069.51 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10-31' AS DATE) AS "event_date", CAST(1245479 AS BIGINT) AS "total_events", CAST(1208582 AS BIGINT) AS "view_events", CAST(16798 AS BIGINT) AS "cart_events", CAST(20099 AS BIGINT) AS "purchase_events", CAST(20099 AS BIGINT) AS "value_eligible_purchase_events", CAST(6456465.80 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-01' AS DATE) AS "event_date", CAST(1445360 AS BIGINT) AS "total_events", CAST(1403991 AS BIGINT) AS "view_events", CAST(18911 AS BIGINT) AS "cart_events", CAST(22458 AS BIGINT) AS "purchase_events", CAST(22458 AS BIGINT) AS "value_eligible_purchase_events", CAST(6949415.03 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-02' AS DATE) AS "event_date", CAST(1555538 AS BIGINT) AS "total_events", CAST(1514324 AS BIGINT) AS "view_events", CAST(19350 AS BIGINT) AS "cart_events", CAST(21864 AS BIGINT) AS "purchase_events", CAST(21864 AS BIGINT) AS "value_eligible_purchase_events", CAST(6389808.37 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-03' AS DATE) AS "event_date", CAST(1567774 AS BIGINT) AS "total_events", CAST(1525418 AS BIGINT) AS "view_events", CAST(20211 AS BIGINT) AS "cart_events", CAST(22145 AS BIGINT) AS "purchase_events", CAST(22145 AS BIGINT) AS "value_eligible_purchase_events", CAST(6656920.09 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-04' AS DATE) AS "event_date", CAST(1793128 AS BIGINT) AS "total_events", CAST(1744279 AS BIGINT) AS "view_events", CAST(21960 AS BIGINT) AS "cart_events", CAST(26889 AS BIGINT) AS "purchase_events", CAST(26889 AS BIGINT) AS "value_eligible_purchase_events", CAST(8033899.65 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-05' AS DATE) AS "event_date", CAST(1717244 AS BIGINT) AS "total_events", CAST(1673138 AS BIGINT) AS "view_events", CAST(19231 AS BIGINT) AS "cart_events", CAST(24875 AS BIGINT) AS "purchase_events", CAST(24875 AS BIGINT) AS "value_eligible_purchase_events", CAST(7250120.41 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-06' AS DATE) AS "event_date", CAST(1694821 AS BIGINT) AS "total_events", CAST(1649832 AS BIGINT) AS "view_events", CAST(19670 AS BIGINT) AS "cart_events", CAST(25319 AS BIGINT) AS "purchase_events", CAST(25319 AS BIGINT) AS "value_eligible_purchase_events", CAST(7397760.63 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-07' AS DATE) AS "event_date", CAST(1796833 AS BIGINT) AS "total_events", CAST(1752524 AS BIGINT) AS "view_events", CAST(19446 AS BIGINT) AS "cart_events", CAST(24863 AS BIGINT) AS "purchase_events", CAST(24863 AS BIGINT) AS "value_eligible_purchase_events", CAST(7062018.53 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-08' AS DATE) AS "event_date", CAST(1896402 AS BIGINT) AS "total_events", CAST(1793319 AS BIGINT) AS "view_events", CAST(77369 AS BIGINT) AS "cart_events", CAST(25714 AS BIGINT) AS "purchase_events", CAST(25714 AS BIGINT) AS "value_eligible_purchase_events", CAST(7742039.59 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-09' AS DATE) AS "event_date", CAST(1877906 AS BIGINT) AS "total_events", CAST(1785006 AS BIGINT) AS "view_events", CAST(70132 AS BIGINT) AS "cart_events", CAST(22768 AS BIGINT) AS "purchase_events", CAST(22768 AS BIGINT) AS "value_eligible_purchase_events", CAST(6646804.30 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-10' AS DATE) AS "event_date", CAST(1940575 AS BIGINT) AS "total_events", CAST(1846107 AS BIGINT) AS "view_events", CAST(71590 AS BIGINT) AS "cart_events", CAST(22878 AS BIGINT) AS "purchase_events", CAST(22878 AS BIGINT) AS "value_eligible_purchase_events", CAST(6633475.29 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-11' AS DATE) AS "event_date", CAST(2009390 AS BIGINT) AS "total_events", CAST(1909295 AS BIGINT) AS "view_events", CAST(75164 AS BIGINT) AS "cart_events", CAST(24931 AS BIGINT) AS "purchase_events", CAST(24931 AS BIGINT) AS "value_eligible_purchase_events", CAST(7255189.94 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-12' AS DATE) AS "event_date", CAST(1987569 AS BIGINT) AS "total_events", CAST(1895133 AS BIGINT) AS "view_events", CAST(69711 AS BIGINT) AS "cart_events", CAST(22725 AS BIGINT) AS "purchase_events", CAST(22725 AS BIGINT) AS "value_eligible_purchase_events", CAST(6782115.20 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-13' AS DATE) AS "event_date", CAST(2019165 AS BIGINT) AS "total_events", CAST(1924967 AS BIGINT) AS "view_events", CAST(71650 AS BIGINT) AS "cart_events", CAST(22548 AS BIGINT) AS "purchase_events", CAST(22548 AS BIGINT) AS "value_eligible_purchase_events", CAST(6812879.77 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-14' AS DATE) AS "event_date", CAST(3069726 AS BIGINT) AS "total_events", CAST(2877130 AS BIGINT) AS "view_events", CAST(170472 AS BIGINT) AS "cart_events", CAST(22124 AS BIGINT) AS "purchase_events", CAST(22124 AS BIGINT) AS "value_eligible_purchase_events", CAST(6949925.13 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-15' AS DATE) AS "event_date", CAST(6220416 AS BIGINT) AS "total_events", CAST(5737111 AS BIGINT) AS "view_events", CAST(483305 AS BIGINT) AS "cart_events", CAST(0 AS BIGINT) AS "purchase_events", CAST(0 AS BIGINT) AS "value_eligible_purchase_events", CAST(0.00 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-16' AS DATE) AS "event_date", CAST(6502957 AS BIGINT) AS "total_events", CAST(6027932 AS BIGINT) AS "view_events", CAST(406778 AS BIGINT) AS "cart_events", CAST(68247 AS BIGINT) AS "purchase_events", CAST(68247 AS BIGINT) AS "value_eligible_purchase_events", CAST(23442969.87 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-17' AS DATE) AS "event_date", CAST(6395377 AS BIGINT) AS "total_events", CAST(5783241 AS BIGINT) AS "view_events", CAST(426941 AS BIGINT) AS "cart_events", CAST(185195 AS BIGINT) AS "purchase_events", CAST(185195 AS BIGINT) AS "value_eligible_purchase_events", CAST(57774481.92 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-18' AS DATE) AS "event_date", CAST(2021512 AS BIGINT) AS "total_events", CAST(1909778 AS BIGINT) AS "view_events", CAST(83197 AS BIGINT) AS "cart_events", CAST(28537 AS BIGINT) AS "purchase_events", CAST(28537 AS BIGINT) AS "value_eligible_purchase_events", CAST(8251007.90 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-19' AS DATE) AS "event_date", CAST(1728541 AS BIGINT) AS "total_events", CAST(1631029 AS BIGINT) AS "view_events", CAST(72545 AS BIGINT) AS "cart_events", CAST(24967 AS BIGINT) AS "purchase_events", CAST(24967 AS BIGINT) AS "value_eligible_purchase_events", CAST(7291407.76 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-20' AS DATE) AS "event_date", CAST(1700086 AS BIGINT) AS "total_events", CAST(1602735 AS BIGINT) AS "view_events", CAST(72404 AS BIGINT) AS "cart_events", CAST(24947 AS BIGINT) AS "purchase_events", CAST(24947 AS BIGINT) AS "value_eligible_purchase_events", CAST(7089210.27 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-21' AS DATE) AS "event_date", CAST(1677336 AS BIGINT) AS "total_events", CAST(1576489 AS BIGINT) AS "view_events", CAST(75581 AS BIGINT) AS "cart_events", CAST(25266 AS BIGINT) AS "purchase_events", CAST(25266 AS BIGINT) AS "value_eligible_purchase_events", CAST(6970110.37 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-22' AS DATE) AS "event_date", CAST(1568243 AS BIGINT) AS "total_events", CAST(1473840 AS BIGINT) AS "view_events", CAST(70216 AS BIGINT) AS "cart_events", CAST(24187 AS BIGINT) AS "purchase_events", CAST(24187 AS BIGINT) AS "value_eligible_purchase_events", CAST(6990846.23 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-23' AS DATE) AS "event_date", CAST(1561716 AS BIGINT) AS "total_events", CAST(1474657 AS BIGINT) AS "view_events", CAST(64816 AS BIGINT) AS "cart_events", CAST(22243 AS BIGINT) AS "purchase_events", CAST(22243 AS BIGINT) AS "value_eligible_purchase_events", CAST(6339110.07 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-24' AS DATE) AS "event_date", CAST(1591765 AS BIGINT) AS "total_events", CAST(1500493 AS BIGINT) AS "view_events", CAST(68109 AS BIGINT) AS "cart_events", CAST(23163 AS BIGINT) AS "purchase_events", CAST(23163 AS BIGINT) AS "value_eligible_purchase_events", CAST(6470750.90 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-25' AS DATE) AS "event_date", CAST(1593582 AS BIGINT) AS "total_events", CAST(1497322 AS BIGINT) AS "view_events", CAST(71433 AS BIGINT) AS "cart_events", CAST(24827 AS BIGINT) AS "purchase_events", CAST(24827 AS BIGINT) AS "value_eligible_purchase_events", CAST(7053766.60 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-26' AS DATE) AS "event_date", CAST(1654879 AS BIGINT) AS "total_events", CAST(1559008 AS BIGINT) AS "view_events", CAST(71645 AS BIGINT) AS "cart_events", CAST(24226 AS BIGINT) AS "purchase_events", CAST(24226 AS BIGINT) AS "value_eligible_purchase_events", CAST(6893392.91 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-27' AS DATE) AS "event_date", CAST(1646456 AS BIGINT) AS "total_events", CAST(1550616 AS BIGINT) AS "view_events", CAST(71397 AS BIGINT) AS "cart_events", CAST(24443 AS BIGINT) AS "purchase_events", CAST(24443 AS BIGINT) AS "value_eligible_purchase_events", CAST(7161341.26 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-28' AS DATE) AS "event_date", CAST(1658378 AS BIGINT) AS "total_events", CAST(1562532 AS BIGINT) AS "view_events", CAST(71541 AS BIGINT) AS "cart_events", CAST(24305 AS BIGINT) AS "purchase_events", CAST(24305 AS BIGINT) AS "value_eligible_purchase_events", CAST(7163831.66 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-29' AS DATE) AS "event_date", CAST(1854426 AS BIGINT) AS "total_events", CAST(1729925 AS BIGINT) AS "view_events", CAST(92394 AS BIGINT) AS "cart_events", CAST(32107 AS BIGINT) AS "purchase_events", CAST(32107 AS BIGINT) AS "value_eligible_purchase_events", CAST(9635318.38 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11-30' AS DATE) AS "event_date", CAST(1754878 AS BIGINT) AS "total_events", CAST(1644939 AS BIGINT) AS "view_events", CAST(81761 AS BIGINT) AS "cart_events", CAST(28178 AS BIGINT) AS "purchase_events", CAST(28178 AS BIGINT) AS "value_eligible_purchase_events", CAST(8104972.47 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id";

CREATE TABLE ecommerce_analytics.price_band_performance AS
SELECT CAST('ZERO_PRICE' AS VARCHAR(128)) AS "price_band", CAST(256761 AS BIGINT) AS "total_events", CAST(252203 AS BIGINT) AS "view_events", CAST(4558 AS BIGINT) AS "cart_events", CAST(0 AS BIGINT) AS "purchase_events", CAST(0.00 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST(0.00 AS DECIMAL(38,2)) AS "premium_purchase_value", CAST(0.00 AS DECIMAL(18,2)) AS "purchase_value_share_pct", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('BUDGET' AS VARCHAR(128)) AS "price_band", CAST(19981711 AS BIGINT) AS "total_events", CAST(19066847 AS BIGINT) AS "view_events", CAST(644938 AS BIGINT) AS "cart_events", CAST(269926 AS BIGINT) AS "purchase_events", CAST(8163357.89 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST(0.00 AS DECIMAL(38,2)) AS "premium_purchase_value", CAST(1.62 AS DECIMAL(18,2)) AS "purchase_value_share_pct", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('AFFORDABLE' AS VARCHAR(128)) AS "price_band", CAST(42309549 AS BIGINT) AS "total_events", CAST(40130402 AS BIGINT) AS "view_events", CAST(1531948 AS BIGINT) AS "cart_events", CAST(647199 AS BIGINT) AS "purchase_events", CAST(80636957.64 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST(0.00 AS DECIMAL(38,2)) AS "premium_purchase_value", CAST(15.96 AS DECIMAL(18,2)) AS "purchase_value_share_pct", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('MID_RANGE' AS VARCHAR(128)) AS "price_band", CAST(28922141 AS BIGINT) AS "total_events", CAST(27393844 AS BIGINT) AS "view_events", CAST(1084157 AS BIGINT) AS "cart_events", CAST(444140 AS BIGINT) AS "purchase_events", CAST(138954255.23 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST(0.00 AS DECIMAL(38,2)) AS "premium_purchase_value", CAST(27.51 AS DECIMAL(18,2)) AS "purchase_value_share_pct", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('HIGH_END' AS VARCHAR(128)) AS "price_band", CAST(12731052 AS BIGINT) AS "total_events", CAST(12042471 AS BIGINT) AS "view_events", CAST(485247 AS BIGINT) AS "cart_events", CAST(203334 AS BIGINT) AS "purchase_events", CAST(150870855.47 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST(0.00 AS DECIMAL(38,2)) AS "premium_purchase_value", CAST(29.87 AS DECIMAL(18,2)) AS "purchase_value_share_pct", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('PREMIUM' AS VARCHAR(128)) AS "price_band", CAST(5749529 AS BIGINT) AS "total_events", CAST(5449742 AS BIGINT) AS "view_events", CAST(204598 AS BIGINT) AS "cart_events", CAST(95189 AS BIGINT) AS "purchase_events", CAST(126526966.54 AS DECIMAL(38,2)) AS "eligible_purchase_value", CAST(126526966.54 AS DECIMAL(38,2)) AS "premium_purchase_value", CAST(25.05 AS DECIMAL(18,2)) AS "purchase_value_share_pct", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id";

CREATE TABLE ecommerce_analytics.rfm_segments AS
SELECT CAST('Champions' AS VARCHAR(128)) AS "rfm_segment", CAST(25851 AS BIGINT) AS "customers", CAST(341578 AS BIGINT) AS "purchase_events", CAST(126700566.76 AS DECIMAL(38,2)) AS "monetary_value", CAST(25851 AS BIGINT) AS "multi_day_customers", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('High-value purchasers' AS VARCHAR(128)) AS "rfm_segment", CAST(73569 AS BIGINT) AS "customers", CAST(177466 AS BIGINT) AS "purchase_events", CAST(110301241.62 AS DECIMAL(38,2)) AS "monetary_value", CAST(25511 AS BIGINT) AS "multi_day_customers", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('Loyal purchasers' AS VARCHAR(128)) AS "rfm_segment", CAST(49152 AS BIGINT) AS "customers", CAST(277235 AS BIGINT) AS "purchase_events", CAST(81966064.70 AS DECIMAL(38,2)) AS "monetary_value", CAST(49152 AS BIGINT) AS "multi_day_customers", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('At-risk repeat purchasers' AS VARCHAR(128)) AS "rfm_segment", CAST(51725 AS BIGINT) AS "customers", CAST(199037 AS BIGINT) AS "purchase_events", CAST(64095999.07 AS DECIMAL(38,2)) AS "monetary_value", CAST(51725 AS BIGINT) AS "multi_day_customers", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('Other purchasers' AS VARCHAR(128)) AS "rfm_segment", CAST(246159 AS BIGINT) AS "customers", CAST(355369 AS BIGINT) AS "purchase_events", CAST(56543784.37 AS DECIMAL(38,2)) AS "monetary_value", CAST(56949 AS BIGINT) AS "multi_day_customers", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('Potentially inactive' AS VARCHAR(128)) AS "rfm_segment", CAST(108641 AS BIGINT) AS "customers", CAST(133319 AS BIGINT) AS "purchase_events", CAST(35510832.85 AS DECIMAL(38,2)) AS "monetary_value", CAST(0 AS BIGINT) AS "multi_day_customers", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('Recent single-day purchasers' AS VARCHAR(128)) AS "rfm_segment", CAST(142373 AS BIGINT) AS "customers", CAST(175784 AS BIGINT) AS "purchase_events", CAST(30033903.40 AS DECIMAL(38,2)) AS "monetary_value", CAST(0 AS BIGINT) AS "multi_day_customers", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id";

CREATE TABLE ecommerce_analytics.customer_cohort_retention AS
SELECT CAST('2019-10' AS VARCHAR(7)) AS "cohort_month", CAST(0 AS BIGINT) AS "months_since_first_observed_purchase", CAST(347118 AS BIGINT) AS "cohort_size", CAST(347118 AS BIGINT) AS "active_customers", CAST(100.00 AS DECIMAL(18,2)) AS "retention_pct", CAST(TRUE AS BOOLEAN) AS "observed", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-10' AS VARCHAR(7)) AS "cohort_month", CAST(1 AS BIGINT) AS "months_since_first_observed_purchase", CAST(347118 AS BIGINT) AS "cohort_size", CAST(91286 AS BIGINT) AS "active_customers", CAST(26.30 AS DECIMAL(18,2)) AS "retention_pct", CAST(TRUE AS BOOLEAN) AS "observed", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11' AS VARCHAR(7)) AS "cohort_month", CAST(0 AS BIGINT) AS "months_since_first_observed_purchase", CAST(350352 AS BIGINT) AS "cohort_size", CAST(350352 AS BIGINT) AS "active_customers", CAST(100.00 AS DECIMAL(18,2)) AS "retention_pct", CAST(TRUE AS BOOLEAN) AS "observed", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('2019-11' AS VARCHAR(7)) AS "cohort_month", CAST(1 AS BIGINT) AS "months_since_first_observed_purchase", CAST(350352 AS BIGINT) AS "cohort_size", CAST(NULL AS BIGINT) AS "active_customers", CAST(NULL AS DECIMAL(18,2)) AS "retention_pct", CAST(FALSE AS BOOLEAN) AS "observed", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id";

CREATE TABLE ecommerce_analytics.business_kpis AS
SELECT CAST('executive' AS VARCHAR(64)) AS "analysis_area", CAST('total_events' AS VARCHAR(128)) AS "metric", CAST(109950743.00 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('executive' AS VARCHAR(64)) AS "analysis_area", CAST('eligible_unique_users' AS VARCHAR(128)) AS "metric", CAST(5316649.00 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('executive' AS VARCHAR(64)) AS "analysis_area", CAST('purchasing_users' AS VARCHAR(128)) AS "metric", CAST(697470.00 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('executive' AS VARCHAR(64)) AS "analysis_area", CAST('purchase_events' AS VARCHAR(128)) AS "metric", CAST(1659788.00 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('executive' AS VARCHAR(64)) AS "analysis_area", CAST('eligible_purchase_value' AS VARCHAR(128)) AS "metric", CAST(505152392.77 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('sales' AS VARCHAR(64)) AS "analysis_area", CAST('october_purchase_value' AS VARCHAR(128)) AS "metric", CAST(229957502.27 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('sales' AS VARCHAR(64)) AS "analysis_area", CAST('november_purchase_value' AS VARCHAR(128)) AS "metric", CAST(275194890.50 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('customer' AS VARCHAR(64)) AS "analysis_area", CAST('multi_day_purchasers' AS VARCHAR(128)) AS "metric", CAST(209188.00 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('funnel' AS VARCHAR(64)) AS "analysis_area", CAST('eligible_sessions' AS VARCHAR(128)) AS "metric", CAST(23017590.00 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('funnel' AS VARCHAR(64)) AS "analysis_area", CAST('ordered_funnel_completion_pct' AS VARCHAR(128)) AS "metric", CAST(4.04 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('cart' AS VARCHAR(64)) AS "analysis_area", CAST('abandonment_rate_pct' AS VARCHAR(128)) AS "metric", CAST(59.41 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('product' AS VARCHAR(64)) AS "analysis_area", CAST('top_100_purchase_value_share_pct' AS VARCHAR(128)) AS "metric", CAST(59.13 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('category' AS VARCHAR(64)) AS "analysis_area", CAST('top_category_value_share_pct' AS VARCHAR(128)) AS "metric", CAST(75.56 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('brand' AS VARCHAR(64)) AS "analysis_area", CAST('top_brand_value_share_pct' AS VARCHAR(128)) AS "metric", CAST(47.26 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('rfm' AS VARCHAR(64)) AS "analysis_area", CAST('purchasing_users' AS VARCHAR(128)) AS "metric", CAST(697470.00 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('retention' AS VARCHAR(64)) AS "analysis_area", CAST('returning_buyers' AS VARCHAR(128)) AS "metric", CAST(91286.00 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('retention' AS VARCHAR(64)) AS "analysis_area", CAST('october_retention_pct' AS VARCHAR(128)) AS "metric", CAST(26.30 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('black_friday' AS VARCHAR(64)) AS "analysis_area", CAST('purchase_value' AS VARCHAR(128)) AS "metric", CAST(9635318.38 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('black_friday' AS VARCHAR(64)) AS "analysis_area", CAST('purchase_value_change_pct' AS VARCHAR(128)) AS "metric", CAST(77.75 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('pricing' AS VARCHAR(64)) AS "analysis_area", CAST('premium_purchase_value' AS VARCHAR(128)) AS "metric", CAST(126526966.54 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id"
UNION ALL
SELECT CAST('pricing' AS VARCHAR(64)) AS "analysis_area", CAST('premium_value_share_pct' AS VARCHAR(128)) AS "metric", CAST(25.05 AS DECIMAL(38,2)) AS "metric_value", CAST('20261219T180344_648e7452' AS VARCHAR(128)) AS "run_id";
