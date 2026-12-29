# Write your MySQL query statement below
select p.firstname,p.lastname,a.city,a.state from  Address AS a RIGHT JOIN Person AS p  ON p.personId=a.personId