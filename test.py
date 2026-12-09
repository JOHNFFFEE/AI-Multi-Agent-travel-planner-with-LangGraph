from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights

from backend import run_travel_agent

# res = tavily_search(" best hotel in israel")
# print (res)


# res = search_flights("plan a 7 days japan trip from france")
# print(res)

user_input = input("Enter travel request: ")
response = run_travel_agent(
    user_input= user_input,
    thread_id = "test"
)
print("*"*50)
print("\nFNIAL Response:'\n")
print("*"*50)
print(response['answer'])
