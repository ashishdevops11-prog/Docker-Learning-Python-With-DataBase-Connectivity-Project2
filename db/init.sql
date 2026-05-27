create database if not exists testdb;
use testdb;

create table if not exists logtable(id int primary key auto_increment,name varchar(200));
insert into logtable(name) values('Ashish');