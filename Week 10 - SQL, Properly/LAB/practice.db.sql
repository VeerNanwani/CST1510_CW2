BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "games" (
	"id"	INTEGER,
	"title"	TEXT NOT NULL,
	"genre"	TEXT NOT NULL,
	"year"	INTEGER,
	"rating"	REAL,
	PRIMARY KEY("id" AUTOINCREMENT)
);
INSERT INTO "games" VALUES (1,'Celeste','Platformer',2018,8.9);
INSERT INTO "games" VALUES (2,'Stardew Valley','Simulation',2016,8.7);
INSERT INTO "games" VALUES (3,'Portal 2','Puzzle',2011,9.5);
INSERT INTO "games" VALUES (5,'Hades','Roguelike',2020,9.3);
INSERT INTO "games" VALUES (6,'Minecraft','Sandbox',2011,8.8);
COMMIT;
