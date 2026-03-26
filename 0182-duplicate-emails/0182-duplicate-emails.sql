# Write your MySQL query statement below
select email from 
(select email, count(*) as cnt from Person
group by email) as p1
where p1.cnt >1