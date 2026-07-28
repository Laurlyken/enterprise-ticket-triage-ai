from app.state import TicketState


def writer_node(state: TicketState) -> dict:
    findings = state.get("findings", [])
    if findings:
        steps = [f"{index}. Review: {finding['claim']}" for index, finding in enumerate(findings[:3], 1)]
        resolution = "\n".join(steps)
        confidence = min(0.95, 0.55 + 0.1 * len(findings))
    else:
        resolution = (
            "1. Confirm the exact error and timestamp.\n"
            "2. Collect the relevant logs and request identifiers.\n"
            "3. Escalate to the assigned team for investigation."
        )
        confidence = 0.35

    customer_response = (
        f"We reviewed your {state.get('category', 'support')} ticket. "
        f"Our current recommendation is:\n\n{resolution}\n\n"
        "We will route this to the appropriate team if further investigation is required."
    )
    internal_notes = (
        f"Classified as {state.get('category')}/{state.get('subcategory')} with "
        f"priority {state.get('priority')}. Evidence items: {len(findings)}."
    )
    return {
        "proposed_resolution": resolution,
        "customer_response": customer_response,
        "internal_notes": internal_notes,
        "resolution_confidence": confidence,
        "step_log": ["Writer: drafted grounded resolution and response"],
    }
