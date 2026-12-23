# Datenbank für GPU-Reservierungen im Labor

[中文](README.md) | [English](README_EN.md) | Deutsch

Ein MySQL-Kursprojekt zur Reservierung von GPUs auf gemeinsam genutzten Laborservern. Modelliert werden Arbeitsgruppen, Benutzer, Server, GPU-Modelle und -Karten, Reservierungen sowie die vorgesehenen Nutzungsprotokolle und Kontingentregeln.

![Entity-Relationship-Diagramm](er/ER图.svg)

## Lesereihenfolge

1. [Anforderungen und Geschäftsregeln](01_选题与需求说明.md)
2. [Konzeptioneller Entwurf und ER-Diagramm](02_概念设计与ER图.md)
3. [Relationales Schema und Normalisierung](03_关系模式与规范化.md)
4. [Auszug aus dem Kursbericht](报告/课程设计报告.md)
5. [Veröffentlichtes DDL](schema.sql)

## Schema anlegen

Führe `schema.sql` in einer Testdatenbank mit MySQL 8.0.16 oder höher aus und prüfe anschließend das Ergebnis:

```sql
SHOW TABLES FROM gpu_reservation_db;
```

Das veröffentlichte Skript legt derzeit sieben Tabellen an: `lab_group`, `lab_user`, `gpu_server`, `gpu_model`, `gpu`, `reservation` und `reservation_gpu`. In den Entwurfsdokumenten wird außerdem eine achte Tabelle `usage_log` beschrieben. Diese Tabelle sowie Beispieldaten, Views, Index-Experimente und Stored Procedures sind im veröffentlichten Skript jedoch nicht enthalten.

## Umfang und Grenzen

Dies ist ein Schema- und Dokumentationsrepository für ein Datenbankpraktikum, kein direkt einsetzbarer Reservierungsdienst. Das DDL allein verhindert weder sich überschneidende Reservierungen über mehrere Zeilen hinweg noch Reservierungen für GPUs in Wartung oder eine Überschreitung des Gruppenbudgets. Im ursprünglichen Entwurf sollten diese Regeln durch Stored Procedures und Transaktionen erzwungen werden; diese Implementierung ist hier nicht veröffentlicht. Die Experimentergebnisse im Bericht stammen aus der ursprünglichen Kursdokumentation und wurden für diese Veröffentlichung nicht erneut ausgeführt.

## Prüfgrenze

Die relativen Repository-Links und die ER-Diagrammdatei wurden geprüft. Das Repository enthält keinen CI-Workflow. Dieses README beschreibt nur Aussagen, die sich aus den veröffentlichten Dateien bestätigen lassen; nicht veröffentlichte Implementierungen oder nicht erneut ausgeführte Experimente werden nicht als validierte Funktionen dargestellt.
