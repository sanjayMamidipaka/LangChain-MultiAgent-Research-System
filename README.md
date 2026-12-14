# LangChain-MultiAgent-Research-System

conda create -n langagent python=3.11 -y
conda activate langagent
pip install -r requirements.txt

# Add OPENAI_API_KEY and TAVILY_API_KEY to a .env file, then launch the UI:

streamlit run app.py
