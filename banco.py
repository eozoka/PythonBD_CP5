# Cauã Rocha do Amaral RM567593 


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
        SELECT id_musica, titulo, artista, duracao, plays_musica, TO_CHAR(data_lancamento, 'DD-MM-YYYY')
        FROM musica
        WHERE titulo LIKE :text OR artista LIKE :text
    """
    cor.execute(sql, {'text': f'%{text}%'})
    resultado = cor.fetchall()

    cor.close()
    conn.close()

    return resultado

def recupera_campo_data(data) -> list:
    cor = conn.cursor()

    sql = """
        SELECT id_musica, titulo, artista, duracao, plays_musica, TO_CHAR(data_lancamento, 'DD-MM-YYYY')
        FROM musica
        WHERE data_lancamento = TO_DATE(:data, 'DD-MM-YYYY')
    """
    cor.execute(sql, {'data': data})
    resultado = cor.fetchall()

    cor.close()
    conn.close()

    return resultado


def inclui_campo_numerico(numero) -> list:
    cor = conn.cursor()

    sql = """
        SELECT id_musica, titulo, artista, duracao, plays_musica, TO_CHAR(data_lancamento, 'DD-MM-YYYY')
        FROM musica
        WHERE duracao = :numero 
    """
    cor.execute(sql, {'numero': numero})
    excluidos = cor.fetchall()

    slq_delete = "DELETE FROM musica WHERE duracao = :numero"
    cor.execute(slq_delete, {'numero': numero})
    cor.commit()
    print(f"{len(excluidos)} musicas com duração {numero} segundos foram excluídas!")


    cor.close()
    conn.close()

    return excluidos


if __name__ == "__main__": 

    #incluir alguma musica
    inclui({
        "titulo": "Thriller",
        "artista": "Michael Jackson",
        "duracao": 357, 
        "plays_musicas": 100000000,
        "data_lancamento": "25-10-1982"
    })

    inclui({
        "titulo": "Flashing Lights",
        "artista": "Kanye West",
        "duracao": 300,
        "plays_musicas": 50000000,
        "data_lancamento": "04-11-2007"
    })

    inclui({
        "titulo": "Feel Good Inc.",
        "artista": "Gorillaz",
        "duracao": 220, 
        "plays_musicas": 75000000,
        "data_lancamento": "09-05-2005"
    })

    inclui({
        "titulo": "See You Again",
        "artista": "Tyler, The Creator",
        "duracao": 240, 
        "plays_musicas": 60000000,
        "data_lancamento": "17-08-2017"
    })

    #alterar alguma musica
    altera({
        "id_musica": 1,
        "titulo": "Thriller (Remastered)",
        "artista": "Michael Jackson",
        "duracao": 360, 
        "plays_musicas": 120000000,
        "data_lancamento": "25-10-1982"
    })

    #recuperar por campo texto(buscar por titulo ou artista)

    print(recupera_campo_texto("Michael"))

    #recuperar por campo data (buscar por data de lançamento)

    print(recupera_campo_data("04-11-2007"))

    #recuperar por campo numerico (buscar por duração)

    print(inclui_campo_numerico(240))