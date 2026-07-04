"""Coordinator that picks a hospital for a transfer.

Same agents-as-tools setup as the sales-email lab in course_content/2_openai:
each hospital agent becomes a tool, and the coordinator calls them to decide.
"""

import asyncio

from agents import Agent, InputGuardrailTripwireTriggered, Runner, gen_trace_id, trace
from dotenv import load_dotenv
from pydantic import BaseModel

from guardrails import transfer_only
from hospital_data import (
    get_travel_time,
    get_waiting_time,
    star_central,
    star_north,
    star_south,
)

load_dotenv(override=True)


class Recommendation(BaseModel):
    recommended_hospital: str
    reason: str
    travel_time: str


def make_site_agent(name, description):
    return Agent(
        name=name,
        instructions=(
            f"You speak for {name}.\n"
            f"This is what your hospital can offer:\n{description}\n\n"
            "When you are asked about a possible patient transfer, say whether you "
            "can take the patient and mention the beds, specialists or equipment that "
            "are relevant. Keep your answer short."
        ),
        model="gpt-4o-mini",
    )


central = make_site_agent("STAR Hospitals Central", star_central)
south = make_site_agent("STAR Hospitals South", star_south)
north = make_site_agent("STAR Hospitals North", star_north)


coordinator = Agent(
    name="Transfer Coordinator",
    instructions=(
        "You help decide where to transfer a patient inside a network of three "
        "hospitals: STAR Hospitals Central, STAR Hospitals South and STAR "
        "Hospitals North.\n"
        "First, assess how serious and urgent the situation is.\n"
        "Then ask the hospitals that might be able to help (using their "
        "tools) whether they can take the patient. You can also check the "
        "travel time between hospitals, and look up each hospital's "
        "current waiting time.\n"
        "Weigh seriousness against travel time and waiting time: for "
        "critical cases, prioritise the right capabilities and getting "
        "there fast; for minor cases, a shorter waiting time matters more.\n"
        "Then recommend the single best hospital and explain why in a short "
        "paragraph. Do not give medical advice - only choose the best "
        "destination."
    ),
    tools=[
        central.as_tool(
            tool_name="ask_star_central",
            tool_description="Ask STAR Hospitals Central if it can take a transfer",
        ),
        south.as_tool(
            tool_name="ask_star_south",
            tool_description="Ask STAR Hospitals South if it can take a transfer",
        ),
        north.as_tool(
            tool_name="ask_star_north",
            tool_description="Ask STAR Hospitals North if it can take a transfer",
        ),
        get_travel_time,
        get_waiting_time,
    ],
    model="gpt-4o-mini",
    output_type=Recommendation,
    input_guardrails=[transfer_only],
)


async def run(request):
    trace_id = gen_trace_id()
    with trace("Hospital transfer", trace_id=trace_id):
        print(
            f"View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}"
        )
        try:
            result = await Runner.run(coordinator, request)
            return result.final_output
        except InputGuardrailTripwireTriggered:
            return Recommendation(
                recommended_hospital="",
                reason="I only route patient transfers, not medical advice or other questions.",
                travel_time="",
            )


if __name__ == "__main__":
    question = "STEMI patient at STAR Hospitals South, needs a cath lab and an ICU bed."
    answer = asyncio.run(run(question))
    print(answer)
