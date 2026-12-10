use it_company;

create table employees1(
	id varchar(10),
    name varchar(20),
    dept_id varchar(10),
    salary int
);

create table dept(
id varchar(10),
dept_name varchar(20),
location varchar(20)
);

insert into employees1(id, name, dept_id, salary)
			values('e1', 'A', 'd1', 30),
					('e2', 'B', 'd1', 35),
                    ('e3', 'C', 'd2', 25),
                    ('e4', 'D', 'd2', 29),
                    ('e5', 'E', Null, 31);

insert into dept(id, dept_name, location)
			values('d1','it', 'AP'),
					('d2','Sales', 'TG'),
                    ('d3','HR', 'UP');
select * from employees1;
select * from dept;

--  return employee details with dept name who belongs to some dept
select id, name, dept_name from employees1 
inner join dept 
on employees1.dept_id = dept.d_id;

--  return employee details with dept name who belongs to some dept 
-- 						with salary morethan 30
select id, name, dept_name from employees1 
inner join dept 
on employees1.dept_id = dept.d_id
where salary > 30;

--  each dept employee count
select dept_id, count(*) from employees1
group by dept_id;


select dept_name, count(*) from employees1
inner join dept
on employees1.dept_id = dept.d_id
group by dept_name;


-- return every employee details with dept name


alter table dept rename column id to d_id;