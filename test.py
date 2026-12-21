# from tools.tavily_tool import tavily_search
# from backend import run_travel_agent
# from tools.flight_tool import search_flights
# # res=tavily_search("Best hotels in banglore")

# user_input=input("Enter travel request")
# res=run_travel_agent(user_input=user_input,thread_id="test_user")

# print(res)

import asyncio 

from mcp_client_test import get_all_tools

if __name__=="__main__":
    asyncio.run(get_all_tools())
