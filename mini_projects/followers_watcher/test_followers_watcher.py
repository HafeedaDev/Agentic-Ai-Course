from followers_watcher import compare_snapshot

def test_new_and_unfollowed():
    result = compare_snapshot(["anu", "biju"], ["biju", "chitra"])
    assert result == (["anu"], ["chitra"])




def test_first_run():
    result = compare_snapshot([],["anu"])
    assert result == ([], ["anu"])


def test_no_change():
    result = compare_snapshot(["anu","biju"], ["anu","biju"])
    assert result == ([], [])