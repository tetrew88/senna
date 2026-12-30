"""extra import"""
import time
import unittest
from datetime import datetime, timezone

"""core imports"""
from classes.tools.programmedTaskTools.programmedTaskTool import *
from tests.commons.commonToolTests_s import *

class Test_programmedTaskTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskTool

            heritage:
                CommonToolTests_s

            test list (in addition to the inherited tests):
                never an exception with bad values
                a very long text does not block the program
                path traversal attempts with the name of a timezone
    """

    coreClass = ProgrammedTaskTool

    def setUp(self):
        self.lockedTool = ProgrammedTaskTool(id=1, toolConfig={"safeMode": True})

    def test_security_bad_values(self):
        for value in (None, True, 5, -1, 1.5, float("nan"), b"* * * * *", [], {}, object(), "\x00", "* * * * *\x00", "../../etc/passwd", "9" * 5000 + " * * * *"):
            assert ProgrammedTaskTool.check_time_conformity(value) == False
            assert ProgrammedTaskTool.check_cron_conformity(value) == False
            assert ProgrammedTaskTool.get_next_cron_datetime(value) is None
            assert ProgrammedTaskTool.get_next_daily_datetime(value) is None
            assert ProgrammedTaskTool.get_next_interval_datetime(60, value) is None
            assert ProgrammedTaskTool.convert_wall_datetime_to_utc(value) is None

    def test_security_very_long_text(self):
        start = time.monotonic()

        assert ProgrammedTaskTool.check_cron_conformity("* " * 100000) == False
        assert ProgrammedTaskTool.check_cron_conformity("0-999999999999 * * * *") == False
        assert ProgrammedTaskTool.get_next_cron_datetime("0 0 31 2 *") is None

        assert time.monotonic() - start < 5

    def test_security_timezone_names(self):
        for timezoneName in ("../../etc/passwd", "/etc/localtime", "Europe/../../secret", "\x00"):
            assert ProgrammedTaskTool.get_next_cron_datetime("* * * * *", datetime(2026, 1, 1, tzinfo=timezone.utc), timezoneName) is None
