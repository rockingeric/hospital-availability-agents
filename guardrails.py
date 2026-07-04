"""Input guardrail: only let real transfer requests through.

Same input-guardrail pattern from the course. A cheap gate agent classifies
the message; if it isn't a transfer request the coordinator's tripwire fires
before any hospital gets called.
"""

from agents import Agent, GuardrailFunctionOutput, Runner, input_guardrail
from pydantic import BaseModel


class TransferCheck(BaseModel):
    is_transfer_request: bool
    reasoning: str


_gate = Agent(
    name="Scope check",
    instructions=(
        "Decide if the message is a hospital patient-transfer logistics request "
        "(deciding where to move a patient). Requests for medical advice or "
        "diagnosis, and unrelated chat, are NOT transfer requests."
    ),
    output_type=TransferCheck,
    model="gpt-4o-mini",
)


@input_guardrail
async def transfer_only(ctx, agent, user_input) -> GuardrailFunctionOutput:
    result = await Runner.run(_gate, user_input, context=ctx.context)
    check = result.final_output
    return GuardrailFunctionOutput(
        output_info=check,
        tripwire_triggered=not check.is_transfer_request,
    )
