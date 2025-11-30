"""
Scheduler runtime: w przyszłości będzie odpowiedzialny za
kolejkowanie batchy, wznawianie pracy, rozproszenie itd.
"""


def next_batch_id(current: int | None) -> int:
    """
    Zwraca identyfikator kolejnego batcha.

    TODO: na razie bardzo prosty placeholder.
    """
    return 0 if current is None else current + 1
