import streamlit as st

# white - #FFFFFF
# black - #000000
# light blue - #ADD8E6
# sky blue -  #87CEEB
# light gray - #F5F5F5
# Dark gray - #A9A9A9/ #696969/ #666666/ #222222/ #36454F
# light green - #90EE90
# beige - #F5F5DC
# lavender - #E6E6FA
# pink - #FFC0CB
# Gold - #FFD700

st.markdown("<h1 style='color:#FFD700; font-size:30px; font-family:Poppins; text-align:center; background-color:black; font-weight:bold;'>THORISO ELEGANT</h1>", unsafe_allow_html=True)

st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)

st.image("streamlit/images/Perfume.png",
         caption="Luxury Fragrances",  use_container_width=True)

st.markdown("<div style='height:40px;'></div>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(
        "<style>.stButton>button{background-color:none;border:none;color:black;font-size:15px;font-weight:500;text-align:left;font-family:Montserrat;}.stButton>button:hover{background-color:none;color:black}</style>", unsafe_allow_html=True)

    if "show_about" not in st.session_state:
        st.session_state.show_about = False

    # Button
    if st.button("About Us"):
        st.session_state.show_about = not st.session_state.show_about

    # Show contacts when open
    if st.session_state.show_about:
        st.markdown("<p style='color:#000000; font-size:10px; font-weight:500; text-align:center;padding:0px 20px; margin-top:-20px'>Founder Thoriso Makaleng...</p>", unsafe_allow_html=True)

    # if st.button("About Us"):
      #  st.write("Founder Thoriso Makaleng...")

   # st.markdown("<h1 style='font-size:10px; text-align:left; font-family:Montserrat; font-weight:500;'>About Us</h1>",
   #            unsafe_allow_html=True)

with col2:
    # st.markdown("<h1 style='color:#36454F; font-size:15px; font-family:Montserrat; text-align:center; font-weight:500;'>Client Services</h1>", unsafe_allow_html=True)

    st.markdown(
        "<style>.stButton>button{background-color:none;border:none;color:#A9A9A9;font-size:15px;font-weight:500; padding:10px 55px;margin-top:-55px; text-align:center}.stButton>button:hover{background-color:#F5F5F5;color:black}</style>", unsafe_allow_html=True)

    if "show_contacts" not in st.session_state:
        st.session_state.show_contacts = False

    # Button
    if st.button("Contacts "):
        st.session_state.show_contacts = not st.session_state.show_contacts

    # Show contacts when open
    if st.session_state.show_contacts:
        st.markdown("<p style='color:#000000; font-size:10px; font-weight:500; text-align:center;padding:0px 20px; margin-top:-20px'>📞 Call: +27 67 803 7907<br>💬 WhatsApp: +27 68 111 8347<br>✉️ Email: thorisomakaleng65@gmail.com</p>", unsafe_allow_html=True)


with col3:

    st.markdown(
        "<style>.stButton>button{background-color:none;border:none;color:black;font-size:15px;font-weight:500;text-align:left;font-family:Montserrat;}.stButton>button:hover{background-color:none;color:black}</style>", unsafe_allow_html=True)

    if "show_address" not in st.session_state:
        st.session_state.show_address = False

    # Button
    if st.button("Address"):
        st.session_state.show_address = not st.session_state.show_address

    # Show contacts when open
    if st.session_state.show_address:
        st.markdown("<p style='color:#000000; font-size:10px; font-weight:500; text-align:center;padding:0px 20px; margin-top:-20px'>10425 Tshepong Street,<br> Kudube Unit 10,<br> Temba 0407, South Africa</p>", unsafe_allow_html=True)

    # if st.button("Address"):
      #  st.write("10425 Tshepong Street, Kudube Unit 10, Temba, 0407, South Africa")

    # st.markdown("<h1 style='font-size:15px; text-align:right;font-family:Montserrat; font-weight:500'>Address</h1>",
      #          unsafe_allow_html=True)
