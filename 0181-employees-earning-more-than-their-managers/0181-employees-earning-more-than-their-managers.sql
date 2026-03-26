select e1.name as Employee  from Employee e1
join (select * from Employee e2) e3
on e1.managerId = e3.id
where e1.salary > e3.salary