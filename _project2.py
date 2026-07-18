import streamlit as st
st.set_page_config(page_title="geeta clg  information chatbot") 
st.title("geeta college information chatbot")
st.write("ask me any about geeta college")
user_input=st.text_input("enter your question : ")
def chatbot_response(question):
    question = question.lower()
    if "courses" in question:
        return'''
    we offers the following courses:
    -B.com
    -BCA
    -BBA
    -MBA
    -BA'''
    elif "Fees" in question:
        return'''
    B.com: 30000
    BCA: 40000
    BBA: 50000
    MBA: 60000
    BA: 20000 '''
    elif "timing" in question or "college timing" in question:
        return "Geeta college timing is from 9:00 AM to 2:30 PM."
    elif "admission" in question:
        return"Admission are open fro May to August every year."
    elif "libaray timing " in question:
        return"libaray timing is from 10:00 AM to 1:00 PM."
    elif "hostel" in question:
        return"Seprate hostel facilities are available for boys and girls."
    elif "contact" in question:
        return"You can contact Geeta College at +91-0123456789."
    elif "placement" in question:
        return"our placement cell provides intership and placement opportunities."
    elif "hello or hey" in question:
        return"hello welcome to Geeta College! how can i help you today?."
    else:
        return "sorry i dont have information about that!"
if st.button("Ask"):
    if user_input:
        response=chatbot_response(user_input)
        st.success(response)

        print("hello")
def f1():
    print("hello")
    f1()
    f1()