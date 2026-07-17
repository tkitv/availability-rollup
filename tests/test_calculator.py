from datetime import datetime, timedelta, timezone
from availability_rollup.calculator import (
    compute_day,
    HostStatePeriod,
    DayRollupSeconds,
)

DAY = datetime(2024, 1, 1, tzinfo=timezone.utc)
FULL_DAY = 24 * 60 * 60


def test_no_contributing_hosts_yields_zero():
    assert compute_day(
        day_start_utc=DAY, contributing_hosts=[], periods=[period("host01", 0, 24)]
    ) == DayRollupSeconds(
        window_seconds=FULL_DAY,
        observed_seconds=0,
        impacting_downtime_seconds=0,
        planned_downtime_seconds=0,
    )


def period(
    host: str,
    start_h: int,
    end_h: int | None,
    *,
    impacting: bool = False,
    planned: bool = False,
) -> HostStatePeriod:
    return HostStatePeriod(
        checkmk_host_name=host,
        from_utc=DAY + timedelta(hours=start_h),
        to_utc=DAY + timedelta(hours=end_h) if end_h is not None else None,
        is_availability_impacting=impacting,
        is_planned_downtime=planned,
    )
