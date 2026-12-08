use music;


-- data insertion into songs tables

desc songs;
insert into songs values(1,'jabilamma','jabili', 'shruthi', 1);

insert into songs(sno, song_name, movie_name, singer)
 values(2,'vennelamma','vennela', 'siri');
 
 select * from songs;