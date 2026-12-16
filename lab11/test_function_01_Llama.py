
import pytest
from your_module import racer_disqualified

def test_racer_disqualified_valid_input():
    times = [10, 20, 30]
    winner_times = [15, 25, 35]
    n_penalties = 2
    penalties = [5, 10]
    assert racer_disqualified(times, winner_times, n_penalties, penalties) == True

def test_racer_disqualified_disqualified_by_total_penalties():
    times = [10, 20, 30]
    winner_times = [15, 25, 35]
    n_penalties = 2
    penalties = [50, 50]
    with pytest.raises(ValueError):
        racer_disqualified(times, winner_times, n_penalties, penalties)

def test_racer_disqualified_disqualified_by_number_of_penalties():
    times = [10, 20, 30]
    winner_times = [15, 25, 35]
    n_penalties = 6
    penalties = [5, 10]
    assert racer_disqualified(times, winner_times, n_penalties, penalties) == True

def test_racer_disqualified_disqualified_by_time():
    times = [20, 30, 40]
    winner_times = [15, 25, 35]
    n_penalties = 2
    penalties = [5, 10]
    assert racer_disqualified(times, winner_times, n_penalties, penalties) == True

def test_racer_disqualified_disqualified_by_invalid_input():
    times = "abc"
    winner_times = [15, 25, 35]
    n_penalties = 2
    penalties = [5, 10]
    with pytest.raises(ValueError):
        racer_disqualified(times, winner_times, n_penalties, penalties)

def test_racer_disqualified_disqualified_by_invalid_winner_times():
    times = [10, 20, 30]
    winner_times = "abc"
    n_penalties = 2
    penalties = [5, 10]
    with pytest.raises(ValueError):
        racer_disqualified(times, winner_times, n_penalties, penalties)

def test_racer_disqualified_disqualified_by_invalid_n_penalties():
    times = [10, 20, 30]
    winner_times = [15, 25, 35]
    n_penalties = "abc"
    penalties = [5, 10]
    with pytest.raises(ValueError):
        racer_disqualified(times, winner_times, n_penalties, penalties)

def test_racer_disqualified_disqualified_by_invalid_penalties():
    times = [10, 20, 30]
    winner_times = [15, 25, 35]
    n_penalties = 2
    penalties = "abc"
    with pytest.raises(ValueError):
        racer_disqualified(times, winner_times, n_penalties, penalties)

def test_racer_disqualified_disqualified_by_invalid_times():
    times = "abc"
    winner_times = [15, 25, 35]
    n_penalties = 2
    penalties = [5, 10]
    with pytest.raises(ValueError):
        racer_disqualified(times, winner_times, n_penalties, penalties)

def test_racer_disqualified_disqualified_by_invalid_winner_times_list():
    times = [10, 20, 30]
    winner_times = "abc"
    n_penalties = 2
    penalties = [5, 10]
    with pytest.raises(ValueError):
        racer_disqualified(times, winner_times, n_penalties, penalties)

def test_racer_disqualified_disqualified_by_invalid_n_penalties_list():
    times = [10, 20, 30]
    winner_times = [15, 25, 35]
    n_penalties = "abc"
    penalties = [5, 10]
    with pytest.raises(ValueError):
        racer_disqualified(times, winner_times, n_penalties, penalties)

def test_racer_disqualified_disqualified_by_invalid_penalties_list():
    times = [10, 20, 30]
    winner_times = [15, 25, 35]
    n_penalties = 2
    penalties = "abc"
    with pytest.raises(ValueError):
        racer_disqualified(times, winner_times, n_penalties, penalties)

def test_racer_disqualified_disqualified_by_invalid_times_list():
    times = "abc"
    winner_times = [15, 25, 35]
    n_penalties = 2
    penalties = [5, 10]
    with pytest.raises(ValueError):
        racer_disqualified(times, winner_times, n_penalties, penalties)

def test_racer_disqualified_disqualified_by_invalid_winner_times_list():
    times = [10, 20, 30]
    winner_times = "abc"
    n_penalties = 2
   