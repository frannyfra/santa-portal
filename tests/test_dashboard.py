from datetime import date, datetime, timezone

from santa_portal import dashboard, deliveries, departments, sleigh, workshop

CHRISTMAS_EVE_NOON = datetime(2026, 12, 24, 12, 0, tzinfo=timezone.utc)


def test_map_points():
    assert deliveries.map_point({"lon": 0, "lat": 0}) == (180, 90)
    assert deliveries.map_point({"lon": -180, "lat": 90}) == (0, 0)


def test_midnight_is_on_the_far_side_of_the_world_at_noon_utc():
    assert deliveries.midnight_longitude(CHRISTMAS_EVE_NOON) in (180, -180)


def test_next_midnight_is_the_stop_closest_to_the_end_of_its_day():
    # At noon UTC on Christmas Eve it's 23:00 in Sydney: the soonest midnight anywhere.
    result = deliveries.next_midnight(deliveries.load_stops(), CHRISTMAS_EVE_NOON)
    assert result["stop"]["city"] == "Sydney"
    assert (result["hours"], result["minutes"]) == (1, 0)


def test_countdown_to_takeoff():
    assert dashboard.countdown(CHRISTMAS_EVE_NOON)["hours"] == 6
    assert dashboard.countdown(datetime(2027, 1, 1, tzinfo=timezone.utc))["days"] == 0


def test_sleigh_load_is_a_percentage_of_capacity():
    summary = sleigh.load_summary()
    assert summary["percent"] == round(summary["kg"] / sleigh.MAX_LOAD_KG * 100)


def test_workshop_percent_is_capped_at_100():
    assert all(0 <= toy["percent"] <= 100 for toy in workshop.production())


def test_departments_open_when_their_day_arrives():
    listed = departments.with_status(["day_01"], {}, unlock_all=False)
    assert listed[0]["open"] is True
    assert listed[1]["open"] is False
    assert listed[1]["opens_on"] == date(2026, 12, 3)
    assert listed[11]["opens_on"] == date(2026, 12, 23)


def test_the_world_map_has_land_where_london_is():
    from santa_portal import world

    dots = set(world.land_dots())
    # London is at about 0°E, 51°N: the nearest 3-degree dot is at 0°E, 51°N.
    assert (180, 39) in dots


def test_todays_department_is_the_latest_to_open():
    assert departments.todays_number(date(2026, 11, 20)) == 0
    assert departments.todays_number(date(2026, 12, 1)) == 1
    assert departments.todays_number(date(2026, 12, 4)) == 2
    assert departments.todays_number(date(2026, 12, 25)) == 12
