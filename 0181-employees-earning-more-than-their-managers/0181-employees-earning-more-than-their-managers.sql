# Write your MySQL query statement below
SELECT e1.name AS Employee  from  Employee AS e1 JOIN Employee AS e2 on e1.managerID=e2.id where e1.salary>e2.salary