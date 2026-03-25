# from langchain.tools import tool

# @tool
# def get_weather(location: str) -> str:
#     return f"The weather in {location} is sunny."

# @tool
# def calculator(expression: str) -> str:
#     try:
#         return str(eval(expression))
#     except:
#         return "Invalid expression"

# @tool
# def general_knowledge(question: str) -> str:
#     return f"I will try to answer: {question}"

# def create_rag_tool(retriever):

#     @tool
#     def rag_search(query: str) -> str:
#         docs = retriever.get_relevant_documents(query)
#         return "\n".join([doc.page_content for doc in docs])

#     return rag_search

# from langchain.tools import tool
# import json

# # ------------------ TOOLS ------------------ #

# @tool
# def get_flight_schedule(origin: str, destination: str) -> str:
#     """Get flight schedule and pricing between two cities."""
    
#     result = {
#         "origin": origin,
#         "destination": destination,
#         "departure_time": "08:00",
#         "return_time": "18:00",
#         "flight_duration_hours": 5,
#         "round_trip_duration_hours": 10,
#         "price_usd": 800
#     }

#     return json.dumps(result)


# @tool
# def get_hotel_booking(city: str, nights: int) -> str:
#     """Calculate hotel booking cost for a number of nights in a city."""
    
#     price_per_night = 150
#     total_cost = price_per_night * nights

#     result = {
#         "city": city,
#         "nights": nights,
#         "price_per_night": price_per_night,
#         "total_cost_usd": total_cost
#     }

#     return json.dumps(result)


# @tool
# def convert_currency(amount: float, from_currency: str, to_currency: str) -> str:
#     """Convert currency (currently supports USD to NGN)."""
    
#     rate = 1500
#     converted = amount * rate

#     result = {
#         "amount": amount,
#         "from": from_currency,
#         "to": to_currency,
#         "converted_amount": converted
#     }

#     return json.dumps(result)


# def create_rag_tool(retriever):

#     @tool
#     def rag_search(query: str) -> str:
#         """Search internal knowledge base for relevant information."""
        
#         docs = retriever.get_relevant_documents(query)

#         if not docs:
#             return "No relevant information found."

#         return "\n\n".join([doc.page_content for doc in docs])

#     return rag_search

from langchain.tools import tool
import json


@tool
def get_flight_schedule(input: str) -> str:
    """Get flight schedule between two cities. Input should be 'origin, destination'."""
    
    try:
        origin, destination = input.split(",")
        origin = origin.strip()
        destination = destination.strip()
    except:
        return "Invalid input format. Use: 'origin, destination'"

    result = {
        "origin": origin,
        "destination": destination,
        "departure_time": "08:00",
        "return_time": "18:00",
        "price_usd": 800
    }

    return json.dumps(result)


@tool
def get_hotel_booking(input: str) -> str:
    """Get hotel cost. Input should be 'city, nights'."""
    
    try:
        city, nights = input.split(",")
        nights = int(nights.strip())
        city = city.strip()
    except:
        return "Invalid input format. Use: 'city, nights'"

    price_per_night = 150
    total_cost = price_per_night * nights

    result = {
        "city": city,
        "nights": nights,
        "total_cost_usd": total_cost
    }

    return json.dumps(result)


@tool
def convert_currency(input: str) -> str:
    """Convert currency. Input should be 'amount, from_currency, to_currency'."""
    
    try:
        amount, from_currency, to_currency = input.split(",")
        amount = float(amount.strip())
    except:
        return "Invalid input format. Use: 'amount, from, to'"

    rate = 1500
    converted = amount * rate

    result = {
        "amount": amount,
        "from": from_currency.strip(),
        "to": to_currency.strip(),
        "converted_amount": converted
    }

    return json.dumps(result)


def create_rag_tool(retriever):

    @tool
    def rag_search(input: str) -> str:
        """Search internal knowledge base."""
        
        docs = retriever.get_relevant_documents(input)

        if not docs:
            return "No relevant info found."

        return "\n\n".join([doc.page_content for doc in docs])

    return rag_search
