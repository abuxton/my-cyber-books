from cyberdeck_battery.monitor import Reading, ShutdownPolicy, parse_line


def test_parse_batt_line():
    assert parse_line("BATT 11840 71\r\n") == Reading(11840, 71)


def test_parse_ignores_other_lines():
    assert parse_line("HELLO cyberdeck-battery-monitor 1") is None
    assert parse_line("BATT nonsense 5") is None
    assert parse_line("") is None


def test_policy_needs_consecutive_low_readings():
    policy = ShutdownPolicy(shutdown_mv=10200, consecutive=3)
    low, ok = Reading(10000, 3), Reading(11000, 40)
    assert not policy.update(low)
    assert not policy.update(low)
    assert not policy.update(ok)  # a good reading resets the count
    assert not policy.update(low)
    assert not policy.update(low)
    assert policy.update(low)
