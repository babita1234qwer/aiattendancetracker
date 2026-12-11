import streamlit as st


def style_background_home():

    st.markdown("""
                <style>
                
                .stApp {
                background:#5B65F2   !important;}

                .stApp div[data-testid="stColumn"]{
                  background-color:#E0E3FF !important;
                  color:black !important;
                  padding:1.5rem !important;
                  border-radius:5rem !important;}
                </style>
                """, unsafe_allow_html=True)
    
def style_background_dashboard():
    st.markdown("""
                <style>
                    .stApp {
                background:#E0E3FF  !important;}
                </style>
                """, unsafe_allow_html=True
                )








def style_base_layout():
    # asdasd
    st.markdown("""
                <style>
                
                @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
                @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');


                /* Hide Top Bar  of streamlit*/


                #MainMenu,footer,header{
                    visibility:hidden;}
                .block-container{
                    padding-top:1.5rem !important;}
                h1{
                    font-family:"Climate Crisis", sans-serif !important;
                    font-size: 3.5rem !important;
                    line-height: 1.1 !important;
                    margin-bottom: 0rem !important;
                
                    
                 }  
              h2{
                    font-family:"Climate Crisis", sans-serif !important;
                    font-size: 2rem !important;
                    line-height: 0.9 !important;
                    margin-bottom: 0rem !important;
                    color:black !important;
                                       
                } 
                h3,h4,p{
                font-family:"Outfit", sans-serif !important;
                color:black !important;} 
               div[data-testid="stDialog"] {
               background-color: white !important;
               color:white !important;
                 }

            

            input[type="text"], input[type="password"] {
             background-color: black !important;
             color: white !important;
             border-radius: 10px !important;
             padding: 10px !important;
           }

              /* Placeholder text */
              div[data-testid="stTextInput"] input::placeholder {
              color: #bbb !important;
             }

             /* Remove weird white outer box */
             div[data-testid="stTextInput"] > div {
             background: transparent !important;
              }


                button{
                    border-radius:1.5rem !important;
                    background:#5B65F2 !important;
                    color:white !important;
                    padding:10px 20px !important;
                    border:none !important;
                    transition:transform 0.25s ease-in-out !important;}    
                button[kind="secondary"]{
                    border-radius:1.5rem !important;
                    background:#EB459E !important;
                    color:white !important;
                    padding:10px 20px !important;
                    border:none !important;
                    transition:transform 0.25s ease-in-out !important;}            
                button[kind="tertiary"]{
                    border-radius:1.5rem !important;
                    background:black !important;
                    color:white !important;
                    padding:10px 20px !important;
                    border:none !important;
                    transition:transform 0.25s ease-in-out !important;}            
                button:hover{
                    transform:scale(1.05) ;
                }
                

                /* IMPORTANT: button text is inside p tag */
                 div.stButton > button p {
                color: white !important;
              margin: 0 !important;
                }

              /* fallback for spans (new Streamlit versions) */
             div.stButton > button span {
               color: white !important;
             }

              div.stButton > button:hover {
            transform: scale(1.05);
            }


                
                </style>
                """, unsafe_allow_html=True)