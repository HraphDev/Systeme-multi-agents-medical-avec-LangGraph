import streamlit as st
import requests
import time

API_URL = "http://localhost:8000"

st.set_page_config(page_title="Medical Consultation", layout="centered")

st.markdown("""
<div style="text-align: center; margin-bottom: 20px; border-bottom: 2px solid #f0f0f0; padding-bottom: 10px;">
    <h3 style="margin-bottom: 0; color: #7f8c8d;"> Projet : Système multi-agents médical avec LangGraph</h3>
    <p style="margin: 5px 0 0 0; font-size: 0.9em; color: #7f8c8d;"> <strong>BOUHIA Achraf</strong>  &nbsp; |&nbsp;
        Encadré par <strong>Pr. Khalid El Amraoui</strong> &nbsp;&nbsp;
    </p>
</div>
""", unsafe_allow_html=True)

st.title("Clinical Orientation System")
st.caption("Ce système ne remplace pas une consultation médicale.")

if "thread_id" not in st.session_state:
    st.session_state.thread_id = None

def safe_api_call(method, url, **kwargs):
    try:
        resp = requests.request(method, url, **kwargs)
        if resp.status_code != 200:
            st.error(f"Erreur {resp.status_code} : {resp.text}")
            return None
        return resp.json()
    except requests.exceptions.JSONDecodeError:
        st.error(f"Réponse non JSON. Réponse brute : {resp.text[:200]}")
        return None
    except Exception as e:
        st.error(f"Erreur de connexion : {e}")
        return None

if st.session_state.thread_id is None:
    with st.form("initial_form"):
        patient_info = st.text_area("Décrivez l'état et les symptômes du patient :")
        submitted = st.form_submit_button("Démarrer la consultation")
        if submitted:
            if not patient_info.strip():
                st.warning("Veuillez décrire les symptômes.")
            else:
                data = safe_api_call("POST", f"{API_URL}/sessions/start", json={"patient_info": patient_info})
                if data:
                    st.session_state.thread_id = data["thread_id"]
                    st.rerun()

else:
    try:
        resp = requests.get(f"{API_URL}/consultation/{st.session_state.thread_id}/report")
        if resp.status_code == 200:
            data = resp.json()
            if data.get("report"):
                st.success("✅ Consultation terminée !")
                st.subheader("Rapport final")
                st.markdown(data["report"])
                if st.button("Nouvelle consultation"):
                    for key in list(st.session_state.keys()):
                        del st.session_state[key]
                    st.rerun()
                st.stop()  
    except:
        pass  

    pending_data = safe_api_call("GET", f"{API_URL}/consultation/{st.session_state.thread_id}/pending")
    if pending_data is None:
        st.stop()

    interrupt_value = pending_data.get("pending")
    if interrupt_value is None:
        st.info("Aucune interruption en attente. Le système est peut-être en cours de traitement...")
        time.sleep(1)
        st.rerun()
    else:
        if interrupt_value.startswith("PATIENT_QUESTION:"):
            question = interrupt_value.replace("PATIENT_QUESTION:", "").strip()
            st.subheader("❓ Question du diagnostic agent")
            st.write(question)
            with st.form(key=f"patient_form_{st.session_state.thread_id}"):
                user_input = st.text_area("Votre réponse :")
                submitted = st.form_submit_button("Envoyer la réponse")
                if submitted:
                    if user_input.strip():
                        resume_resp = requests.post(
                            f"{API_URL}/consultation/resume",
                            json={"thread_id": st.session_state.thread_id, "user_response": user_input}
                        )
                        if resume_resp.status_code == 200:
                            st.rerun()
                        else:
                            st.error(f"Erreur lors de l'envoi : {resume_resp.status_code}")
                    else:
                        st.warning("Veuillez saisir une réponse.")

        elif interrupt_value.startswith("PHYSICIAN_REVIEW:"):
            st.subheader("👨‍⚕️ Revue du médecin traitant")
            info = interrupt_value.replace("PHYSICIAN_REVIEW:", "").strip()
            st.info(info)
            with st.form(key=f"physician_form_{st.session_state.thread_id}"):
                treatment = st.text_area("Traitement ou conduite à tenir :")
                submitted = st.form_submit_button("Valider le traitement")
                if submitted:
                    if treatment.strip():
                        resume_resp = requests.post(
                            f"{API_URL}/consultation/resume",
                            json={"thread_id": st.session_state.thread_id, "user_response": treatment}
                        )
                        if resume_resp.status_code == 200:
                            st.rerun()
                        else:
                            st.error(f"Erreur lors de l'envoi : {resume_resp.status_code}")
                    else:
                        st.warning("Veuillez saisir un traitement.")

        else:
            st.warning("Interruption inconnue. Veuillez entrer une réponse :")
            with st.form(key=f"fallback_form_{st.session_state.thread_id}"):
                user_input = st.text_area("Réponse :")
                submitted = st.form_submit_button("Envoyer")
                if submitted and user_input.strip():
                    resume_resp = requests.post(
                        f"{API_URL}/consultation/resume",
                        json={"thread_id": st.session_state.thread_id, "user_response": user_input}
                    )
                    if resume_resp.status_code == 200:
                        st.rerun()
                    else:
                        st.error(f"Erreur : {resume_resp.status_code}")
st.divider()
st.caption("© 2026 Achraf Bouhia - Tous droits réservés. Projet académique - Système multi-agents médical.")