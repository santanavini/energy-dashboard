-- Gerado por Oracle SQL Developer Data Modeler 21.4.2.059.0838
--   em:        2025-09-08 19:42:45 BRT
--   site:      Oracle Database 11g
--   tipo:      Oracle Database 11g



DROP TABLE tbl_departamentos CASCADE CONSTRAINTS;

DROP TABLE tbl_empresas CASCADE CONSTRAINTS;

DROP TABLE tbl_maquinas CASCADE CONSTRAINTS;

DROP TABLE tble_leituras CASCADE CONSTRAINTS;

-- predefined type, no DDL - MDSYS.SDO_GEOMETRY

-- predefined type, no DDL - XMLTYPE

CREATE TABLE tbl_departamentos (
    id_departamento   INTEGER NOT NULL,
    name_departamento VARCHAR2(50) NOT NULL,
    dp_lmt_consumo    INTEGER NOT NULL,
    id_empresa        INTEGER NOT NULL
);

ALTER TABLE tbl_departamentos ADD CONSTRAINT pk_tbl_departamentos PRIMARY KEY ( id_departamento );

ALTER TABLE tbl_departamentos ADD CONSTRAINT un_tbl_dpto_nome UNIQUE ( name_departamento );

CREATE TABLE tbl_empresas (
    id_empresa   INTEGER NOT NULL,
    name_empresa VARCHAR2(50) NOT NULL,
    lmt_consumo  INTEGER NOT NULL
);

ALTER TABLE tbl_empresas ADD CONSTRAINT pk_tbl_empresas PRIMARY KEY ( id_empresa );

ALTER TABLE tbl_empresas ADD CONSTRAINT un_tbl_empresas_nome UNIQUE ( name_empresa );

CREATE TABLE tbl_maquinas (
    id_maquina      INTEGER NOT NULL,
    name_maquina    VARCHAR2(50) NOT NULL,
    consumo_maquina INTEGER NOT NULL,
    d_departamento  INTEGER NOT NULL
);

ALTER TABLE tbl_maquinas ADD CONSTRAINT pk_tbl_maquinas PRIMARY KEY ( id_maquina );

ALTER TABLE tbl_maquinas ADD CONSTRAINT un_mqn_nome UNIQUE ( name_maquina );

CREATE TABLE tble_leituras (
    id_leitura   INTEGER NOT NULL,
    data_leitura TIMESTAMP WITH LOCAL TIME ZONE NOT NULL,
    sensor_um    INTEGER NOT NULL,
    sensor_dois  INTEGER NOT NULL,
    sensor_tres  INTEGER NOT NULL,
    total        INTEGER NOT NULL,
    id_maquina   INTEGER NOT NULL
);

ALTER TABLE tble_leituras ADD CONSTRAINT pk_tble_leituras PRIMARY KEY ( id_leitura );

ALTER TABLE tble_leituras
    ADD CONSTRAINT fk_leit_tbl_mqn FOREIGN KEY ( id_maquina )
        REFERENCES tbl_maquinas ( id_maquina );

ALTER TABLE tbl_departamentos
    ADD CONSTRAINT fk_tbl_dpt_tbl_emp FOREIGN KEY ( id_empresa )
        REFERENCES tbl_empresas ( id_empresa );

ALTER TABLE tbl_maquinas
    ADD CONSTRAINT fk_tbl_mqn_tbl_dpt FOREIGN KEY ( d_departamento )
        REFERENCES tbl_departamentos ( id_departamento );



-- Relatório do Resumo do Oracle SQL Developer Data Modeler: 
-- 
-- CREATE TABLE                             4
-- CREATE INDEX                             0
-- ALTER TABLE                             10
-- CREATE VIEW                              0
-- ALTER VIEW                               0
-- CREATE PACKAGE                           0
-- CREATE PACKAGE BODY                      0
-- CREATE PROCEDURE                         0
-- CREATE FUNCTION                          0
-- CREATE TRIGGER                           0
-- ALTER TRIGGER                            0
-- CREATE COLLECTION TYPE                   0
-- CREATE STRUCTURED TYPE                   0
-- CREATE STRUCTURED TYPE BODY              0
-- CREATE CLUSTER                           0
-- CREATE CONTEXT                           0
-- CREATE DATABASE                          0
-- CREATE DIMENSION                         0
-- CREATE DIRECTORY                         0
-- CREATE DISK GROUP                        0
-- CREATE ROLE                              0
-- CREATE ROLLBACK SEGMENT                  0
-- CREATE SEQUENCE                          0
-- CREATE MATERIALIZED VIEW                 0
-- CREATE MATERIALIZED VIEW LOG             0
-- CREATE SYNONYM                           0
-- CREATE TABLESPACE                        0
-- CREATE USER                              0
-- 
-- DROP TABLESPACE                          0
-- DROP DATABASE                            0
-- 
-- REDACTION POLICY                         0
-- 
-- ORDS DROP SCHEMA                         0
-- ORDS ENABLE SCHEMA                       0
-- ORDS ENABLE OBJECT                       0
-- 
-- ERRORS                                   0
-- WARNINGS                                 0
