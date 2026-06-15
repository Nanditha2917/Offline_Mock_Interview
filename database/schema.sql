CREATE TABLE IF NOT EXISTS theory_questions(

 id INTEGER PRIMARY KEY AUTOINCREMENT,
 subject TEXT,
 question TEXT,
 answer TEXT,
 source TEXT

);

CREATE TABLE IF NOT EXISTS coding_questions(

 id INTEGER PRIMARY KEY AUTOINCREMENT,
 title TEXT,
 difficulty TEXT,
 description TEXT,
 source TEXT

);

CREATE TABLE IF NOT EXISTS aptitude_questions(

 id INTEGER PRIMARY KEY AUTOINCREMENT,
 question TEXT,
 option1 TEXT,
 option2 TEXT,
 option3 TEXT,
 option4 TEXT,
 answer TEXT

);