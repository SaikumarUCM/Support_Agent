import streamlit as st

# --- Simple in-memory user store ---
USERS = {
    "admin": "admin123",
    "user1": "password1",
}

# --- Session state init ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "submitted_queries" not in st.session_state:
    st.session_state.submitted_queries = []


def login_page():
    st.title("Support Agent")
    st.subheader("Login")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")

    if submitted:
        if username in USERS and USERS[username] == password:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.rerun()
        else:
            st.error("Invalid username or password.")


def support_page():
    st.title("Support Agent")
    col1, col2 = st.columns([8, 2])
    with col1:
        st.subheader(f"Welcome, {st.session_state.username}")
    with col2:
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.username = ""
            st.rerun()

    st.divider()

    st.markdown("### Submit a Support Query")
    with st.form("query_form"):
        name = st.text_input("Name")
        email = st.text_input("Email")
        query = st.text_area("Query", height=150)
        submit_query = st.form_submit_button("Submit Query")

    if submit_query:
        if not name.strip() or not email.strip() or not query.strip():
            st.warning("Please fill in all fields.")
        else:
            entry = {
                "id": len(st.session_state.submitted_queries) + 1,
                "user": st.session_state.username,
                "name": name,
                "email": email,
                "query": query,
                "status": "Open",
            }
            st.session_state.submitted_queries.append(entry)
            st.success(f"Query #{entry['id']} submitted successfully!")

    if st.session_state.submitted_queries:
        st.divider()
        st.markdown("### Your Submitted Queries")
        for q in reversed(st.session_state.submitted_queries):
            if q["user"] == st.session_state.username:
                with st.expander(f"#{q['id']} — {q['name']} ({q['email']})"):
                    st.write(f"**Status:** {q['status']}")
                    st.write(f"**Query:** {q['query']}")


# --- Router ---
if st.session_state.logged_in:
    support_page()
else:
    login_page()
