# agentic_agno

Hands-on agentic AI applications built with the **Agno** Python SDK and **Streamlit**, showcasing multi-agent **Teams**, a **Finance Agent**, and **Video** analysis workflows.

## Key Modules & Workflows

### 1. Multi-Agent Team (`team`)
- **Collaborative Specialist Agents:** Coordinates specialized agents (such as research, analysis, and synthesis/reporting roles) to handle complex multi-step tasks with shared context, delegation, and structured outputs.
- **Interactive Streamlit UI:** Provides a clean web interface for entering prompts, viewing agent reasoning/responses, and iterating on multi-agent runs.

### 2. Finance Agent (`finance_agent`)
- **Market & News Intelligence:** Pairs Agno's finance and web search toolkits (such as `YFinanceTools` and web search tools) to retrieve stock metrics, company fundamentals, and recent market news.
- **Streamlit Dashboard / Chat App:** Lets users query tickers, compare market signals, and read formatted financial summaries interactively in the browser.

### 3. Video Analysis Agent (`video`)
- **Multimodal Video Understanding:** Accepts video uploads in a Streamlit app and passes video input to a multimodal model via Agno to answer questions, summarize scenes, or extract key takeaways.
- **Temporary File Handling:** Processes uploaded video files during analysis and cleans up temporary local files afterward.

## Tech Stack
- **Agent Framework:** [Agno](https://docs.agno.com/sdk/introduction) (Agents, Teams, Tools, Multimodal inputs)
- **Frontend UI:** [Streamlit](https://docs.streamlit.io/develop/concepts/ai-agents)
- **Language & Config:** Python 3.10+, `python-dotenv`
