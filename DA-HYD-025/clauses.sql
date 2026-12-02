-- create datasets database
create database datasets;

-- select database
use datasets;

rename table `tips tips` to tips; 

-- 1. check tips schema
desc tips;
-- 2. change sex column name to Gender
alter table tips rename column sex to gender;
-- 3. change gender, smoker colums datatype as enum
ALTER TABLE TIPS MODIFY COLUMN GENDER ENUM('MALE','FEMALE'), 
				MODIFY COLUMN SMOKER ENUM('YES', 'NO');
-- day colum datatype as varchar
ALTER TABLE TIPS MODIFY COLUMN DAY VARCHAR(20);
-- 4. convert total_bill and tip field datatype as float
ALTER TABLE TIPS MODIFY COLUMN TOTAL_BILL FLOAT, 
				MODIFY COLUMN TIP FLOAT;
DESC TIPS;
-- 5. select all fields data
SELECT * FROM TIPS;

-- 6. select total_bill and tip
SELECT tip, TOTAL_BILL FROM TIPS;
-- 7. SELECT FEMALE RECODS
select * from tips where gender = 'female';
-- 8. SELECT MALE RECORDS
select * from tips where gender = 'male';
-- 9.SELECT NON-SMOKER FEMALE RECORDS
select * from tips
where gender = 'female' and smoker='no';
-- 10. SELECT MALE SMOKER RCORDS
select * from tips
where gender = 'male' and smoker='yes';
-- 11. GET RECORDS WHOSE SIZE EITHER 2 OR 4
select * from tips where size = 2 or size = 4;

select * from tips where size in (2, 4);
-- 12. GET THE RECODS WHOSE IN EITHER 2, 3, 4, OR 5
select * from tips
where size = 2 or size = 3 or size = 4 or size = 5;
select * from tips
where size in (2,3,4,5);

select * from tips
where size between 2 and 5;
-- 13. GET THE RECORDS WHICH IS TIPE IS MORETHEN TOTAL_BILL
select * from tips where total_bill < tip;
-- 14. FIND THE SUNDAY RECORDS
select * from tips where day='sun';
-- 15. Find the total tip 
select sum(tip) as "Total tip" from tips;



-- 16. Find the total records count
select count(*) as Total_records from tips;
-- 17. Find the female records count
select count(*) as "Female Records count" from tips
where gender = 'female';
-- 18. find the non-smoker records count and their total tip
select count(*) as Total_non_smoker_count, sum(tip) as Total_tip from tips
where smoker = 'no';
-- 19. find somker records with size 2(descending order as per the tip)
select * from tips
where size = 2
order by tip desc;

-- 20. get the top 3 total bill records
select * from tips
order by total_bill desc
limit 3;
-- 21. get the tops 2 male total bills
select * from tips
where gender = 'male'
order by total_bill desc
limit 2;
-- 22. get size 2 count
select count(*) from tips where size = 2;
-- 23. get size 3 count
select count(*) from tips where size = 3;
-- 24. get size 4 count
select count(*) from tips where size = 4;
-- 25. get the 2's, 3's and 4's size count;
select size, count(*) from tips
where size in (2,3,4);

select total_bill, sum(total_bill) from tips;


-- 25. get the 2's, 3's and 4's size count;
select size, count(*), sum(total_bill) from tips
where size in (2,3,4)
group by size;

-- 26. get records count as per the gender
select gender, count(*) from tips
group by gender;
-- 27. get the each size female records count
select size, count(*) as "TotalFemalCount" from tips
where gender = 'female'
group by size;
-- 28. get each day total bill for smokers
-- 		(sort the records in descending order as per the total_bill)
select day, sum(total_bill) from tips
where smoker = 'yes'
group by day
order by sum(total_bill) desc;

-- 29. get the each size male and female count
select size, gender, count(*) from tips
group by size, gender;