from dataclasses import dataclass
from datetime import datetime, timedelta
from collections.abc import Collection, Sequence


@dataclass(frozen=True)
class DayRollupSeconds:
    window_seconds: int
    observed_seconds: int
    impacting_downtime_seconds: int
    planned_downtime_seconds: int


@dataclass(frozen=True)
class HostStatePeriod:
    checkmk_host_name: str
    from_utc: datetime
    to_utc: datetime | None
    is_availability_impacting: bool
    is_planned_downtime: bool


def compute_day(
    day_start_utc: datetime,
    contributing_hosts: Collection[str],
    periods: Sequence[HostStatePeriod],
) -> DayRollupSeconds:

    day_start = day_start_utc.replace(hour=0, minute=0, second=0, microsecond=0)
    day_end = day_start + timedelta(days=1)
    window_seconds = int((day_end - day_start).total_seconds())
    hosts = {h.casefold() for h in contributing_hosts if h.strip()}

    if not hosts:
        return DayRollupSeconds(
            window_seconds=window_seconds,
            observed_seconds=0,
            impacting_downtime_seconds=0,
            planned_downtime_seconds=0,
        )
    raise NotImplementedError(
        "compute_day is not yet implemented for non-empty contributing_hosts"
    )
