import pytest
from mbta_gtfs_sqlite.models import Stop

from route_lengths.geo import geotuple_distance
from route_lengths.main import get_pairwise_distances

# Five points on a line of longitude, each about 1.11 km from the next
SHAPE = [(42.0, -71.0), (42.01, -71.0), (42.02, -71.0), (42.03, -71.0), (42.04, -71.0)]


def make_stop(stop_id, shape_index):
    lat, lon = SHAPE[shape_index]
    return Stop(stop_id=stop_id, stop_lat=lat, stop_lon=lon)


def get_distances(*shape_indices):
    stops = [make_stop(f"stop-{n}", index) for n, index in enumerate(shape_indices)]
    return [pd.distance for pd in get_pairwise_distances(stops, SHAPE)]


def test_includes_the_segment_ending_at_the_destination_stop():
    expected = [
        geotuple_distance(SHAPE[0], SHAPE[2]),
        geotuple_distance(SHAPE[2], SHAPE[4]),
    ]
    assert get_distances(0, 2, 4) == pytest.approx(expected)


def test_stops_on_neighboring_shape_points():
    expected = [geotuple_distance(SHAPE[1], SHAPE[2])]
    assert get_distances(1, 2) == pytest.approx(expected)


def test_stops_on_the_same_shape_point():
    assert get_distances(2, 2) == [0]


def test_follows_the_shape_instead_of_a_straight_line():
    corner = (42.01, -71.0)
    shape = [(42.0, -71.0), corner, (42.01, -70.99)]
    stops = [
        Stop(stop_id="from", stop_lat=shape[0][0], stop_lon=shape[0][1]),
        Stop(stop_id="to", stop_lat=shape[2][0], stop_lon=shape[2][1]),
    ]
    expected = geotuple_distance(shape[0], corner) + geotuple_distance(corner, shape[2])
    assert get_pairwise_distances(stops, shape)[0].distance == pytest.approx(expected)
