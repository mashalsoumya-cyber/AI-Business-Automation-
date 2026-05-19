import streamlit as st
import os
import pandas as pd
import plotly.express as px

from src.agents.chat_agent import chat_with_ai
from src.agents.email_agent import generate_email
from src.agents.meeting_agent import summarize_meeting
from src.agents.task_agent import create_task_plan
from src.agents.document_agent import process_pdf, ask_document
from src.agents.agent_manager import run_business_workflow
from src.utils.invoice_generator import generate_invoice
from src.database import create_tables, add_activity


def is_error_response(response):
    return isinstance(response, str) and (
        response.startswith("⚠️") or response.startswith("Error:")
    )


def render_agent_response(response, success_message):
    if is_error_response(response):
        st.error(response)
    else:
        st.success(success_message)
        st.markdown("<div class='output-box'>", unsafe_allow_html=True)
        st.write(response)
        st.markdown("</div>", unsafe_allow_html=True)

# -------------------- Setup --------------------
create_tables()

for folder in ["uploads", "invoices", "outputs", "data"]:
    os.makedirs(folder, exist_ok=True)

st.set_page_config(
    page_title="AI Business Automation Platform",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- CSS Styling --------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #020617, #0f172a, #111827);
    color: #f8fafc;
}

.main-title {
    text-align: center;
    font-size: 44px;
    font-weight: 900;
    color: #38bdf8;
    margin-bottom: 5px;
}

.sub-title {
    text-align: center;
    font-size: 17px;
    color: #cbd5e1;
    margin-bottom: 35px;
}

.card {
    background: rgba(255,255,255,0.07);
    padding: 24px;
    border-radius: 18px;
    border: 1px solid rgba(255,255,255,0.15);
    box-shadow: 0px 8px 24px rgba(0,0,0,0.35);
}

.metric-card {
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    padding: 22px;
    border-radius: 18px;
    text-align: center;
    color: white;
    font-weight: 800;
    font-size: 18px;
    box-shadow: 0px 8px 20px rgba(0,0,0,0.35);
}

.output-box {
    background: #020617;
    padding: 22px;
    border-radius: 14px;
    border-left: 5px solid #38bdf8;
    color: #e5e7eb;
    min-height: 160px;
}

[data-testid="stSidebar"] {
    background: #020617;
}
</style>
""", unsafe_allow_html=True)

# -------------------- Header --------------------
st.markdown("<div class='main-title'>🤖 AI Business Automation Platform</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='sub-title'>Multi-Agent AI System for Chat, Email, Meetings, Tasks, Invoices, Documents and Workflow Automation</div>",
    unsafe_allow_html=True
)

# -------------------- Sidebar --------------------
menu = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "AI Chat Assistant",
        "Email Generator",
        "Meeting Summarizer",
        "Task Planner",
        "Invoice Generator",
        "Document Q&A",
        "AI Automation Workflow"
    ]
)

# -------------------- Dashboard --------------------
if menu == "Dashboard":
    invoice_count = len(os.listdir("invoices")) if os.path.exists("invoices") else 0
    upload_count = len(os.listdir("uploads")) if os.path.exists("uploads") else 0

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("<div class='metric-card'>🤖<br>6 AI Agents</div>", unsafe_allow_html=True)
    with col2:
        st.markdown(f"<div class='metric-card'>🧾<br>{invoice_count} Invoices</div>", unsafe_allow_html=True)
    with col3:
        st.markdown(f"<div class='metric-card'>📄<br>{upload_count} Documents</div>", unsafe_allow_html=True)
    with col4:
        st.markdown("<div class='metric-card'>⚙️<br>7 Modules</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    data = pd.DataFrame({
        "Module": [
            "Chat",
            "Email",
            "Meeting",
            "Task",
            "Invoice",
            "Document Q&A",
            "Automation Workflow"
        ],
        "Usage": [5, 4, 3, 4, invoice_count, upload_count, 2]
    })

    left, right = st.columns([1.4, 1])

    with left:
        fig = px.bar(
            data,
            x="Module",
            y="Usage",
            title="Business Automation Module Usage",
            text="Usage"
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.markdown("""
        <div class='card'>
        <h3>🚀 Project Overview</h3>
        <p>This platform uses multiple AI agents to automate business tasks.</p>
        <ul>
        <li>AI Chat Assistant</li>
        <li>Email Generator</li>
        <li>Meeting Summarizer</li>
        <li>Task Planner</li>
        <li>Invoice Generator</li>
        <li>Document Q&A using RAG</li>
        <li>Autonomous AI Workflow</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

# -------------------- AI Chat Assistant --------------------
elif menu == "AI Chat Assistant":
    st.header("💬 AI Chat Assistant")

    user_input = st.text_area("Ask your business question:", height=150)

    if st.button("Get Answer", use_container_width=True):
        if user_input:
            with st.spinner("AI is thinking..."):
                response = chat_with_ai(user_input)
                add_activity("AI Chat Assistant", user_input)

            render_agent_response(response, "Answer generated")
        else:
            st.warning("Please enter a question.")

# -------------------- Email Generator --------------------
elif menu == "Email Generator":
    st.header("📧 Professional Email Generator")

    purpose = st.text_area("Enter email purpose:", height=140)
    receiver = st.text_input("Receiver name/designation:")
    tone = st.selectbox("Select tone", ["Professional", "Formal", "Friendly", "Request", "Apology"])

    if st.button("Generate Email", use_container_width=True):
        if purpose and receiver:
            with st.spinner("Generating email..."):
                response = generate_email(purpose, receiver, tone)
                add_activity("Email Generator", purpose)

            render_agent_response(response, "Email generated")
        else:
            st.warning("Please fill all details.")

# -------------------- Meeting Summarizer --------------------
elif menu == "Meeting Summarizer":
    st.header("📝 Meeting Summarizer")

    notes = st.text_area("Paste meeting notes/transcript:", height=220)

    if st.button("Summarize", use_container_width=True):
        if notes:
            with st.spinner("Summarizing meeting..."):
                response = summarize_meeting(notes)
                add_activity("Meeting Summarizer", notes[:100])

            render_agent_response(response, "Summary generated")
        else:
            st.warning("Please paste meeting notes.")

# -------------------- Task Planner --------------------
elif menu == "Task Planner":
    st.header("✅ AI Task Planner Agent")

    goal = st.text_area("Enter your goal:", height=160)

    if st.button("Create Task Plan", use_container_width=True):
        if goal:
            with st.spinner("Creating task plan..."):
                response = create_task_plan(goal)
                add_activity("Task Planner", goal)

            render_agent_response(response, "Task plan generated")
        else:
            st.warning("Please enter a goal.")

# -------------------- Invoice Generator --------------------
elif menu == "Invoice Generator":
    st.header("🧾 Invoice PDF Generator")

    col1, col2 = st.columns(2)

    with col1:
        customer_name = st.text_input("Customer Name")
        customer_email = st.text_input("Customer Email")

    with col2:
        item_name = st.text_input("Product/Service Name")
        quantity = st.number_input("Quantity", min_value=1, value=1)
        price = st.number_input("Price per Item", min_value=1, value=100)

    if st.button("Generate Invoice", use_container_width=True):
        if customer_name and customer_email and item_name:
            invoice_path = generate_invoice(customer_name, customer_email, item_name, quantity, price)
            add_activity("Invoice Generator", customer_name)

            st.success("Invoice generated successfully!")

            with open(invoice_path, "rb") as file:
                st.download_button(
                    label="⬇️ Download Invoice PDF",
                    data=file,
                    file_name=os.path.basename(invoice_path),
                    mime="application/pdf",
                    use_container_width=True
                )
        else:
            st.warning("Please fill all invoice details.")

# -------------------- Document Q&A --------------------
elif menu == "Document Q&A":
    st.header("📄 Document Q&A using RAG")

    uploaded_file = st.file_uploader("Upload PDF document", type=["pdf"])

    if uploaded_file:
        pdf_path = os.path.join("uploads", uploaded_file.name)

        with open(pdf_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success("PDF uploaded successfully.")

        if st.button("Process PDF", use_container_width=True):
            with st.spinner("Processing PDF..."):
                response = process_pdf(pdf_path)
                add_activity("Document Processing", uploaded_file.name)

            if is_error_response(response):
                st.error(response)
            else:
                st.success(response)

    question = st.text_input("Ask question from uploaded PDF:")

    if st.button("Ask Document", use_container_width=True):
        if question:
            with st.spinner("Searching document..."):
                answer = ask_document(question)
                add_activity("Document Q&A", question)

            if is_error_response(answer):
                st.error(answer)
            else:
                st.markdown("<div class='output-box'>", unsafe_allow_html=True)
                st.write(answer)
                st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.warning("Please enter a question.")

# -------------------- AI Automation Workflow --------------------
elif menu == "AI Automation Workflow":
    st.header("🤖 Autonomous AI Business Workflow")

    st.info(
        "Enter one business goal. The system will automatically run multiple AI agents "
        "to create a task plan, email draft, and meeting summary."
    )

    goal = st.text_area("Enter Business Goal", height=180)

    if st.button("🚀 Run AI Workflow", use_container_width=True):
        if goal:
            with st.spinner("AI agents are working automatically..."):
                result = run_business_workflow(goal)
                add_activity("AI Automation Workflow", goal)

            st.success("Workflow Completed Successfully!")

            tab1, tab2, tab3 = st.tabs(["✅ Task Plan", "📧 Email Draft", "📝 Meeting Summary"])

            with tab1:
                if is_error_response(result.get("task_plan", "")):
                    st.error(result.get("task_plan"))
                else:
                    st.markdown("<div class='output-box'>", unsafe_allow_html=True)
                    st.write(result.get("task_plan", "No task plan generated."))
                    st.markdown("</div>", unsafe_allow_html=True)

            with tab2:
                if is_error_response(result.get("email", "")):
                    st.error(result.get("email"))
                else:
                    st.markdown("<div class='output-box'>", unsafe_allow_html=True)
                    st.write(result.get("email", "No email generated."))
                    st.markdown("</div>", unsafe_allow_html=True)

            with tab3:
                if is_error_response(result.get("meeting_summary", "")):
                    st.error(result.get("meeting_summary"))
                else:
                    st.markdown("<div class='output-box'>", unsafe_allow_html=True)
                    st.write(result.get("meeting_summary", "No meeting summary generated."))
                    st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.warning("Please enter a business goal.")

st.markdown("---")
st.caption("Developed as part of Bharat Unnati AI Fellowship Internship Project | AI Business Automation Platform")