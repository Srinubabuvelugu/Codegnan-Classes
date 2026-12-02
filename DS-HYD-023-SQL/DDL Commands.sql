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
    
    
-- creating movies table 
CREATE TABLE MOVIES(
	MID INT,
    MOVIE_NAME VARCHAR(40),
    HERO_NAME VARCHAR(30),
    HEROIN_NAME VARCHAR(30),
    RATING FLOAT,
    RELEASE_DATE date
);

DESCRIBE MOVIES;


-- ADD DIRECTOR NAME FIELD TO MOVIES TABLE
ALTER TABLE MOVIES ADD COLUMN DIRECTOR_NAME VARCHAR(30);
-- ADD GENERS TYPE OF MOVIE
ALTER TABLE MOVIES ADD COLUMN GENERS SET('ACTION', 'DRAMA', 
		'SCI-FI', 'HORROR', 'COMEDY');
-- CHANGE RATING COLUMN DATATYPE AS DOUBLE
-- CHANGE HERO_NAME, HEROIN_NAME COLUMN NAMES AS HERO AND HEROIN
ALTER TABLE MOVIES MODIFY COLUMN RATING DOUBLE,
					RENAME COLUMN HERO_NAME TO HERO,
                    RENAME COLUMN HEROIN_NAME TO HEROINE;
				
                
                
DESC MOVIES;
-- REMOVE THE HEROIN COLUMN
-- ADD LANGUAGE FIELD AFTER THE HERO COLUMN
ALTER TABLE MOVIES DROP COLUMN HEROINE,
			ADD COLUMN LANGUAGE VARCHAR(30) AFTER HERO;


    
    
    
    
    