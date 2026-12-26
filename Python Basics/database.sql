CREATE TABLE students (
    id INT,
    name VARCHAR(50),
    age INT
);

INSERT INTO students (id, name, age) VALUES (1, 'Fawad', 20);
INSERT INTO students (id, name, age) VALUES (2, 'John', 22);
INSERT INTO students (id, name, age) VALUES (3, 'Maria', 19);

SELECT * FROM students;

SELECT name FROM students;

SELECT * FROM students
WHERE age > 20
ORDER BY age DESC;

UPDATE students
SET age = 21
WHERE name = 'Ana';

DELETE FROM students
WHERE name = 'John';

-- 8️⃣ Final table view
SELECT * FROM students;

select * from students where name like 'F%';
my name is fawadullah 
i am from mardan and the strundets table contains my name and age. I am 20 years old.
