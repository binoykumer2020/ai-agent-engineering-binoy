# CrewAI -- another framework - higher level of architecture
## In Day14 we have built multiple agent architecture 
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
