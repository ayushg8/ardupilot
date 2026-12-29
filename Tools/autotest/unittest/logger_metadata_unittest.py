"""
AP_FLAKE8_CLEAN
"""

import tempfile
import unittest

from pathlib import Path

from log_structure import strip_line_comments
from parse import LoggerDocco


class LoggerMetadataTest(unittest.TestCase):
    def test_trailing_comment(self):
        self.assertEqual(strip_line_comments('"F//!", // "comment"'), '"F//!", ')

    def test_quoted_comment(self):
        for code in ("'\"', ", '/* 5" */ 1, ', "1'000'000, "):
            self.assertEqual(strip_line_comments(code + '// 6" prop'), code)

    def test_battery_multipliers(self):
        parser = LoggerDocco("Copter")
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "LogStructure.h"
            source.write_text(
                '#define BAT_MULTS "F//!"\n'
                '{ LOG_BATI_MSG, sizeof(log_BATI), "BATI", "Qfff", "TimeUS,A,B,C", "siii", "F//!" },\n'
                'AP::logger().Write("BATT", "TimeUS,A,B,C", "siii", "F/" // two capacities\n'
                '                   "/!", "Qfff", t, a, b, c);\n'
            )
            parser.parse_file(source)
        for name in ("BAT_MULTS", "BATI", "BATT"):
            self.assertEqual(parser.msg_mults_list[name], "F//!")


if __name__ == "__main__":
    unittest.main()
