import sqlite3 

db_name='MoviesIMDB.db'

def init_db():
    conn=sqlite3.connect(db_name)
    conn.close()

#init_db()

def create_table():
    query='''create table if not exists movies
    (id integer primary key autoincrement,
    movie_name text ,
    country text ,
    year integer ,
    imdb_rate real,
    photo text
    )
    
    
    '''
    conn=sqlite3.connect(db_name)
    cursor=conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()

#
#create_table()

def insert_record(movie_name,country,year,imdb_rate,photo='a'):
    query='insert into movies(movie_name,country,year,imdb_rate,photo) values(?,?,?,?,?)'
    conn=sqlite3.connect(db_name)
    cursor=conn.cursor()
    cursor.execute(query,(movie_name,country,year,imdb_rate,photo))
    conn.commit()
    conn.close()

#insert_record('Fight Club','USA',1990,8.3)

#insert_record('City Of God','BRZ',2005,7.8)

def select_all_records():
    query='select * from movies'
    conn=sqlite3.connect(db_name)
    cursor=conn.cursor()
    x=cursor.execute(query).fetchall()
    conn.close()
    return x

#print(select_all_records())

#------------------------------------------

def select_one_record_by_id(id):
    query='select * from movies where id = ?'
    conn=sqlite3.connect(db_name)
    cursor=conn.cursor()
    x=cursor.execute(query,(id,)).fetchone()
    conn.close()
    return x

#print(select_one_record_by_id(2))

#-------------------------------------------

def update_record_by_id(idd , imdb):
    query='update movies set imdb_rate = ? where id = ?'
    conn=sqlite3.connect(db_name)
    cursor=conn.cursor()
    cursor.execute(query,(imdb  , idd))
    conn.commit()
    conn.close()

def delete_record_by_id(id):
    query='delete from movies where id = ?'
    conn=sqlite3.connect(db_name)
    cursor=conn.cursor()
    cursor.execute(query,(id  , ))
    conn.commit()
    conn.close()

def select_by_name(movie_name):
    query='select * from movies where movie_name = ?'
    conn=sqlite3.connect(db_name)
    cursor=conn.cursor()
    res=cursor.execute(query,(movie_name,)).fetchall()
    conn.close()
    return res

def update_record_by_name(name,imdb):
    query='update movies set imdb_rate = ? where movie_name = ?'
    conn=sqlite3.connect(db_name)
    cursor=conn.cursor()
    cursor.execute(query,(imdb,name))
    conn.commit()
    conn.close()

def delete_record_by_name(name):
    query='delete from movies where movie_name= ?'
    conn=sqlite3.connect(db_name)
    cursor=conn.cursor()
    cursor.execute(query,(name,))
    conn.commit()
    conn.close()