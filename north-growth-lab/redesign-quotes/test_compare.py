import io
import unittest
from pathlib import Path
from compare import compare, summary


def example(rows, extras=False):
    return compare(io.StringIO("work,scope,frequency,A,B\n" + rows), extras)


class QuoteTest(unittest.TestCase):
    def test_fixture(self):
        data = Path(__file__).with_name("quotes.csv").read_text()
        self.assertIn("B costs 270.00 less", summary(compare(io.StringIO(data))))
        self.assertIn("B costs 440.00 less", summary(compare(io.StringIO(data), True)))

    def test_cents_and_tie(self):
        result = example("x,required,monthly,0.01,0\ny,required,once,0,0.12")
        self.assertIn("equal", summary(result))

    def test_optional_gap(self):
        rows = "design,required,once,20.10,23\ncopy,optional,once,10,"
        self.assertIn("A costs 2.90 less", summary(example(rows)))
        with self.assertRaisesRegex(ValueError, "B: copy"):
            example(rows, True)

    def test_bad_input(self):
        for rows in ("", "x,required,once,5.015,0", "x,required,once,-2,5",
                     "x,required,once,,1", "x,required,year,10,0", "x,optional,once,1,2",
                     "x,required,once,1,2\nX,required,once,1,2", "x,required,once,1,2,3"):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                example(rows)


if __name__ == "__main__":
    unittest.main()
