create table users (
    id integer primary key,
    first_name varchar(50),
    last_name varchar(50)
);

create TABLE addresses(
    id integer primary key,
    country varcahr(100),
    user_id integer references users(id) unique
);

insert into users (first_name,last_name) values ('mohamad','mortezaei');
insert into users (first_name,last_name) values ('mirza','molayi'),('mostafa','rahmani');
insert into users (first_name,last_name) values ('nastaran','jamshidi');
insert into addresses (country,user_id) values ('iran',1);
insert into addresses (country,user_id) values ('iran',3);
insert into addresses (country,user_id) values ('litvani',2);



select * from users;
select * from addresses;

select * from users JOIN addresses on users.id = addresses.user_id;
select * from users left JOIN addresses on users.id = addresses.user_id;
-- constraint