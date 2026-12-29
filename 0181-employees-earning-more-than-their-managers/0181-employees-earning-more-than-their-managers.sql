# Write your MySQL query statement below
SELECT e1.name AS Employee from  Employee AS e1 WHERE e1.salary>(SELECT e2.salary from  Employee AS e2 where e1.managerID=e2.id)