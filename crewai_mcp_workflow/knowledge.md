# CrewAI -- another framework - higher level of architecture
## We have built multiple agent architecture  - CrewAI Orchestration 

## crewai orchestration
where Manager has three agents Reseracher, Coder and Reviewer

There are four manin concepts - 
1. Agent - Represents who performs the work. Each agent can have own role, objective, behaviour, model and tools
For example,  Reseracher -  Coder -  Reviewer - 

2. Task - represents what work needed to be done/performed. 
For example, Reserach Task, Coding task ( write python code) etc

3. CrewAI - represents a gropu of agents and tasks that work together 
For example, in our case, Reseracher, Coding agent and the Reviewer

4. Process - descriibes  how the work flows -- who will perform which tasks what sequences to achieve the bigger goal 
For example, a. Reserach first b. Coding c. Reviewer

Agent - Who
Task - what
Crew - who works together
Process - How 


### Some requirements as such crewai requires Python >= 3.10 and  < 3.14

inside the folder can be also be - 
`py -3.12 -m venv .venv`

### to check if you have the crewai installed version
`python -m pip show crewai`

### If you still struck then try - only binaries which is faster than the long source build As I currenlty I have python 3.12 and supported binary version is
`python -m pip install --only-binary=:all: crewai`

### Next is adding MCP capabilities as we have already custom MCP -  current time and roll a dice and generate password for example, 

## MCP Capabilities 

CrewAI is always looking for CrewAI tool - and we have already some MCP tools in hand 
However, we need a simple adapter between MCP tools and crewai to talk each other

The adapter translates crewai tool into MCP tool

1. add a mcp_tools.py
2. give it to for example, to researcher - in agent tools = [ mcp_current_time] - this will give access to the capability to use the MCP with crewai  - need to modify the reseracher task for example, in task Description ()
3. so we will provide the MCP capabilities to Agent and Task 
Adapter is MCP client and MCP cleint calls to MCP server and MCP servers perform the actual capability.

### Since our agents work as sequentially Reserach, Coding and Review - what if it all managed by a Manager - which is good agent capability - is called Hierarchical CrewAI 


Manager - can coordinate all workers or agents - in sequential - it execute in order but when we have a manager then manager will manage the workers/tasks

Sequential 
Task 1 , Task 2 and so on

Hierarchical 
Manager - Decides - Workers 

### We need to also think Memory 
So far, built an Sequential CrewAI system , then connected with our MCP server, and introduced a maanger execution ( a hierarchical way to decides) and now we are adding memory ( storing and previous conversation)

So, the question is 
# where does the LangGraph fit? -- if you know state, flow, agents how to interconnect with each other 
LangGraph is a natural fit when the problem is strongly workflow and state oriented.

# Where does CrewAI fit? --- clearly know the TASKS, Multi Agent Env
CrewAI is fit when the problem looks like a group of specialised agents collaborating on tasks.


## Some trouble shooting - id required
`deactivate python3.12 -m venv .venv source .venv/bin/activate`
`python -m pip install --only-binary=:all: "crewai[litellm]==1.9.3" "fastmcp==2.14.0"`

`python -m pip check`


#### Learning and Decision is 
A simple Decision Framework 
Framework do not replace agent enginerring concepts. The framework package common enginnering patters into resuable abstractions. 

Need a maximum control -- company should build custom Agent, also can take an approach to hybrid - some custom and some of them framework like CrewAI, Kanggraph etc

If it is State, Nodes, Edges - Langgraph 
If it is specialised agents and clear tasks is provided - CrewAI 


