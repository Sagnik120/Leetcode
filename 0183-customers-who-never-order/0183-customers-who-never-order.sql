# Write your MySQL query statement below
SELECT c.name AS Customers from Customers AS c where c.id NOT IN (select customerId from Orders)