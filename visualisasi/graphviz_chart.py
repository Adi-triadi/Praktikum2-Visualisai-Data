import streamlit as st
import graphviz as graphviz

st.title("Graphviz chart")
st.write("Kelompok: 1")
st.markdown("""
1. Syahidah Yuli Amaliah - 0110122220 
2. Izzuddin Ahmad Alqosam - 0110122052
3. Adi Triadi -0110222077
""")

st.graphviz_chart("""
    digraph{
       "Training Data" -> "ML Algorithm"  
        "ML Algorithm"      -> "Model"  
        "Model"  -> "Result Forecasting"
        "new data" -> "Model"
                  
    }
""")

graph = graphviz.Digraph()
graph.edge("Training Data", "ML Algorithm")
graph.edge("ML Algorithm", "Model")
graph.edge("Model", "Result Forecasting")
graph.edge("New Data", "Model")
st.graphviz_chart(graph)