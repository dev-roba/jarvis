from ai.rule_planner import RulePlanner


def test_create_folder():

    planner = RulePlanner()

    result = planner.plan(
        "Create folder portfolio"
    )

    assert result.success

    assert result.plan.steps[0].tool == "filesystem"

    assert (
        result.plan.steps[0].action
        == "create_folder"
    )


def test_unknown():

    planner = RulePlanner()

    result = planner.plan(
        "Launch SpaceX"
    )

    assert result.success is False