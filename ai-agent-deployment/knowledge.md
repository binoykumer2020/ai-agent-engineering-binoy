# Build AI agent
# Agent architecture
# MCP
# Langgraph CrewAI
# Lanchain
# Langchain can provide reusable components for models, tools, MCP and RAG

So far we have all in out local machine setup ( a python program) not yet real application service ( Deployment part)

We want an application ( front end, mobile or to user) to be able to set up an HTTP requests to our agent

# Fast API - It allows us to expose python functionality through HTTP endpoints. It also provides validation using Python type definitions and Pydantic. It also automatically provided interactive API documentation.

Requests to handle invalid, erro handing, health check and timeouts and retries polling, logging and observality, also need to evaluate whetehr the agent actually selected the correct tools and produced correct behaviou. --- is all the main goal for Prod ready AI Agent Service

 
All layers should be separate - which allow the system easier to test, manintain and deploy.

API leyer - Fast API 
Agent - LangChain for the agent application
Model - Ollama
MCP - provides the external capabilities
RAG - provides access to knowledge

Part 1
model.py, agent.py and main.py

model.py 
Reuse local ollama model
 
Need to install 
`pip install "fastapi[standard]" langchain langchain-ollama`

To run the application 
`fastapi dev main.py`


As we need explicitly expose the Requests and Responses structure which builds an API contract between Agent and the Client 

Our agent may be depend on Ollama, MCP, RAG, Db, Vector store or any other services - but of one of the depenedencies is not ready then FastAPI process still can be alive but the actual AI service application is not going to be ready. 

So Liveness and Readiness ( Healthcheck) concepts -- 

`pip install https`

Application lifecycle 
shut down and clean up resources 

Yield is a dividning like - everuthing befoe yield is atrt up logic and after yield is shutdown logic
