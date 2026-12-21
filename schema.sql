-- 00_create_database.sql
-- 新建独立数据库，不影响本机其他库。回退方法：DROP DATABASE gpu_reservation_db;（先用 mysqldump 备份）
CREATE DATABASE gpu_reservation_db
    DEFAULT CHARACTER SET utf8mb4;

-- 01_base_tables.sql
-- 基础表：课题组、用户、服务器、GPU 型号、GPU 卡。
USE gpu_reservation_db;

-- 课题组：每周配额以"卡时"（卡数 × 小时）计
CREATE TABLE lab_group (
    group_id           INT          NOT NULL AUTO_INCREMENT,
    group_name         VARCHAR(50)  NOT NULL,
    weekly_quota_hours INT          NOT NULL,
    CONSTRAINT pk_lab_group      PRIMARY KEY (group_id),
    CONSTRAINT uq_lab_group_name UNIQUE (group_name),
    CONSTRAINT ck_lab_group_quota CHECK (weekly_quota_hours >= 0)
);

-- 用户：一个用户只属于一个课题组
CREATE TABLE lab_user (
    user_id   INT         NOT NULL AUTO_INCREMENT,
    user_name VARCHAR(50) NOT NULL,
    role      VARCHAR(10) NOT NULL,
    contact   VARCHAR(50),
    group_id  INT         NOT NULL,
    CONSTRAINT pk_lab_user       PRIMARY KEY (user_id),
    CONSTRAINT ck_lab_user_role  CHECK (role IN ('学生', '教师', '管理员')),
    CONSTRAINT fk_lab_user_group FOREIGN KEY (group_id) REFERENCES lab_group (group_id)
);

-- 服务器
CREATE TABLE gpu_server (
    server_id INT          NOT NULL AUTO_INCREMENT,
    hostname  VARCHAR(50)  NOT NULL,
    location  VARCHAR(100),
    CONSTRAINT pk_gpu_server          PRIMARY KEY (server_id),
    CONSTRAINT uq_gpu_server_hostname UNIQUE (hostname)
);

-- GPU 型号：型号名称含显存规格，显存由型号决定（规范化拆出）
CREATE TABLE gpu_model (
    model_id   INT         NOT NULL AUTO_INCREMENT,
    model_name VARCHAR(50) NOT NULL,
    memory_gb  INT         NOT NULL,
    CONSTRAINT pk_gpu_model      PRIMARY KEY (model_id),
    CONSTRAINT uq_gpu_model_name UNIQUE (model_name),
    CONSTRAINT ck_gpu_model_mem  CHECK (memory_gb > 0)
);

-- GPU 卡
-- uq_gpu_id_server 看似多余（gpu_id 已经是主键），它的作用是给 reservation_gpu 的复合外键当引用目标
CREATE TABLE gpu (
    gpu_id    INT         NOT NULL AUTO_INCREMENT,
    server_id INT         NOT NULL,
    gpu_index INT         NOT NULL,
    model_id  INT         NOT NULL,
    status    VARCHAR(10) NOT NULL DEFAULT '可用',
    CONSTRAINT pk_gpu              PRIMARY KEY (gpu_id),
    CONSTRAINT uq_gpu_server_index UNIQUE (server_id, gpu_index),
    CONSTRAINT uq_gpu_id_server    UNIQUE (gpu_id, server_id),
    CONSTRAINT ck_gpu_status       CHECK (status IN ('可用', '维护中')),
    CONSTRAINT fk_gpu_server       FOREIGN KEY (server_id) REFERENCES gpu_server (server_id),
    CONSTRAINT fk_gpu_model        FOREIGN KEY (model_id)  REFERENCES gpu_model (model_id)
);

CREATE TABLE reservation (
    reservation_id INT         NOT NULL AUTO_INCREMENT,
    user_id        INT         NOT NULL,
    server_id      INT         NOT NULL,
    start_time     DATETIME    NOT NULL,
    end_time       DATETIME    NOT NULL,
    status         VARCHAR(10) NOT NULL DEFAULT '待使用',
    created_at     DATETIME    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_reservation           PRIMARY KEY (reservation_id),
    CONSTRAINT uq_reservation_id_server UNIQUE (reservation_id, server_id),
    CONSTRAINT ck_reservation_time      CHECK (end_time > start_time),
    CONSTRAINT ck_reservation_duration
        CHECK (TIMESTAMPDIFF(HOUR, start_time, end_time) <= 48),
    CONSTRAINT ck_reservation_hour
        CHECK (MINUTE(start_time) = 0 AND SECOND(start_time) = 0
           AND MINUTE(end_time)   = 0 AND SECOND(end_time)   = 0),
    CONSTRAINT ck_reservation_status
        CHECK (status IN ('待使用', '使用中', '已完成', '已取消', '爽约')),
    CONSTRAINT fk_reservation_user
        FOREIGN KEY (user_id)   REFERENCES lab_user (user_id),
    CONSTRAINT fk_reservation_server
        FOREIGN KEY (server_id) REFERENCES gpu_server (server_id)
);
 
CREATE TABLE reservation_gpu (
    reservation_id INT NOT NULL,
    gpu_id         INT NOT NULL,
    server_id      INT NOT NULL,
    CONSTRAINT pk_reservation_gpu PRIMARY KEY (reservation_id, gpu_id),
    CONSTRAINT fk_rg_reservation
        FOREIGN KEY (reservation_id, server_id)
        REFERENCES reservation (reservation_id, server_id),
    CONSTRAINT fk_rg_gpu
        FOREIGN KEY (gpu_id, server_id)
        REFERENCES gpu (gpu_id, server_id)
);
