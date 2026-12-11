create TABLE users (
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    age integer,
    bio text
);

create table customers (
    id integer primary key,
    name varchar(100),
    age integer
);

--------------------------
insert INTO users VALUES ('mitra','mirzaei',23,'good man');
insert into customers (name,age) values ('leyla',20);

--------------------------
delete from users where first_name = 'javad';

--------------------------
select first_name,last_name from users;

select * from users;


select * from users where first_name='hosein';

