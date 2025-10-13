# Streamlit UI for LinkedIn Post Creator (CrewAI)

This file explains how to run the Streamlit web UI for the LinkedIn Post Creator crew.

Requirements
- Python 3.10 - 3.13 (project requirement)
- Install the project dependencies (see `pyproject.toml`)
- Install Streamlit: `pip install streamlit`

Run the UI

From the repository root (the folder that contains `pyproject.toml`) run:

```powershell
# install streamlit if you haven't already
pip install streamlit

# run the app
streamlit run linkedin_post_creater_crewai/streamlit_app.py
```

Notes
- The Streamlit app imports the package from `src/` so run it from the repository root.
- Make sure your crewAI config files (`config/*.yaml`) and your `OPENAI_API_KEY` or other credentials are set as required by your agents.
- The app will attempt to call `LinkedInPostCreatorCrew().crew().kickoff(inputs=...)` and display the returned output(s).

If you want me to add Streamlit to `pyproject.toml` dependencies, I can update the file.
