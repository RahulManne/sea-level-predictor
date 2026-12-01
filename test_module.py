import unittest
import sea_level_predictor


class SeaLevelTestCase(unittest.TestCase):
    def setUp(self):
        self.ax = sea_level_predictor.draw_plot()

    def test_plot_title(self):
        actual = self.ax.get_title()
        expected = "Rise in Sea Level"
        self.assertEqual(actual, expected, "Expected title to be 'Rise in Sea Level'")

    def test_plot_labels(self):
        actual_x = self.ax.get_xlabel()
        expected_x = "Year"
        self.assertEqual(actual_x, expected_x, "Expected xlabel to be 'Year'")

        actual_y = self.ax.get_ylabel()
        expected_y = "Sea Level (inches)"
        self.assertEqual(actual_y, expected_y, "Expected ylabel to be 'Sea Level (inches)'")

    def test_line_count(self):
        actual = len(self.ax.get_lines())
        expected = 2
        self.assertEqual(actual, expected, "Expected 2 regression lines on the plot.")


if __name__ == "__main__":
    unittest.main()