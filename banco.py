import oracledb

conn = oracledb.connect(user="rm567593" , password="230505" , dsn="oracle.fiap.com.br/orcl")

sql_create_table = """
CREATE TABLE musica(
    id_musica   NUMBER  GENERATED ALWAYS AS IDENTIFY PRIMARY KEY,
    titulo  VARCHAR2(200)   NOT NULL,
    artista VARCHAR2(200)   NOT NULL,
    duracao NUMBER(6)    NOT NULL,
    plays_musica    NUMBER(12)  NOT NULL,
    data_lancamento DATE    NOT NULL
    );
"""

def inclui(obj: dict):

    cur = conn.cursor()

    slq = """
        INSERT INTO musica (titulo, artista , duracao, plays_musica, data_lancamento)
        VALUES (:titulo, :artista, :duracao, :plays_musicas, TO_DATE(:data_lancamento, 'DD-MM-YYYY')
    """
    cur.execute(slq, obj)
    cur.commit()
    print(f"A musica '{obj['titulo']}' foi inserida com sucesso!")

    cur.close()
    conn.close()

def altera(obj: dict):
    
    cur = conn.cursor()

    sql = """
        UPDATE musica
        SET titulo  = :titulo
            artista = :artista
            duracao = :duracao
            plays_musica = :plays_musica
            data_lancamento = TO_DATE(:data_lancamento, 'DD-MM-YYYY')  
    """
    cur.execute(sql, obj)
    cur.commit()
    print(f"A musica id={obj['id_musica']} foi alterada com sucesso!")

    cur.close()
    conn.close()

def recupera_campo_texto(text) -> list:
    cor = conn.cursor()

    sql = """


    """