from linkedin_post_creater_crewai.crew import LinkedInPostCreatorCrew

def run():
    inputs = {"topic": "AI agents improving healthcare systems"}
    LinkedInPostCreatorCrew().crew().kickoff(inputs=inputs)

if __name__ == "__main__":
    run()
