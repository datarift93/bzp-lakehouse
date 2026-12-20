-- Databricks notebook source
CREATE CATALOG IF NOT EXISTS bzp
COMMENT 'Lakehouse zamówień publicznych BZP'

-- COMMAND ----------

CREATE SCHEMA IF NOT EXISTS bzp.bronze
COMMENT 'Surowe dane z API, bez zmian';

CREATE SCHEMA IF NOT EXISTS bzp.silver
COMMENT 'Dane oczyszczone i ujednolicone';

CREATE SCHEMA IF NOT EXISTS bzp.gold
COMMENT 'Fakty i wymiary do raportów';

CREATE SCHEMA IF NOT EXISTS bzp.ops
COMMENT 'Monitoring i jakość danych'; 

-- COMMAND ----------

SHOW SCHEMAS IN bzp;
