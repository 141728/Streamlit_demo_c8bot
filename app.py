import streamlit as st
from api_calling import note_generator, audio_generator, clean_text, quiz_generator
from PIL import Image

st.title("Note summary & Quiz Generator")
st.markdown("Upload upto 3 images to generate note summary and quiz")
st.divider()

with st.sidebar:
    st.header("Controls")
    #images

    images = st.file_uploader(
        "Upload the images of note",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True
    )
    pil_images = []


    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)


    if images:
        if len(images) > 3:
            st.error("Upload maximum 3 images")
        else:
            col = st.columns(len(images))

            st.subheader("Your images")
            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)

    #difficulty
    selected_op = st.selectbox(
        "Enter the difficulty of your quiz",
        ["Easy", "Medium", "Hard"],
        index=None
    )


    pressed = st.button("Click the button to initiate AI", type="primary")


if pressed:
    
    if not images:
        st.error("YOu must upload 1 image")

    if not selected_op:
        st.error("You must select a difficulty")

    if images and selected_op:

        #note
        with st.container(border=True):

            st.subheader("Your note")
            #will be replaced


            with st.spinner("AI is writing note"):

                generated_note = note_generator(pil_images)
                st.markdown(generated_note)


        #audio
        with st.container(border=True):

            st.subheader("Audio Transcription")
            #will be replaced

            with st.spinner("AI is creating audio"):

                cleaned_text = clean_text(generated_note)
                audio_trans = audio_generator(cleaned_text)
                st.audio(audio_trans, format="audio/mp3")


        #quiz
        with st.container(border=True):

            st.subheader(f"Quiz ({selected_op})")
            
            #will be replaced
            with st.spinner("Wait for quiz"):

                quizes = quiz_generator(pil_images, selected_op)
                st.markdown(quizes)

