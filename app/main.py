from app.agents.agent import get_agent
# from fastapi import FastAPI

def main():
    agent=get_agent()

    while True:
        query = input("\n Ask the news >")
        if query.lower() in ["exit", "quit"]:
            break
        response = agent.invoke({"input": query})
        print("\nNews Assistant > ", response["output"])


if __name__ == "__main__":
    main()
