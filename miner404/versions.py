from dataclasses import replace

from .budget import CALL_LIMIT, CREDIT_LIMIT
from .pipeline import SOL62, Draft, StagePlan, Step
from .prompts import PLACEMENT, POSE_HOLD
from .viewpoint import Tilt

_A = StagePlan(
    drafts=(
        Draft(start='plain', model='gpt-6.1-sol', effort='high'),
    ),
    steps=(
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), focus=('materials', 'shape'), fallback=('gpt-6.1-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), focus=('materials', 'shape'), fallback=('gpt-6.1-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.1-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.1-sol', 'max'),), fallback=('gpt-6.1-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.1-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.1-sol', 'xhigh'),), fallback=('gpt-6.1-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
    ),
    draft_keep=1,
    fill=0.999,
    render_cap=76,
)

_TMX = replace(_A, steps=tuple(replace(step, rewrites=(("gpt-6.1-sol", "max"),), fallback=("gpt-6.1-sol", "xhigh"))
                               if 2 <= index <= 10 and not step.patch else step for index, step in enumerate(_A.steps[:13])), tilt=Tilt())

_R10 = replace(_TMX, output_caps=(("max", 48000),), patch_caps=(("xhigh", 30000), ("high", 12000)), gate_cap=4096, safety=0.03,
               pose_box=True, tilt=Tilt(), hold_turn=True,
               steps=tuple(replace(step, nudge=step.nudge + PLACEMENT) if index in (2, 4) else step for index, step in enumerate(_TMX.steps)))


def _lean(plan: StagePlan, last: int, patches: int) -> StagePlan:
    second = replace(plan.steps[1], rewrites=(("gpt-6.1-sol", "xhigh"),), fallback=("gpt-6.1-sol", "high"))
    steps = (plan.steps[0], second, *plan.steps[2:last + 1], *(plan.steps[11],) * patches)
    return replace(plan, steps=steps, output_caps=(("max", 48000), ("xhigh", 40000)), patch_caps=(("xhigh", 27000), ("high", 9000)),
                   reasoning_room=28000, refit=False, gate_room=True)


def plan_name(credits: float) -> str:
    return next(name for floor, name in TIERS if credits >= floor)


def within_calls(plan: StagePlan, calls: int) -> StagePlan:
    return replace(plan, steps=plan.steps[:max(2, (calls - 4) // 3)])


def _newer(plan: StagePlan, writes: tuple[int, ...], gates: tuple[int, ...] = (), nudge: str = "") -> StagePlan:
    def moved(index: int, step: Step) -> Step:
        rewrites = tuple((SOL62, effort) for _, effort in step.rewrites) if index in writes else step.rewrites
        return replace(step, rewrites=rewrites, gate_model=SOL62 if index in gates else step.gate_model,
                       nudge=step.nudge + nudge if index in writes else step.nudge)

    return replace(plan, steps=tuple(moved(index, step) for index, step in enumerate(plan.steps)))


_LEAN = _lean(_R10, 6, 6)
PLANS = {"r10": _R10, "lean8": _lean(_R10, 8, 6), "lean": _LEAN, "g62e": _newer(_LEAN, (2, 3, 4)),
         "g62f": _newer(_LEAN, (2, 3, 4, 5, 6), tuple(range(2, len(_LEAN.steps)))),
         "g62f2": _newer(_LEAN, (2, 3, 4, 5, 6), tuple(range(2, len(_LEAN.steps))), POSE_HOLD)}
TIERS = ((4_500_000, "r10"), (4_000_000, "lean8"), (0, "g62f2"))
ACTIVE = plan_name(CREDIT_LIMIT)
ACTIVE_PLAN = within_calls(PLANS[ACTIVE], CALL_LIMIT)
