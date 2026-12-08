
from numbers import Real
from math import isfinite


class TimeTravelOperation:

    VALID_OPERATIONS = [
        "remove",
        "modify",
        "delay",
        "prevent"
    ]

    def __init__(
        self,
        operation_id,
        operation_type,
        target_event_id,
        cost,
        new_timestamp=None,
        modifications=None
    ):
        if operation_type not in self.VALID_OPERATIONS:
            raise ValueError("Invalid operation type")

        if (
            not isinstance(cost, Real)
            or isinstance(cost, bool)
            or not isfinite(cost)
            or cost < 0
        ):
            raise ValueError("Operation cost must be a finite non-negative number")

        self.operation_id = operation_id
        self.operation_type = operation_type
        self.target_event_id = target_event_id
        self.cost = cost
        self.new_timestamp = new_timestamp
        self.modifications = modifications if modifications is not None else {}
