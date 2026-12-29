# Write your MySQL query statement below
Delete p1 from Person AS P1 JOIN Person AS p2 on p1.email=p2.email where p1.id>p2.id