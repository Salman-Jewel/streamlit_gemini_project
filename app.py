import streamlit as st
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image

st.title("Note summary and quiz generator")
st.markdown("Upload upto 3 images to generate note summary and quizees")
st.divider()

with st.sidebar:
    st.header("Controls")

    #images part
    images = st.file_uploader(
        "Upload the photos of your note",
        type=['jpg','jpeg','png'],
        accept_multiple_files=True
    )
    if images:
        if len(images)>3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Your uploaded images")
            col = st.columns(len(images))
            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)
    

    #difficulty
    selected_option = st.selectbox(
        "Enter the dificulty of your quiz",
        ("Easy","Medium","Hard"),
        index=None
    )

    pressed = st.button("Click the button to initiate AI",type="primary")


if pressed:
    if not images:
        st.error("You must upload minimum 1 images")
    if not selected_option:
        st.error("You must select a difficulty")
    
    if images and selected_option:
        pil_images = [] 
        #PIL image making
        for img in images:
            pil_img = Image.open(img)
            pil_images.append(pil_img)

        #note
        with st.container(border=True):
            st.subheader("Your Note")

            with st.spinner("AI is writing note for you...."):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)

        #audio transcipt
        with st.container(border=True):
            st.subheader("Audio Transcription")
            with st.spinner("AI is making audio for your note.."):

                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("-","")
                generated_notes = generated_notes.replace("","")


                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)
        

        #quiz
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_option}) difficulity")
            with st.spinner("Quizes are genareting based on given images.."):

                quizzes = quiz_generator(pil_images,selected_option)

                st.markdown(quizzes)