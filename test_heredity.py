import unittest

from heredity import joint_probability, normalize, update


class TestHeredity(unittest.TestCase):
    def setUp(self):
        self.people = {
            "Harry": {
                "name": "Harry", "mother": "Lily",
                "father": "James", "trait": None
            },
            "James": {
                "name": "James", "mother": None,
                "father": None, "trait": True
            },
            "Lily": {
                "name": "Lily", "mother": None,
                "father": None, "trait": False
            },
        }

    def test_joint_probability(self):
        p = joint_probability(
            self.people, {"Harry"}, {"James"}, {"James"}
        )
        self.assertAlmostEqual(p, 0.0026643247488)

    def test_update(self):
        probabilities = {
            "Harry": {
                "gene": {2: 0, 1: 0, 0: 0},
                "trait": {True: 0, False: 0},
            },
        }
        update(probabilities, {"Harry"}, set(), {"Harry"}, 0.5)
        self.assertEqual(probabilities["Harry"]["gene"][1], 0.5)
        self.assertEqual(probabilities["Harry"]["trait"][True], 0.5)

    def test_normalize(self):
        probabilities = {
            "Harry": {
                "gene": {2: 0, 1: 0, 0: 0},
                "trait": {True: 0.1, False: 0.3},
            },
        }
        normalize(probabilities)
        self.assertAlmostEqual(
            probabilities["Harry"]["trait"][True], 0.25
        )
        self.assertAlmostEqual(
            probabilities["Harry"]["trait"][False], 0.75
        )
        self.assertAlmostEqual(
            sum(probabilities["Harry"]["trait"].values()), 1.0
        )

    def test_joint_positive(self):
        p = joint_probability(self.people, set(), set(), set())
        self.assertGreater(p, 0)


if __name__ == "__main__":
    unittest.main()