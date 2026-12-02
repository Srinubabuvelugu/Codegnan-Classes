-- creating database
create database if not exists music;

-- selecting database
-- syntax: use database_name;
use music;

-- create songs table
create table songs(
	Sno int,
    song_name varchar(50),
    movie_name varchar(50),
    singer varchar(50), 
    favourite int,
    playlist_name varchar(50)
);


-- check table description
-- syntax: describe table_name;
describe songs;
    

    
    
    
    
    