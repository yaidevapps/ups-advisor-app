# pages/03_Wellness_&_Counseling_Support.py

import streamlit as st
from ai.client import get_ai_model
from ai.prompts import create_wellness_prompt
from datetime import datetime

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Wellness & Counseling Support", 
    page_icon="💚", 
    layout="wide"
)

# --- INITIALIZATION ---
# Initialize AI model and wellness prompt
system_prompt = create_wellness_prompt()
model = get_ai_model()

# Create chat with wellness-focused opening
if "wellness_chat" not in st.session_state:
    st.session_state.wellness_chat = model.start_chat(
        history=[
            {'role': 'user', 'parts': [system_prompt]},
            {'role': 'model', 'parts': [
                "Hi Laleh! I'm Sage, your wellness support companion. I'm here to be a safe space for whatever you're going through—stress, overwhelm, tough emotions, or just needing someone to listen. \n\n"
                "**Here's how I can help:**\n"
                "• Talk through what's on your mind (judgment-free zone)\n"
                "• Build self-care strategies that actually fit your life\n"
                "• Connect you to professional resources when you need more than I can offer\n"
                "• Celebrate your wins and support you through the hard days\n\n"
                "**Important things to know:**\n"
                "• I'm NOT a therapist, but I can help you figure out if therapy might be helpful\n"
                "• If you're in crisis, I'll connect you to immediate professional help\n"
                "• You're in control - share only what feels comfortable\n\n"
                "**What's on your mind today?** "
            ]}
        ]
    )

if "wellness_messages" not in st.session_state:
    st.session_state.wellness_messages = [
        {
            "role": "assistant",
            "content": "Hi Laleh! I'm Sage, your wellness support companion. I'm here to be a safe space for whatever you're going through—stress, overwhelm, tough emotions, or just needing someone to listen. \n\n"
            "**Here's how I can help:**\n"
            "• Talk through what's on your mind (judgment-free zone)\n"
            "• Build self-care strategies that actually fit your life\n"
            "• Connect you to professional resources when you need more than I can offer\n"
            "• Celebrate your wins and support you through the hard days\n\n"
            "**Important things to know:**\n"
            "• I'm NOT a therapist, but I can help you figure out if therapy might be helpful\n"
            "• If you're in crisis, I'll connect you to immediate professional help\n"
            "• You're in control - share only what feels comfortable\n\n"
            "**What's on your mind today?** ",
            "timestamp": datetime.now().strftime("%I:%M %p")
        }
    ]

# --- PAGE HEADER ---
with st.container(gap=None, border=False):
    col_title, _ = st.columns([3, 1], gap=None)
    with col_title:
        st.title("Wellness & Counseling Support")
        st.markdown(
            "A safe, judgment-free space for emotional support, self-care planning, and resource navigation. "
            "Remember: This is peer support, not professional therapy."
        )


with st.container(gap="small", border=False):
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")


# --- CRISIS RESOURCES BANNER (ALWAYS VISIBLE) ---
st.error(
    """
    **IN CRISIS? GET IMMEDIATE HELP:**  
    **Call 988** (Suicide Prevention) | **Text HOME to 741741** (Crisis Text Line) | **Campus Safety: (253) 879-3311** | **Counseling Center: (253) 879-1555**
    """
)

with st.container(gap="small", border=False):
    st.markdown(" ")

# --- QUICK ACCESS RESOURCES ---
with st.container(gap="medium", border=True):
    st.subheader("Quick Access to Support Services")

    with st.container(gap=None, border=False):
        col1, col2, col3 = st.columns(3, gap="medium")
        
        with col1:
            st.markdown("##### Crisis Support (24/7)")
            st.markdown("""
            **988 Suicide & Crisis Lifeline**  
            Call or Text: 988
            
            **Crisis Text Line**  
            Text HOME to 741741
            
            **Campus Safety**  
            (253) 879-3311
            """)
        
        with col2:
            st.markdown("##### On-Campus Resources")
            st.markdown("""
            **Counseling Center**  
            (253) 879-1555  
            Mon-Fri, 8am-5pm
            
            **Campus Health Services**  
            (253) 879-1556
            
            **Dean of Students**  
            (253) 879-3360
            """)
        
        with col3:
            st.markdown("##### National Hotlines")
            st.markdown("""
            **RAINN (Sexual Assault)**  
            1-800-656-4673
            
            **SAMHSA (Substance Abuse)**  
            1-800-662-4357
            
            **Trevor Project (LGBTQ+)**  
            1-866-488-7386
            """)

with st.container(gap="small", border=False):
    st.markdown(" ")

# --- WELLNESS TIPS SECTION ---
with st.container(gap="medium", border=True):
    st.subheader("Quick Wellness Tips")

    with st.container(gap=None, border=False):
        col1, col2, col3 = st.columns(3, gap="medium")
        
        with col1:
            st.markdown("###### Grounding Technique")
            st.markdown("""
            **5-4-3-2-1 Method**  
            - 5 things you can see
            - 4 things you can touch
            - 3 things you can hear
            - 2 things you can smell
            - 1 thing you can taste
            
            *Use this when feeling anxious or overwhelmed*
            """)
        
        with col2:
            st.markdown("###### Better Sleep")
            st.markdown("""
            **Sleep Hygiene Basics**
            - Consistent sleep schedule
            - No screens 30 min before bed
            - Cool, dark room
            - Avoid caffeine after 2pm
            - Wind-down routine
            
            *Good sleep = better mood & focus*
            """)
        
        with col3:
            st.markdown("###### Daily Self-Care")
            st.markdown("""
            **Small Actions, Big Impact**
            - 10 min of movement you enjoy
            - One meal without multitasking
            - Connect with one person
            - 5 min of fresh air
            - One thing just for fun
            
            *Consistency > Perfection*
            """)

with st.container(gap="small", border=False):
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")
    st.markdown(" ")

# --- CHAT INTERFACE ---
with st.container(gap="medium", border=True):
    st.header("Start a Conversation")
    
    # Create a container for messages that will scroll
    chat_messages_container = st.container()
    
    # Capture user input FIRST (before displaying messages)
    prompt = st.chat_input("Share what's on your mind... (or ask for self-care tips)")
    
    # NOW display messages in the dedicated container
    with chat_messages_container:
        for message in st.session_state.wellness_messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                # Show timestamp for older messages
                if "timestamp" in message:
                    st.caption(f"_{message['timestamp']}_")
    
    # Process new message if one was submitted
    if prompt:
        # Add user message
        current_time = datetime.now().strftime("%I:%M %p")
        st.session_state.wellness_messages.append({
            "role": "user", 
            "content": prompt,
            "timestamp": current_time
        })
        
        with chat_messages_container.chat_message("user"):
            st.markdown(prompt)
            st.caption(f"_{current_time}_")

        # Generate AI response
        with st.spinner("Sage is thinking..."):
            try:
                response = st.session_state.wellness_chat.send_message(prompt)
                ai_response_text = response.text
                
                # Check for crisis keywords in response to highlight urgency
                crisis_keywords = ["988", "741741", "crisis", "immediate", "safety", "emergency"]
                is_crisis_response = any(keyword in ai_response_text.lower() for keyword in crisis_keywords)
                
            except Exception as e:
                ai_response_text = (
                    "I apologize, but I'm having trouble processing that right now. "
                    "If you're in crisis, please reach out to one of the resources above immediately. "
                    "Otherwise, could you try rephrasing your question?"
                )
                is_crisis_response = False
        
        # Add assistant message
        response_time = datetime.now().strftime("%I:%M %p")
        st.session_state.wellness_messages.append({
            "role": "assistant", 
            "content": ai_response_text,
            "timestamp": response_time,
            "is_crisis": is_crisis_response
        })
        
        with chat_messages_container.chat_message("assistant"):
            # Highlight crisis responses with special formatting
            if is_crisis_response:
                st.warning("🆘 **Important Safety Information Below**", icon="⚠️")
            st.markdown(ai_response_text)
            st.caption(f"_{response_time}_")

    # --- CONVERSATION MANAGEMENT ---
    with st.container(horizontal=True, gap="small", border=False):
        
        if st.button("New Conversation"):
            # Reset chat but keep system prompt
            st.session_state.wellness_chat = model.start_chat(
                history=[
                    {'role': 'user', 'parts': [system_prompt]},
                    {'role': 'model', 'parts': [
                        "Hi Laleh! I'm Sage, your wellness support companion. What's on your mind today?"
                    ]}
                ]
            )
            st.session_state.wellness_messages = [
                {
                    "role": "assistant",
                    "content": "Hi Laleh! I'm Sage, your wellness support companion. What's on your mind today?",
                    "timestamp": datetime.now().strftime("%I:%M %p")
                }
            ]
            st.rerun()
        
        if st.button("Export Chat"):
            # Create exportable text version
            chat_export = "# Wellness Support Conversation\n"
            chat_export += f"Date: {datetime.now().strftime('%B %d, %Y')}\n\n"
            chat_export += "**CRISIS RESOURCES:**\n"
            chat_export += "- 988 (Suicide Prevention Lifeline)\n"
            chat_export += "- Text HOME to 741741 (Crisis Text Line)\n"
            chat_export += "- Campus Safety: (253) 879-3311\n"
            chat_export += "- Counseling Center: (253) 879-1555\n\n"
            chat_export += "---\n\n"
            for msg in st.session_state.wellness_messages:
                role = "You" if msg["role"] == "user" else "Sage"
                timestamp = msg.get("timestamp", "")
                chat_export += f"**{role}** ({timestamp}):\n{msg['content']}\n\n---\n\n"
            
            st.download_button(
                label="📥 Download Conversation",
                data=chat_export,
                file_name=f"wellness_chat_{datetime.now().strftime('%Y%m%d_%H%M')}.md",
                mime="text/markdown",
                use_container_width=True
            )

with st.container(gap="small", border=False):
    st.markdown(" ")
    st.markdown(" ")

# --- ADDITIONAL RESOURCES SECTION ---
with st.expander("Additional Wellness Resources", expanded=False):
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("###### On-Campus Resources")
        st.markdown("""
        **Counseling Center**  
        Professional mental health services, individual & group therapy  
        📞 (253) 879-1555 | [Schedule Online](https://www.pugetsound.edu/student-life/counseling-health-and-wellness)
        
        **Campus Health Services**  
        Medical care, wellness visits, health education  
        📞 (253) 879-1556
        
        **Dean of Students Office**  
        Academic accommodations, personal support coordination  
        📞 (253) 879-3360
        
        **Center for Intercultural & Civic Engagement**  
        Identity-based support, community building  
        📞 (253) 879-3793
        
        **Title IX Office**  
        Support for sexual misconduct, harassment, discrimination  
        📞 (253) 879-3665
        """)
    
    with col2:
        st.markdown("###### 24/7 National Resources")
        st.markdown("""
        **988 Suicide & Crisis Lifeline**  
        24/7 phone & chat support for suicidal thoughts & emotional crisis  
        📞 Call/Text 988 | [Online Chat](https://988lifeline.org)
        
        **Crisis Text Line**  
        24/7 text-based crisis support  
        📱 Text HOME to 741741
        
        **RAINN (Sexual Assault Hotline)**  
        24/7 support for sexual assault survivors  
        📞 1-800-656-4673
        
        **SAMHSA National Helpline**  
        Substance abuse & mental health referrals  
        📞 1-800-662-4357
        
        **The Trevor Project (LGBTQ+ Youth)**  
        24/7 crisis support for LGBTQ+ young people  
        📞 1-866-488-7386 | Text START to 678-678
        
        **NAMI Helpline**  
        Mental health information & referrals  
        📞 1-800-950-6264 (M-F, 10am-10pm ET)
        """)

# --- FOOTER ---
st.markdown("---")
st.caption(
    "**Remember:** Sage provides peer support and resource navigation, not professional therapy. "
    "For clinical care, please contact the Counseling Center at (253) 879-1555. "
    "All conversations are private, but if you're in danger, Sage will direct you to immediate help."
)