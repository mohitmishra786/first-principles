from demo import PLANS, after_power_loss, during

result = {name: (during(plan), after_power_loss(plan)) for name, plan in PLANS.items()}
assert result == {
    "overwrite": ({"v1", "", "v2"}, {"v2"}),
    "rename without syncing the file": ({"v1", "", "v2"}, {"v2", ""}),
    "rename without syncing the folder": ({"v1", "v2"}, {"v1", "v2"}),
    "sync both": ({"v1", "v2"}, {"v2"}),
}
assert after_power_loss([]) == {"v1"}
# A sync covers only what came before it.
early = [("sync", "new"), ("data", "new", "v2"), ("name", "settings", "new"), ("sync", "folder")]
assert "" in after_power_loss(early)
# Syncing the wrong thing protects nothing.
wrong = [("data", "new", "v2"), ("sync", "old"), ("name", "settings", "new"), ("sync", "folder")]
assert "" in after_power_loss(wrong)
