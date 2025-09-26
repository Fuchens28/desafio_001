import streamlit as st
from services.blob_service import upload_to_blob

def configure_interface():
    st.titele("Upload de arquivos DIO - Desafio 1 - Azure - Fake Docs")
    uploaded_file = st.file_uploader("Escolha um arquivo", type=["pdf", "png", "jpg", "jpeg"])

    if uploaded_file is not None:
        fileName = uploaded_file.name
        # Enviar para o blob strorage
        blob_url = upload_to_blob(uploaded_file, fileName)
        if blob_url:
            st.success(f"Arquivo enviado com sucesso! URL: {blob_url}")
            credit_card_info = "" #Chamar a função que extrai as informações do cartão
            show_image_and_validate(blob_url, credit_card_info)

        else:
            st.error("Erro ao enviar o arquivo.")

def show_image_and_validate(blob_url, credit_card_info):
    st.image(blob_url, caption="Imagem enviada",use_column_width=True)
    st.write("Informações extraídas do cartão:")
    if credit_card_info and credit_card_info["card_name"]:
        st.write(f"Nome do Titular: {credit_card_info['card_name']}")
        st.write(f"Número do Cartão: {credit_card_info['card_number']}")
        st.write(f"Data de Validade: {credit_card_info['expiry_date']}")
        st.write(f"Bandeira do Cartão: {credit_card_info['card_brand']}")
        st.write(f"Validação do Cartão: {'Válido' if credit_card_info['is_valid'] else 'Inválido'}")


if __name__ == "__main__":
    configure_interface()

