from tools.tavily_tool import tavily_search

from tools.flight_tool import search_flights
# res=tavily_search("Best hotels in banglore")
res=search_flights("Plan a 7 day trip to chennai")

print(res)