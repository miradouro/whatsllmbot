import random
import time

from app.database.manipulations import ia_manipulations, lead_manipulations
from app.service.queue_manager import get_phone_lock

def process_webhook_data(data:dict):
    """
    função para processar todos os dados do webhook

    """

    try:
        """print(data)"""
        """Coletar infos basicas"""
        ia_phone = data["sender"].split("@")[0]
        ia_name = data["instance"]

        """Pesquisar em noso database qual ia direcionar"""

        ia_infos = ia_manipulations.filter_ia(ia_phone)
        if not ia_infos:
            raise(Exception("Ia não localizada com esse telefone em nosso db"))

        if ia_infos.status != True:
            raise(Exception(f"{ia_infos.nome} esta desativada, interceptando mensagem"))

        """Extraindo conteudo da mensagem"""
        mesage_id = data["data"]["key"]["id"]
        mesage_type = data["data"]["messageType"]
        mesage_content = processar_mensagem(data, ia_name, mesage_id, mesage_type, ia_infos)

        if not mesage_content:
            raise(Exception(f"Tipo de mensagem não foi possivel processar: {mesage_type}"))

        # extraindo informações do lead
        lead_name = data["data"]["pushName"]
        lead_phone = data["data"]["key"]["remoteJid"].split("@")[0]

        lock = get_phone_lock(lead_phone)

        with lock:
            message_atual_lead = {
                "role":"user",
                "name":lead_name,
                "content":mesage_content,
            }
            lead_db = lead_manipulations.filter_lead(lead_phone, message_atual_lead)
            if not lead_db:
                lead_db = lead_manipulations.new_lead(ia_infos.id, lead_name, lead_phone, [message_atual_lead])







    except Exception as ex:
        print(f"ERROR IN PROGRESS: {ex}")

def processar_mensagem(data:dict, instance:str, message_id:str, message_type:str, ia_infos:object) -> str:
    if message_type == "conversation":
        return data["data"]["message"]["conversation"]

    elif message_type == "extendedTextMessage":
        return data["data"]["message"]["extendedTextMessage"]["text"]

    elif message_type == "imageMessage":
        print("Imagem detectada!")
        # return processar_imagem(instance, message_id, ia_infos)
        return "mensagem de imagem"

    elif message_type == "audioMessage":
        print("Áudio identificado!")
        # return processar_audio(instance, message_id, ia_infos)
        return "mensagem de audio"

    elif message_type == "documentWithCaptionMessage":
        print("Documento identificado!")
        type_file = \
        data.get("data").get("message").get("documentWithCaptionMessage").get("message").get("documentMessage").get(
            "mimetype").split("/")[1]
        # return processar_documento(instance, message_id, type_file, ia_infos), type_file
        return "mensagem de documento"
    else:
        print(f"Tipo de mensagem não identificada: {message_type} retornando...")
        return ""
