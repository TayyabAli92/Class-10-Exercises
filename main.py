from agents import Agent, RunContextWrapper, Runner, function_tool, trace
from pydantic import BaseModel
from connection import config
import asyncio
import rich

from dotenv import load_dotenv
load_dotenv()

# Exercise #01 

# class Person(BaseModel):
#     name: str
#     user_type: str

# personOne = Person(
#     name = "Ali",
#     user_type="patient"
#     )

# async def my_dynamic_instructions(ctx: RunContextWrapper[Person], agent: Agent):
#     if ctx.context.user_type == 'patient':
#         return """
#             Use simple, non-technical language. Explain medical terms in everyday words. Be empathetic and reassuring.
#         """
#     elif ctx.context.user_type == "medical student":
#         return """ Use moderate medical terminology with explanations. Include learning opportunities. """
#     elif ctx.context.user_type == "doctor":
#         return """Use full medical terminology, abbreviations, and clinical language. Be concise and professional."""

# medical_agent = Agent(
#     name = "Medical Consultation Assistant",
#     instructions=my_dynamic_instructions,
# )

# async def main():
#     with trace("Learn Dynamic Instructions"):
#         result = await Runner.run(
#             medical_agent, 
#             'What is antibiotic?',
#             run_config=config,
#             context = personOne #Local context
#             )
#         rich.print(result.final_output)




# Exercise #02
# class Passenger(BaseModel):
#     seat_preference: str  
#     travel_experience: str  


# passengerOne = Passenger(
#     seat_preference="window",
#     travel_experience="premium"
# )

# async def airline_dynamic_instructions(ctx: RunContextWrapper[Passenger], agent: Agent):
#     seat = ctx.context.seat_preference
#     exp = ctx.context.travel_experience

#     if seat == "window" and exp == "first_time":
#         return """Explain window benefits, mention scenic views, reassure about flight experience."""

#     elif seat == "middle" and exp == "frequent":
#         return """Acknowledge the compromise, suggest strategies, offer alternatives."""

#     elif seat == "any" and exp == "premium":
#         return """Highlight luxury options, upgrades, priority boarding"""
    
#     elif seat == "aisle" and exp == "occasional":
#         return """Highlight aisle seat benefits: easy access to restroom and freedom to move. 
#         Suggest simple comfort tips for occasional travelers."""

#     else:
#         return """Provide general guidance about seat options and travel experience. 
#         Keep the tone friendly and helpful."""

# airline_agent = Agent(
#     name="Airline Booking Assistant",
#     instructions=airline_dynamic_instructions,
# )

# async def main():
#     with trace("Airline Dynamic Instructions"):
#         result = await Runner.run(
#             airline_agent,
#             "Can you tell me about my seat?",
#             run_config=config,
#             context=passengerOne 
#         )
#         print(result.final_output)




# Exercise #03
class Traveler(BaseModel):
    trip_type: str  
    travel_profile: str  


TravelerOne = Traveler(
    trip_type = "adventure",
    travel_profile = "executive"
)

async def travel_dynamic_instructions(ctx: RunContextWrapper[Traveler], agent: Agent):
    trip = ctx.context.trip_type
    profile = ctx.context.travel_profile

    if trip == "adventure" and profile == "solo":
        return """Suggest exciting activities, focus on safety tips, recommend social hostels and group tours for meeting people."""

    elif trip == "cultural" and profile == "family":
        return """Focus on educational attractions, kid-friendly museums, interactive experiences, family accommodations."""

    elif trip == "business" and profile == "executive":
        return """Emphasize efficiency, airport proximity, business centers, reliable wifi, premium lounges."""
    
    else:
        return """Give general travel recommendations suitable for most travelers. 
        Keep the tone friendly and informative."""

travel_agent = Agent(
    name="Travel Planning Assistant",
    instructions=travel_dynamic_instructions,
)

async def main():
    with trace("Travel Planning Assistant"):
        result = await Runner.run(
            travel_agent,
            "Can you recommend a travel plan?",
            run_config=config,
            context=TravelerOne
        )
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())