import os
import streamlit as st
from azure.storage.blob import BlobServiceClient
from ULtils.Config import Config

def upload_to_blob(file, filename):
    try:
        blob_service_client = BlobServiceClient.from_connection_string(Config.AZURE_STORAGE_CONNECTION_STRING)
        blob_client = blob_service_client.get_blob_client(container=Config.CONTAINER_NAME, blob=filename)
        blob_client.upload_blob(file, overwrite=True)
        blob_url = f"{blob_client.url}"
        return blob_url
    except Exception as e:
        st.error(f"Erro ao enviar o arquivo para o Blob Storage: {e}")
        return None
