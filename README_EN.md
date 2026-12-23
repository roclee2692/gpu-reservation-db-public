# Lab GPU Reservation Database

[中文](README.md) | English | [Deutsch](README_DE.md)

A MySQL course-design project for reserving GPUs on shared lab servers. It models research groups, users, servers, GPU models and cards, reservations, and the intended usage records and quota rules.

![Entity–relationship diagram](er/ER图.svg)

## Reading order

1. [Requirements and business rules](01_选题与需求说明.md)
2. [Conceptual design and ER diagram](02_概念设计与ER图.md)
3. [Relational schema and normalization](03_关系模式与规范化.md)
4. [Course-report excerpt](报告/课程设计报告.md)
5. [Published DDL](schema.sql)

## Build the schema

Run `schema.sql` in a test database using MySQL 8.0.16 or later, then inspect the result:

```sql
SHOW TABLES FROM gpu_reservation_db;
```

The published script currently creates seven tables: `lab_group`, `lab_user`, `gpu_server`, `gpu_model`, `gpu`, `reservation`, and `reservation_gpu`. The design documents also discuss an eighth table, `usage_log`, but that table, sample data, views, index experiments, and stored procedures are not included in the published script.

## Scope and limitations

This is a database-course schema and documentation repository, not a deployable reservation service. The DDL alone cannot prevent cross-row overlapping reservations, reservations for GPUs under maintenance, or quota overuse. The original design planned to enforce those rules with stored procedures and transactions, but that implementation is not published here. The report’s experiment conclusions come from the original course record and were not rerun for this publication.

## Verification boundary

The repository-relative links and the ER diagram file were checked. There is no CI workflow in the repository. This README describes only what can be confirmed from the published files; it does not present unpublished implementations or experiments that were not rerun as validated features.
