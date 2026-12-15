
import sqlite3

con = sqlite3.connect("toyroster.db")
cur = con.cursor()

cur.executescript("""
DROP TABLE IF EXISTS toys;

CREATE TABLE toys (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    stock INTEGER NOT NULL,
    cost REAL NOT NULL,
    category TEXT NOT NULL
);

INSERT INTO toys (id, name, stock, cost, category) VALUES
(1, 'Lego', 20, 43.99, 'Construction'),
(2, 'Teddy Bear', 25, 14.99, 'Soft Toys'),
(3, 'Remote Control Car', 8, 29.99, 'Electronics'),
(4, 'Barbie Doll', 15, 19.99, 'Dolls'),
(5, 'Football', 30, 12.99, 'Sports'),
(6, 'Monopoly', 12, 24.99, 'Board Games'),
(7, 'Hot Wheels', 50, 4.99, 'Vehicles'),
(8, 'Puzzle', 18, 9.99, 'Puzzles'),
(9, 'Nerf Blaster', 3, 34.99, 'Action Toys'),
(10, 'Train Set', 3, 49.99, 'Construction'),
(11, 'Lego Star Wars', 12, 59.99, 'Construction'),
(12, 'Barbie Dreamhouse', 4, 129.99, 'Dolls'),
(13, 'Unicorn Teddy', 18, 16.99, 'Soft Toys'),
(14, 'Dollhouse', 6, 79.99, 'Dolls'),
(15, 'Video Game', 15, 49.99, 'Gaming'),
(16, 'Stuffed Penguin', 20, 12.99, 'Soft Toys'),
(17, 'Hot Wheels Track', 8, 39.99, 'Vehicles'),
(18, 'Art Set', 24, 19.99, 'Arts and Crafts'),
(19, 'Robot Toy', 5, 44.99, 'Electronics'),
(20, 'Play Kitchen', 3, 89.99, 'Role Play'),
(21, 'Superhero Costume', 10, 24.99, 'Costumes'),
(22, 'Bicycle', 2, 149.99, 'Sports'),
(23, 'Dinosaur Set', 16, 22.99, 'Action Toys'),
(24, 'Roller Skates', 7, 39.99, 'Sports'),
(25, 'LEGO Friends', 14, 34.99, 'Construction'),
(26, 'Drum Kit', 0, 99.99, 'Music'),
(27, 'Magic Kit', 12, 19.99, 'Role Play'),
(28, 'Remote Control Drone', 4, 69.99, 'Electronics'),
(29, 'Princess Castle', 6, 54.99, 'Dolls'),
(30, 'Football Boots', 9, 34.99, 'Sports'),
(31, 'Plush Rabbit', 22, 14.99, 'Soft Toys'),
(32, 'Gaming Console', 2, 449.99, 'Gaming'),
(33, 'Paint Set', 0, 15.99, 'Arts and Crafts'),
(34, 'Monster Truck', 11, 24.99, 'Vehicles'),
(35, 'Toy Pony', 8, 29.99, 'Action Toys'),
(36, 'Science Kit', 13, 27.99, 'Educational'),
(37, 'RTX 5090Ti', 11, 2999.99, 'Computer Hardware');
""")

con.commit()

cur.execute("SELECT COUNT(*) FROM toys")
print(f"Successfully created toyroster.db with {cur.fetchone()[0]} products.")

con.close()
