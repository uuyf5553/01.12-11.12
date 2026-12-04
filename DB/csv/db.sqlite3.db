BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "Category" (
	"CategoryID"	INTEGER NOT NULL UNIQUE,
	"CategoryName"	TEXT,
	PRIMARY KEY("CategoryID" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "Ispolnenie" (
	"IspolnenieID"	INTEGER NOT NULL UNIQUE,
	"IspolnenieName"	TEXT NOT NULL,
	PRIMARY KEY("IspolnenieID" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "IspolnenieTovara" (
	"CombinationsID"	INTEGER NOT NULL UNIQUE,
	"TovarsID"	INTEGER NOT NULL,
	"IspolnenieSID"	INTEGER NOT NULL,
	"Balance"	INTEGER NOT NULL,
	PRIMARY KEY("CombinationsID" AUTOINCREMENT),
	FOREIGN KEY("IspolnenieSID") REFERENCES "Ispolnenie"("IspolnenieID"),
	FOREIGN KEY("TovarsID") REFERENCES "Product"("ProductID")
);
CREATE TABLE IF NOT EXISTS "Order" (
	"OrderID"	INTEGER NOT NULL UNIQUE,
	"OrderNumber"	INTEGER NOT NULL UNIQUE,
	"IDClient"	INTEGER NOT NULL,
	"DataOrder"	TEXT NOT NULL,
	PRIMARY KEY("OrderID" AUTOINCREMENT),
	FOREIGN KEY("IDClient") REFERENCES "Users"("UserID")
);
CREATE TABLE IF NOT EXISTS "PodCategory" (
	"PodcategoryID"	INTEGER NOT NULL UNIQUE,
	"categoryes_id"	INTEGER NOT NULL,
	"PodcategoryName"	TEXT NOT NULL,
	PRIMARY KEY("PodcategoryID" AUTOINCREMENT),
	FOREIGN KEY("categoryes_id") REFERENCES "Category"("CategoryID")
);
CREATE TABLE IF NOT EXISTS "Position" (
	"PositionID"	INTEGER NOT NULL UNIQUE,
	"IDOrder"	INTEGER NOT NULL,
	"IDIspolnenieTovara"	INTEGER NOT NULL,
	"Qauntitiy"	INTEGER NOT NULL,
	"PriceOrder"	REAL NOT NULL,
	PRIMARY KEY("PositionID" AUTOINCREMENT),
	FOREIGN KEY("IDIspolnenieTovara") REFERENCES "IspolnenieTovara"("CombinationsID"),
	FOREIGN KEY("IDOrder") REFERENCES "Order"("OrderID")
);
CREATE TABLE IF NOT EXISTS "Product" (
	"ProductID"	INTEGER NOT NULL UNIQUE,
	"Article"	TEXT NOT NULL UNIQUE,
	"Name"	TEXT,
	"Description"	TEXT,
	"Pic"	TEXT,
	"Material"	TEXT,
	"Price"	INTEGER,
	"SuppliersID"	INTEGER NOT NULL,
	"PodcategoryesID"	INTEGER NOT NULL,
	PRIMARY KEY("ProductID" AUTOINCREMENT),
	FOREIGN KEY("PodcategoryesID") REFERENCES "PodCategory"("PodcategoryID"),
	FOREIGN KEY("SuppliersID") REFERENCES "Suppliers"("SupplierID")
);
CREATE TABLE IF NOT EXISTS "Roles" (
	"RolesID"	INTEGER NOT NULL UNIQUE,
	"RoleName"	TEXT,
	PRIMARY KEY("RolesID" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "Suppliers" (
	"SupplierID"	INTEGER,
	"SupplierName"	TEXT NOT NULL,
	PRIMARY KEY("SupplierID")
);
CREATE TABLE IF NOT EXISTS "Users" (
	"UserID"	INTEGER NOT NULL UNIQUE,
	"SecondName"	TEXT NOT NULL,
	"FirstName"	TEXT NOT NULL,
	"ThirdRole"	TEXT,
	"Login"	TEXT NOT NULL UNIQUE,
	"RoleID"	INTEGER,
	PRIMARY KEY("UserID" AUTOINCREMENT),
	FOREIGN KEY("RoleID") REFERENCES "Roles"("RolesID")
);
INSERT INTO "Category" VALUES (1,'Рюкзаки');
INSERT INTO "Category" VALUES (2,'Спальное снаряжение');
INSERT INTO "Category" VALUES (3,'Укрытия');
INSERT INTO "Ispolnenie" VALUES (1,'12 л');
INSERT INTO "Ispolnenie" VALUES (2,'15 л');
INSERT INTO "Ispolnenie" VALUES (3,'20 л');
INSERT INTO "Ispolnenie" VALUES (4,'25 л');
INSERT INTO "Ispolnenie" VALUES (5,'18 л');
INSERT INTO "Ispolnenie" VALUES (6,'22 л');
INSERT INTO "Ispolnenie" VALUES (7,'28 л');
INSERT INTO "Ispolnenie" VALUES (8,'30 л');
INSERT INTO "Ispolnenie" VALUES (9,'35 л');
INSERT INTO "Ispolnenie" VALUES (10,'40 л');
INSERT INTO "Ispolnenie" VALUES (11,'45 л');
INSERT INTO "Ispolnenie" VALUES (12,'50 л');
INSERT INTO "Ispolnenie" VALUES (13,'60 л');
INSERT INTO "Ispolnenie" VALUES (14,'70 л');
INSERT INTO "Ispolnenie" VALUES (15,'80 л');
INSERT INTO "Ispolnenie" VALUES (16,'95 л');
INSERT INTO "Ispolnenie" VALUES (17,'1 место');
INSERT INTO "Ispolnenie" VALUES (18,'2 места');
INSERT INTO "Ispolnenie" VALUES (19,'3 места');
INSERT INTO "Ispolnenie" VALUES (20,'4 места');
INSERT INTO "Ispolnenie" VALUES (21,'5 мест');
INSERT INTO "Ispolnenie" VALUES (22,'6 мест');
INSERT INTO "Ispolnenie" VALUES (23,'8 мест');
INSERT INTO "Ispolnenie" VALUES (24,'10 мест');
INSERT INTO "Ispolnenie" VALUES (25,'160 см');
INSERT INTO "Ispolnenie" VALUES (26,'175 см');
INSERT INTO "Ispolnenie" VALUES (27,'190 см');
INSERT INTO "Ispolnenie" VALUES (28,'170 см');
INSERT INTO "Ispolnenie" VALUES (29,'185 см');
INSERT INTO "Ispolnenie" VALUES (30,'200 см');
INSERT INTO "Ispolnenie" VALUES (31,'150 см');
INSERT INTO "Ispolnenie" VALUES (32,'165 см');
INSERT INTO "Ispolnenie" VALUES (33,'180 см');
INSERT INTO "Ispolnenie" VALUES (34,'195 см');
INSERT INTO "Ispolnenie" VALUES (35,'210 см');
INSERT INTO "IspolnenieTovara" VALUES (1,1,1,0);
INSERT INTO "IspolnenieTovara" VALUES (2,1,2,0);
INSERT INTO "IspolnenieTovara" VALUES (3,1,3,0);
INSERT INTO "IspolnenieTovara" VALUES (4,2,2,0);
INSERT INTO "IspolnenieTovara" VALUES (5,2,3,1);
INSERT INTO "IspolnenieTovara" VALUES (6,2,4,2);
INSERT INTO "IspolnenieTovara" VALUES (7,3,5,0);
INSERT INTO "IspolnenieTovara" VALUES (8,3,6,2);
INSERT INTO "IspolnenieTovara" VALUES (9,3,7,1);
INSERT INTO "IspolnenieTovara" VALUES (10,4,3,1);
INSERT INTO "IspolnenieTovara" VALUES (11,4,4,1);
INSERT INTO "IspolnenieTovara" VALUES (12,4,8,2);
INSERT INTO "IspolnenieTovara" VALUES (13,5,6,1);
INSERT INTO "IspolnenieTovara" VALUES (14,5,7,2);
INSERT INTO "IspolnenieTovara" VALUES (15,5,8,2);
INSERT INTO "IspolnenieTovara" VALUES (16,6,9,1);
INSERT INTO "IspolnenieTovara" VALUES (17,6,10,2);
INSERT INTO "IspolnenieTovara" VALUES (18,6,11,3);
INSERT INTO "IspolnenieTovara" VALUES (19,7,12,5);
INSERT INTO "IspolnenieTovara" VALUES (20,7,13,4);
INSERT INTO "IspolnenieTovara" VALUES (21,7,14,2);
INSERT INTO "IspolnenieTovara" VALUES (22,8,10,2);
INSERT INTO "IspolnenieTovara" VALUES (23,8,12,1);
INSERT INTO "IspolnenieTovara" VALUES (24,8,13,8);
INSERT INTO "IspolnenieTovara" VALUES (25,9,13,3);
INSERT INTO "IspolnenieTovara" VALUES (26,9,14,9);
INSERT INTO "IspolnenieTovara" VALUES (27,9,15,5);
INSERT INTO "IspolnenieTovara" VALUES (28,10,14,4);
INSERT INTO "IspolnenieTovara" VALUES (29,10,15,7);
INSERT INTO "IspolnenieTovara" VALUES (30,10,16,8);
INSERT INTO "IspolnenieTovara" VALUES (31,11,17,2);
INSERT INTO "IspolnenieTovara" VALUES (32,11,18,4);
INSERT INTO "IspolnenieTovara" VALUES (33,11,19,6);
INSERT INTO "IspolnenieTovara" VALUES (34,12,18,0);
INSERT INTO "IspolnenieTovara" VALUES (35,12,19,1);
INSERT INTO "IspolnenieTovara" VALUES (36,12,20,0);
INSERT INTO "IspolnenieTovara" VALUES (37,13,17,8);
INSERT INTO "IspolnenieTovara" VALUES (38,13,18,6);
INSERT INTO "IspolnenieTovara" VALUES (39,13,19,5);
INSERT INTO "IspolnenieTovara" VALUES (40,14,18,3);
INSERT INTO "IspolnenieTovara" VALUES (41,14,19,1);
INSERT INTO "IspolnenieTovara" VALUES (42,14,20,2);
INSERT INTO "IspolnenieTovara" VALUES (43,15,20,1);
INSERT INTO "IspolnenieTovara" VALUES (44,15,21,3);
INSERT INTO "IspolnenieTovara" VALUES (45,15,22,2);
INSERT INTO "IspolnenieTovara" VALUES (46,16,18,12);
INSERT INTO "IspolnenieTovara" VALUES (47,16,19,2);
INSERT INTO "IspolnenieTovara" VALUES (48,16,20,1);
INSERT INTO "IspolnenieTovara" VALUES (49,17,18,4);
INSERT INTO "IspolnenieTovara" VALUES (50,17,20,2);
INSERT INTO "IspolnenieTovara" VALUES (51,17,22,7);
INSERT INTO "IspolnenieTovara" VALUES (52,18,20,0);
INSERT INTO "IspolnenieTovara" VALUES (53,18,22,2);
INSERT INTO "IspolnenieTovara" VALUES (54,18,23,0);
INSERT INTO "IspolnenieTovara" VALUES (55,19,20,4);
INSERT INTO "IspolnenieTovara" VALUES (56,19,22,1);
INSERT INTO "IspolnenieTovara" VALUES (57,19,23,7);
INSERT INTO "IspolnenieTovara" VALUES (58,20,17,2);
INSERT INTO "IspolnenieTovara" VALUES (59,20,18,0);
INSERT INTO "IspolnenieTovara" VALUES (60,20,19,4);
INSERT INTO "IspolnenieTovara" VALUES (61,21,22,1);
INSERT INTO "IspolnenieTovara" VALUES (62,21,23,4);
INSERT INTO "IspolnenieTovara" VALUES (63,21,24,3);
INSERT INTO "IspolnenieTovara" VALUES (64,22,25,4);
INSERT INTO "IspolnenieTovara" VALUES (65,22,26,5);
INSERT INTO "IspolnenieTovara" VALUES (66,22,27,3);
INSERT INTO "IspolnenieTovara" VALUES (67,23,28,0);
INSERT INTO "IspolnenieTovara" VALUES (68,23,29,1);
INSERT INTO "IspolnenieTovara" VALUES (69,23,30,3);
INSERT INTO "IspolnenieTovara" VALUES (70,24,31,10);
INSERT INTO "IspolnenieTovara" VALUES (71,24,32,6);
INSERT INTO "IspolnenieTovara" VALUES (72,24,33,2);
INSERT INTO "IspolnenieTovara" VALUES (73,25,26,1);
INSERT INTO "IspolnenieTovara" VALUES (74,25,34,7);
INSERT INTO "IspolnenieTovara" VALUES (75,25,35,5);
INSERT INTO "IspolnenieTovara" VALUES (76,26,33,2);
INSERT INTO "IspolnenieTovara" VALUES (77,26,30,1);
INSERT INTO "IspolnenieTovara" VALUES (78,26,35,0);
INSERT INTO "IspolnenieTovara" VALUES (79,27,25,4);
INSERT INTO "IspolnenieTovara" VALUES (80,27,33,6);
INSERT INTO "IspolnenieTovara" VALUES (81,27,30,2);
INSERT INTO "IspolnenieTovara" VALUES (82,28,32,3);
INSERT INTO "IspolnenieTovara" VALUES (83,28,29,6);
INSERT INTO "IspolnenieTovara" VALUES (84,28,30,2);
INSERT INTO "IspolnenieTovara" VALUES (85,29,28,2);
INSERT INTO "IspolnenieTovara" VALUES (86,29,27,8);
INSERT INTO "IspolnenieTovara" VALUES (87,29,35,7);
INSERT INTO "IspolnenieTovara" VALUES (88,30,31,2);
INSERT INTO "IspolnenieTovara" VALUES (89,30,26,9);
INSERT INTO "IspolnenieTovara" VALUES (90,30,34,5);
INSERT INTO "IspolnenieTovara" VALUES (91,31,33,3);
INSERT INTO "IspolnenieTovara" VALUES (92,31,30,7);
INSERT INTO "Order" VALUES (1,7001,12,'2027-04-12');
INSERT INTO "Order" VALUES (2,7002,13,'2027-04-30');
INSERT INTO "Order" VALUES (3,7003,14,'2027-05-01');
INSERT INTO "Order" VALUES (4,7004,15,'2027-05-04');
INSERT INTO "Order" VALUES (5,7005,16,'2027-05-10');
INSERT INTO "Order" VALUES (6,7006,17,'2027-05-16');
INSERT INTO "Order" VALUES (7,7007,18,'2027-05-24');
INSERT INTO "Order" VALUES (8,7008,19,'2027-05-31');
INSERT INTO "Order" VALUES (9,7009,20,'2027-06-01');
INSERT INTO "Order" VALUES (10,7010,12,'2027-06-01');
INSERT INTO "PodCategory" VALUES (1,1,'Однодневные рюкзаки');
INSERT INTO "PodCategory" VALUES (2,1,'Треккинговые рюкзаки');
INSERT INTO "PodCategory" VALUES (3,2,'Коврики');
INSERT INTO "PodCategory" VALUES (4,2,'Спальные мешки');
INSERT INTO "PodCategory" VALUES (5,3,'Палатки');
INSERT INTO "PodCategory" VALUES (6,3,'Тенты');
INSERT INTO "Position" VALUES (1,1,1,1,3490.0);
INSERT INTO "Position" VALUES (2,1,32,2,11200.0);
INSERT INTO "Position" VALUES (3,1,81,1,1890.0);
INSERT INTO "Position" VALUES (4,2,8,2,3860.0);
INSERT INTO "Position" VALUES (5,2,54,1,5680.0);
INSERT INTO "Position" VALUES (6,2,70,1,5930.0);
INSERT INTO "Position" VALUES (7,3,6,1,4280.0);
INSERT INTO "Position" VALUES (8,3,16,1,8880.0);
INSERT INTO "Position" VALUES (9,3,38,2,22490.0);
INSERT INTO "Position" VALUES (10,4,10,1,5120.0);
INSERT INTO "Position" VALUES (11,4,29,2,14850.0);
INSERT INTO "Position" VALUES (12,4,69,1,8950.0);
INSERT INTO "Position" VALUES (13,5,32,2,11200.0);
INSERT INTO "Position" VALUES (14,5,42,1,13560.0);
INSERT INTO "Position" VALUES (15,5,49,1,4200.0);
INSERT INTO "Position" VALUES (16,6,21,1,12490.0);
INSERT INTO "Position" VALUES (17,6,43,1,26900.0);
INSERT INTO "Position" VALUES (18,6,65,2,7680.0);
INSERT INTO "Position" VALUES (19,7,25,1,13760.0);
INSERT INTO "Position" VALUES (20,7,56,2,6480.0);
INSERT INTO "Position" VALUES (21,7,84,1,4970.0);
INSERT INTO "Position" VALUES (22,8,17,2,8880.0);
INSERT INTO "Position" VALUES (23,8,63,1,9820.0);
INSERT INTO "Position" VALUES (24,8,73,1,9280.0);
INSERT INTO "Position" VALUES (25,9,15,1,3562.5);
INSERT INTO "Position" VALUES (26,9,34,1,11880.0);
INSERT INTO "Position" VALUES (27,9,89,2,990.0);
INSERT INTO "Position" VALUES (28,10,22,1,8235.0);
INSERT INTO "Position" VALUES (29,10,59,2,3877.5);
INSERT INTO "Position" VALUES (30,10,78,1,4680.0);
INSERT INTO "Product" VALUES (1,'TR-001','Рюкзак «Мох»','Компактный рюкзак с округлой молнией и мягкими лямками для коротких выходов.','TR-001.png','Полиэстер 420D, сетчатая подкладка',3490,4,1);
INSERT INTO "Product" VALUES (2,'TR-002','Рюкзак «Быстрина»','Передняя эластичная шнуровка удерживает ветровку на переходе.','TR-002.png','Нейлон 210D рипстоп, эластичный шнур',4280,5,1);
INSERT INTO "Product" VALUES (3,'TR-003','Рюкзак «Листопад»','Боковые карманы для фляг и передний карман с изогнутой молнией.','TR-003.png','Полиэстер 450D, сетка',3860,3,1);
INSERT INTO "Product" VALUES (4,'TR-004','Рюкзак «Черника»','Вход в основное отделение сворачивается и фиксируется ремнём.','TR-004.png','Полиэстер с полиуретановой пропиткой',5120,4,1);
INSERT INTO "Product" VALUES (5,'TR-005','Рюкзак «Зарница»','Основное отделение открывается по периметру для удобной укладки вещей.','TR-005.png','Нейлон 330D, полиэстер',4750,5,1);
INSERT INTO "Product" VALUES (6,'TR-006','Рюкзак «Перевал»','Верхний клапан и фронтальный сетчатый карман для вещей в дороге.','TR-006.png','Нейлон 420D, сетка',8880,7,2);
INSERT INTO "Product" VALUES (7,'TR-007','Рюкзак «Горизонт»','Два объёмных боковых кармана и регулируемая спинка.','TR-007.png','Полиэстер 600D, алюминиевые латы',12490,1,2);
INSERT INTO "Product" VALUES (8,'TR-008','Рюкзак «Лесник»','Сворачиваемая горловина защищает содержимое от брызг.','TR-008.png','Нейлон рипстоп 420D',10980,4,2);
INSERT INTO "Product" VALUES (9,'TR-009','Рюкзак «Рассвет»','Клапан регулируется по высоте, на поясном ремне предусмотрены карманы.','TR-009.png','Нейлон 500D, вспененный полиэтилен',13760,3,2);
INSERT INTO "Product" VALUES (10,'TR-010','Рюкзак «Камень»','Боковые стяжки фиксируют груз, широкий пояс распределяет нагрузку.','TR-010.png','Полиэстер 600D, алюминиевые латы',14850,7,2);
INSERT INTO "Product" VALUES (11,'TR-011','Палатка «Роща»','Самонесущая полусфера с перекрёстными дугами и тамбуром.','TR-011.png','Полиэстер 68D, дуги из алюминия',11200,1,5);
INSERT INTO "Product" VALUES (12,'TR-012','Палатка «Песчаник»','Туннельная конструкция на трёх дугах с торцевым входом.','TR-012.png','Полиэстер 75D, дуги из дюралюминия',15840,2,5);
INSERT INTO "Product" VALUES (13,'TR-013','Палатка «Седловина»','Низкий купол с перекрёстными дугами и тамбуром для снаряжения.','TR-013.png','Силиконизированный нейлон, алюминий',22490,7,5);
INSERT INTO "Product" VALUES (14,'TR-014','Палатка «Уголёк»','Двухслойная полусфера с боковым тамбуром.','TR-014.png','Полиэстер 75D, алюминий',13560,6,5);
INSERT INTO "Product" VALUES (15,'TR-015','Палатка «Слобода»','Высокая кемпинговая палатка с почти вертикальными стенками.','TR-015.png','Полиэстер 190T, стальной каркас',26900,8,5);
INSERT INTO "Product" VALUES (16,'TR-016','Палатка «Ельник»','Туннельная палатка с удлинённым передним тамбуром для рюкзаков.','TR-016.png','Нейлон 70D с пропиткой, алюминий',18700,1,5);
INSERT INTO "Product" VALUES (17,'TR-017','Тент «Жнивьё»','Прямоугольное полотнище для двускатной установки между опорами.','TR-017.png','Полиэстер рипстоп, полиуретановое покрытие',4200,2,6);
INSERT INTO "Product" VALUES (18,'TR-018','Тент «Поляна»','Шестиугольный тент с усиленными точками крепления растяжек.','TR-018.png','Нейлон 70D, стропа',5680,8,6);
INSERT INTO "Product" VALUES (19,'TR-019','Тент «Терракота»','Квадратный тент с центральной петлёй можно установить домиком.','TR-019.png','Полиэстер 210T с пропиткой',6480,3,6);
INSERT INTO "Product" VALUES (20,'TR-020','Тент «Стриж»','Ромбовидное укрытие с двумя основными точками подвеса.','TR-020.png','Силиконизированный нейлон 40D',5170,5,6);
INSERT INTO "Product" VALUES (21,'TR-021','Тент «Дюна»','Широкий групповой навес на четырёх опорах.','TR-021.png','Полиэстер 300D, стальные стойки',9820,8,6);
INSERT INTO "Product" VALUES (22,'TR-022','Спальник «Озеро»','Кокон с капюшоном и поперечными секциями утеплителя.','TR-022.png','Нейлон 40D, полиэфирное волокно',7680,6,4);
INSERT INTO "Product" VALUES (23,'TR-023','Спальник «Костёр»','Тёплый кокон с диагональной стёжкой и планкой вдоль молнии.','TR-023.png','Полиэстер рипстоп, синтетический пух',8950,1,4);
INSERT INTO "Product" VALUES (24,'TR-024','Спальник «Опушка»','Прямоугольный мешок расстёгивается в одеяло.','TR-024.png','Полиэстер 190T, полая синтетическая нить',5930,4,4);
INSERT INTO "Product" VALUES (25,'TR-025','Спальник «Сумерки»','Зауженный кокон с регулируемым капюшоном и мягкой подкладкой.','TR-025.png','Нейлон 30D, микроволокно',9280,6,4);
INSERT INTO "Product" VALUES (26,'TR-026','Спальник «Морошка»','Мешок-одеяло с боковой молнией и карманом для мелочей.','TR-026.png','Полиэстер 210T, холлофайбер',6240,3,4);
INSERT INTO "Product" VALUES (27,'TR-027','Коврик «Лишайник»','Ячеистый складной коврик собирается гармошкой.','TR-027.png','Вспененный полиэтилен',1890,4,3);
INSERT INTO "Product" VALUES (28,'TR-028','Коврик «Волна»','Надувной прямоугольный коврик с поперечными камерами и клапаном.','TR-028.png','Нейлон 40D, термополиуретан',4970,5,3);
INSERT INTO "Product" VALUES (29,'TR-029','Коврик «Глина»','Самонадувающийся коврик с округлыми углами и поворотным клапаном.','TR-029.png','Полиэстер 75D, открытоячеистая пена',5460,8,3);
INSERT INTO "Product" VALUES (30,'TR-030','Коврик «Олива»','Гладкий пенополиэтиленовый коврик сворачивается в рулон.','TR-030.png','Двухслойный вспененный полиэтилен',1320,2,3);
INSERT INTO "Product" VALUES (31,'TR-031','Коврик «Слива»','Зауженный надувной коврик с продольными камерами.',NULL,'Нейлон 30D, термополиуретан',6480,6,3);
INSERT INTO "Roles" VALUES (1,'Авторизованный пользователь');
INSERT INTO "Roles" VALUES (2,'Администратор');
INSERT INTO "Roles" VALUES (3,'Менеджер');
INSERT INTO "Suppliers" VALUES (1,'Белый склон');
INSERT INTO "Suppliers" VALUES (2,'Вольный ветер');
INSERT INTO "Suppliers" VALUES (3,'Земляника');
INSERT INTO "Suppliers" VALUES (4,'Лесная артель');
INSERT INTO "Suppliers" VALUES (5,'Речной берег');
INSERT INTO "Suppliers" VALUES (6,'Северная нить');
INSERT INTO "Suppliers" VALUES (7,'Скальный двор');
INSERT INTO "Suppliers" VALUES (8,'Тихий лагерь');
INSERT INTO "Users" VALUES (1,'Белов','Максим','Андреевич','m.belov',2);
INSERT INTO "Users" VALUES (2,'Смирнова','Алёна','Игоревна','a.smirnova',2);
INSERT INTO "Users" VALUES (3,'Ушаков','Роман','Олегович','r.ushakov',2);
INSERT INTO "Users" VALUES (4,'Громова','Тамара','Ильинична','t.gromova',2);
INSERT INTO "Users" VALUES (5,'Носова','Ольга','Павловна','o.nosova',3);
INSERT INTO "Users" VALUES (6,'Ефимов','Глеб','Петрович','g.efimov',3);
INSERT INTO "Users" VALUES (7,'Кирсанов','Вадим','Ильич','v.kirsanov',3);
INSERT INTO "Users" VALUES (8,'Миронова','Вера','Юрьевна','v.mironova',3);
INSERT INTO "Users" VALUES (9,'Мазур','Лев','Антонович','l.mazur',3);
INSERT INTO "Users" VALUES (10,'Синицына','Марина','Даниловна','m.sinitsyna',3);
INSERT INTO "Users" VALUES (11,'Чернов','Андрей','Борисович','a.chernov',3);
INSERT INTO "Users" VALUES (12,'Дроздова','Лидия','Викторовна','l.drozdova',1);
INSERT INTO "Users" VALUES (13,'Сафонов','Павел','Григорьевич','p.safonov',1);
INSERT INTO "Users" VALUES (14,'Тихонова','Анна','Дмитриевна','a.tikhonova',1);
INSERT INTO "Users" VALUES (15,'Зимин','Олег','Романович','o.zimin',1);
INSERT INTO "Users" VALUES (16,'Корнева','Инга','Олеговна','i.korneva',1);
INSERT INTO "Users" VALUES (17,'Власов','Иван','Денисович','i.vlasov',1);
INSERT INTO "Users" VALUES (18,'Горина','Ирина','Владимировна','i.gorina',1);
INSERT INTO "Users" VALUES (19,'Давыдов','Артур','Витальевич','a.davydov',1);
INSERT INTO "Users" VALUES (20,'Борисова','Нина','Сергеевна','n.borisova',1);
COMMIT;
