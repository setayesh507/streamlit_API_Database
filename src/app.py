import streamlit as st
import app_db
import app_api

st.set_page_config(page_icon='STREAMLIT APP',layout='centered')
st.title('DATABASE/API/STREAMLIT PROJECT')

menu=st.sidebar.selectbox('CHOSE YOUR OPTION', ('CALL API' , 'SELECT ALL' , 'SELECT BY ID', 'INSERT RECORD' , 'DELETE BY ID','UPDATE BY ID','SELECT BY NAME','UPDATE BY NAME','DELETE BY NAME'))

match menu:
    case 'SELECT ALL':
        st.title('SELECT ALL RECORD')
        result=app_db.select_all_records()
        for item in result:
            st.write(item[0:-1])
    
    case 'SELECT BY ID':
        st.title('SELECT BY ID')
        idd=app_db.select_all_records()
        movie_id=st.selectbox('ID',(i[0] for i in idd))
        result=app_db.select_one_record_by_id(movie_id)
        if st.button('show'):
            if result ==None:
                st.error('NOT FOUND')
            else:
                if result[-1]=='a':
                    st.warning('DONT HAVE PHOTO')
                else:
                    st.image(result[-1])
                st.write(result[1:-1])

    case 'CALL API':
        st.title('CALL API')
        movie_id_api=st.number_input('id : ',step=1)
        c1,c2=st.columns(2)
        result=app_api.get_movie_info_by_id(movie_id_api)
        if result!='error':
            c1.image(result[-1],width=300)
            c2.text(f'MOVIE_NAME : {result[0]} \nYEAR : {result[1]} \nCOUNTRY : {result[2]} \nIMDB_RATE : {result[3]}')
            if c2.button('Add to db'):
                app_db.insert_record(result[0],result[2],result[1],result[3],result[-1])
                st.success('added successful')
        else:
            st.error('OUT OF RANGE')

    case 'INSERT RECORD':
        st.title('INSERT RECORD')
        movie_name=st.text_input('movie name')
        country=st.text_input('COUNTRY')
        year=st.number_input('year',min_value=1975,max_value=2026)
        imdb_rate=st.number_input('IMDB : ')
        if st.button('insert record'):
            app_db.insert_record(movie_name,country,year,imdb_rate)
            st.success('added successful')
    
    case 'DELETE BY ID':
        st.title('DELETE BY ID')
        idd=app_db.select_all_records()
        movie_id=st.selectbox('ID',(i[0] for i in idd))
        result=app_db.select_one_record_by_id(movie_id)
        if st.button('delete'):
            if result!=None:
                app_db.delete_record_by_id(movie_id)
                st.success('deleted')
            else:
                st.error('not found')

    case 'UPDATE BY ID':
        st.title('UPDATE BY ID')
        idd=app_db.select_all_records()
        update_id=st.selectbox('ID',(i[0] for i in idd))
        imdb_rate=st.number_input('imdb')
        result=app_db.select_one_record_by_id(update_id)
        if st.button('update'):
            if result!=None:
                app_db.update_record_by_id(update_id,imdb_rate)
                st.success('updated')
            else:
                st.error('not found')
    case 'SELECT BY NAME':
        st.title('Select_By_Name')
        names=app_db.select_all_records()
        ch=st.selectbox('NAMES', (i[1] for i in names))
        result=app_db.select_by_name(ch)
        if result[-1]=='a':
            st.warning('NOT PHOTO')
        else:
            st.image(result[0][-1])
            st.write(result[0][1:-1])
    case 'UPDATE BY NAME':
        st.title('UPDATE BY NAME')
        names=app_db.select_all_records()
        ch=st.selectbox('NAMES', (i[1] for i in names))
        imdb=st.number_input('IMDB')
        if st.button('update'):
            app_db.update_record_by_name(ch,imdb)
            st.success('updated successful')
    case 'DELETE BY NAME':
        st.title('DELETE BY NAME')
        names=app_db.select_all_records()
        ch=st.selectbox('NAMES', (i[1] for i in names))
        if st.button('DELETE'):
            app_db.delete_record_by_name(ch)
            st.success('DELETED successful')