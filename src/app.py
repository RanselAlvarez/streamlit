import streamlit as st
import requests
import time

def preguntar_coder(prompt):
    url = "http://localhost:11434/api/generate"
    
    payload = {
        "model": "qwen2.5-coder:1.5b",
        "prompt": prompt,
        "stream": False
    }
    
    try:
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()  # Lanza error si HTTP != 200
        data = response.json()
        return data["response"]  # ← La respuesta útil está aquí
    except requests.exceptions.Timeout:
        return "⏱️ Timeout: Ollama tardó más de 30s"
    except requests.exceptions.ConnectionError:
        return "🔌 Error: ¿Está Ollama corriendo? (localhost:11434)"
    except Exception as e:
        return f"❌ Error inesperado: {type(e).__name__} - {e}"
    
if __name__ == "__main__":
    respuesta = None
    st.title("Chatbot con Qwen 2.5")
    st.subheader("Pregunta a la inteligencia artificial")
    pregunta_usuario = st.text_area("Escribe tu pregunta aquí", height=100)
    
    
    if st.button("Consultar"):
        if not pregunta_usuario.strip():
            st.warning("⚠️ Escribe una pregunta primero")
        else:
            with st.spinner("🤖 Pensando..."):
                respuesta = preguntar_coder(pregunta_usuario)
                st.text(respuesta)
    
    
    
    