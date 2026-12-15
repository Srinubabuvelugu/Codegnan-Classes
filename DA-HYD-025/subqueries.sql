use it_company;

select * from employees;
-- return 'it' dept employees
select * from employees 
where dept = 'it';

-- retrun the employee details those who are belongs to 102 id's dept
select * from employees
where dept = (select dept from employees 
			where empid = 102);
            
select * from employees1;
--  return employes those salry is more than average salary of employees
select * from employees1
where salary > (select avg(salary) from employees1);
-- return the depts whose employees total count is more 
--                   then the d2 dept employe count
select dept_id, count(*) from employees1
group by dept_id
having count(*) > (select count(*) from employees1 
					where dept_id = 'd2');

-- return the depts which is averge salary is morethan 30k
select dept_id, avg(salary) from employees1
group by dept_id
having avg(salary) > 30;

--  derived table or temprory table
select dept_id, avg(salary) as avg_salary from employees1
group by dept_id;

select * from (select dept_id, avg(salary) as avg_salary from employees1
group by dept_id) as dept_Avg_Salary 
where avg_Salary > 30;

-- subquery in select clause
select (select count(*) from employees1) as total_count;

--  return employee details those we are belongs to e1 dept, (along with dept name)
select * from dept;
select * from employees1;

select id, name, dept_name from employees1 e 
inner join dept d 
on e.dept_id = d.dept_id
where d.dept_id = (select dept_id from employees1 where id = 'e1');

-- return the employee details those are belongs to 'e1' dept , except 'e1'
select id, name, dept_id from employees1 
where dept_id = (select dept_id from employees1 where id = 'e1') and id != 'e1';


-- select maximum slaary 
select max(salary) from employees1;
-- select maximum salary employee details
select * from employees1
order by salary desc
limit 1;


select * from employees1 
where salary = (select max(salary) from employees1);
update employees1 set salary = 35 where id = 'e1';
set sql_safe_updates=0;
select * from  employees1;

select * from employees1;
-- multi row suqueries
-- return the employee details those salary is grater than any one of sales(d2) dept employees salary
select * from employees1
where salary > any(select salary from employees1 where dept_id = 'd2');
-- return the employee details those salary is grater than any one of sales dept employees salary
-- 													except sales(d2) dept
-- return the sale(d2) dept employee data
select * from employees1
where dept_id = 'd2';

select * from employees1
where id in (select id from employees1 where dept_id = 'd2');


-- return the employee details those salary is grater than all of sales(d2) dept employees salary
select * from employees1
where salary > all(select salary from employees1 where dept_id = 'd2');

-- use classicmodels
use classicmodels;

select * from customers;
select * from orders where ordernumber = 10107;
-- return the customer details who placed order
select * from customers
where customernumber in (select customernumber from orders);

select * from customers
where exists(select 1 from orders where orders.customernumber = customers.customernumber);

select * from orderdetails;
-- return the customer details those who are placed order  product code = 'S10_1678'
--  nested subqueries
select * from customers 
where customernumber in (select customernumber from orders
						where ordernumber in (select ordernumber from orderdetails
												where productcode = 'S10_1678'));
                                                
