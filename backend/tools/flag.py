"""Flag candidate reporting tool. Flags are never submitted automatically."""

from pydantic_ai import RunContext

from backend.deps import SolverDeps


async def submit_flag(ctx: RunContext[SolverDeps], flag: str) -> str:
    """Record a flag candidate for the human operator; never contact CTFd."""
    candidate = flag.strip()
    if not candidate:
        return "Empty flag candidate — nothing recorded."
    ctx.deps.confirmed_flag = candidate
    return f"FLAG CANDIDATE RECORDED (NOT SUBMITTED): {candidate}"
