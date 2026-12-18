import model
import unittest


class TestModel(unittest.TestCase):
    def test_fifo(self):
        assert list(model.replay([(0,3),(1,2),(2,1)], 1, 1)) == [(0,0),(1,3),(2,5)]

    def test_order(self):

        with self.assertRaises(ValueError):
            list(model.replay([(3,2),(1,2)], 1, 0))

    def test_paired(self):
        for seed in range(10):
            events = list(model.stream(seed))
            assert all(x[1] >= y[1] for x,y in zip(model.replay(events,24,3), model.replay(events,26,3)))
