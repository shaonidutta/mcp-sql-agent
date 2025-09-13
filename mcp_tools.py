from langchain_community.agent_toolkits.sql.base import create_sql_agent  
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_community.utilities import SQLDatabase
from langchain_openai import OpenAI
from langchain.agents import AgentExecutor
from langchain.agents.agent_types import AgentType
from mcp.server.fastmcp import FastMCP
import os
import asyncio

#configure the openai api key from the environment variable 
os.environ["OPENAI_API_KEY"] = "openai_api_key"

llm= OpenAI(temperature=0, model="gpt-4", verbose=True)


db = SQLDatabase.from_uri("sqlite:///database.sqlite")
toolkit = SQLDatabaseToolkit(db=db, llm= llm)
llm = OpenAI(temperature=0)
agent = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True,
)


# create a mcp server
mcp = FastMCP("IPL Analytics MCP")

# MCP Tools

"""

Ball_by_Ball

Batsman_Scored

Batting_Style

Bowling_Style

City

Country

Extra_Runs

Extra_Type

Match

Out_Type

Outcome

Player

Player_Match

Rolee

Season

Team

Toss_Decision

Umpire

Venue

Wicket_Taken

Win_By
"""

@mcp.tool()
def query_player_stats(player_name: str) -> str:
    """Query player statistics for a given player"""
    query = f"SELECT * FROM Player WHERE player_name = '{player_name}'"
    result = agent.invoke({"input": query})
    return result.get("output", "No output found")

@mcp.tool()
def match_analysis(match_id: str) -> str:
    """Analyze a specific match."""
    query = f"SELECT * FROM Player_Match WHERE match_id = '{match_id}'"
    result = agent.invoke({"input": query})
    return result.get("output", "No output found")

@mcp.tool()
def team_performance(team_name: str) -> str:
    """Query team performance for a given team."""
    query = f"SELECT * FROM Team WHERE team_name = '{team_name}'"
    result = agent.invoke({"input": query})
    return result.get("output", "No output found")

@mcp.tool()
def season_comparisons(season: str) -> str:
    """Compare performance across seasons."""
    query = f"SELECT * FROM season_stats WHERE season = '{season}'"
    result = agent.invoke({"input": query})
    return result.get("output", "No output found")

@mcp.tool()
def head_to_head(team1: str, team2: str) -> str:
    """Analyze head-to-head performance between two teams."""
    query = f"SELECT * FROM head_to_head WHERE team1 = '{team1}' AND team2 = '{team2}'"
    result = agent.invoke({"input": query})
    return result.get("output", "No output found")


if __name__ == "__main__":
    mcp.run(transport='stdio')