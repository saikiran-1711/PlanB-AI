import streamlit as st
from planner import generate_plan
from llm_enhancer import enhance_plan

st.set_page_config(page_title="PlanB AI", page_icon="⚡")

st.title("⚡ PlanB AI")
st.subheader("Last-Minute Academic Planner")

st.write("When Plan A fails, PlanB AI creates a realistic plan.")

# Inputs
topic = st.text_input("📘 Enter Topic")
hours = st.number_input("⏳ Time Left (hours)", min_value=1, max_value=48, step=1)
level = st.slider("📊 Preparation Level (1 = Beginner, 10 = Strong)", 1, 10, 5)

use_ai = st.checkbox("🤖 Enhance with AI (optional)")

if st.button("Generate Plan"):
    if topic.strip() == "":
        st.error("Please enter a topic")
    else:
        result = generate_plan(topic, hours, level)

        st.success("✅ Plan Generated!")

        st.markdown("### 🧠 Strategy")
        st.write(result["strategy"])

        st.markdown("### ⏳ Hour-wise Plan")
        for step in result["plan"]:
            st.write(step)

        st.markdown("### 🎯 Priority Focus")
        st.write(result["priority"])

        st.markdown("### ❌ What to Skip")
        st.write(result["skip"])

        # Optional AI enhancement
        if use_ai:
            enhanced = enhance_plan(result)
            if enhanced:
                st.markdown("### 🤖 AI Enhanced Plan")
                st.write(enhanced)
            else:
                st.warning("AI enhancement unavailable (check API key)")