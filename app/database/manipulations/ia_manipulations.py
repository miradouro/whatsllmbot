from ..models import *
from ..connection import init_db

def filter_ia(phone:str) -> IA:
    db = init_db()

    if not db:
        raise Exception("Database connection failed... deu ruim")

    try:
        ia = db.query(IA).filter(IA.phone_number==phone).first()
        if not ia:
            print(f"nenhuma IA cadastrada com esse numero de tlefone {phone}")
            return None

        """Adicionar as Fks"""
        ia.ia_config
        ia.active_prompt

        print(f"Ia localizada: {ia.name} - {ia.phone_number}")

        return ia



    except Exception as ex:
        print(f"Error: {ex}")

    finally:
        if db:
            db.close()

    return None




