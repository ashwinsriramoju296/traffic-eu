import unittest
from eudeploy.flight_phase import classify_phase, summarize_track


class TestFlightPhase(unittest.TestCase):
    def test_ground(self):
        self.assertEqual(classify_phase(0, 12, 0), "ground")

    def test_approach_takes_priority_over_descent(self):
        self.assertEqual(classify_phase(2500, 160, -800), "approach")

    def test_climb(self):
        self.assertEqual(classify_phase(8000, 280, 1200), "climb")

    def test_cruise(self):
        self.assertEqual(classify_phase(33000, 460, 10), "cruise")

    def test_descent_above_approach_band(self):
        self.assertEqual(classify_phase(15000, 320, -1200), "descent")

    def test_summarize_track(self):
        track = [
            {"alt_ft": 0, "gs_kt": 15, "vs_fpm": 0},
            {"alt_ft": 5000, "gs_kt": 200, "vs_fpm": 1500},
            {"alt_ft": 33000, "gs_kt": 460, "vs_fpm": 0},
            {"alt_ft": 12000, "gs_kt": 300, "vs_fpm": -1000},
            {"alt_ft": 2000, "gs_kt": 150, "vs_fpm": -700},
        ]
        out = summarize_track(track)
        self.assertEqual(out["phase_sequence"], ["ground", "climb", "cruise", "descent", "approach"])
        self.assertEqual(out["transitions"], 4)
        self.assertEqual(out["max_alt_ft"], 33000)
        self.assertEqual(out["phases"]["climb"], 1)

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            summarize_track([])

    def test_missing_key_raises(self):
        with self.assertRaises(ValueError):
            summarize_track([{"alt_ft": 100}])


if __name__ == "__main__":
    unittest.main()
