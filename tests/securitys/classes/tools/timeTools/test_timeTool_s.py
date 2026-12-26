"""extra import"""
import json
import time
import unittest
from datetime import datetime, timedelta, timezone, tzinfo
from unittest import mock
from freezegun import freeze_time

"""core imports"""
from classes.tools.timeTools.timeTool import *

class BrokenTimezone(tzinfo):
    """
        timezone who fails each time it is used
    """
    def utcoffset(self, value):
        raise RuntimeError("broken timezone")

class Test_timeTool_s(unittest.TestCase):
    """
        security testing class of the TimeTool

            test scenarios:
                1. Read-only bypass attempts on TimeTool instance
                2. Path traversal attempts with the name of a timezone
                3. Never an exception with bad values
                4. First and last dates known by python
                5. Never an endless wait
                6. Malicious & malformed payloads injection
                7. Boundary & oversized payload resilience
                8. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedTool = TimeTool(
            id=1,
            toolId=10,
            toolType="timeTool",
            toolName="TimeTool",
            toolVersion="1.0.0",
            toolConfig={"safeMode": True},
            readOnly=True
        )
        self.writableTool = TimeTool(
            id=2,
            toolId=20,
            toolType="timeTool",
            toolName="TimeTool",
            toolVersion="1.0.0",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        for attrName, maliciousValue in [("toolName", "Forged"), ("toolConfig", {"safeMode": False}), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.lockedTool, attrName, maliciousValue)

        assert self.lockedTool.configure({"safeMode": False}) == False
        assert self.lockedTool.update({"toolName": "Forged", "readOnly": False}) == False
        assert self.lockedTool.readOnly == True

    def test_security_timezone_path_traversal(self):
        for badName in ["../../etc/passwd", "/etc/passwd", "..\\..\\Windows\\win.ini", "C:\\Windows\\win.ini", "Europe", "Europe/../../etc/passwd", "bad\0name", "\udce9", " ", ".", "a" * 100_000]:
            assert TimeTool.get_timezone(badName) is None
            assert TimeTool.convert_to_timezone(datetime(2026, 1, 1), badName) is None

    def test_security_bad_values_never_raise(self):
        value = datetime(2026, 1, 1)

        for badValue in [None, "", "bad", 5, 2.5, True, b"bytes", [], {}, float("nan"), datetime(2026, 1, 1, tzinfo=BrokenTimezone())]:
            for method in [TimeTool.convert_to_utc, TimeTool.normalize_datetime, TimeTool.datetime_to_timestamp, TimeTool.get_start_of_day, TimeTool.get_end_of_day]:
                assert method(badValue) is None

            assert TimeTool.datetime_to_iso_format(badValue) == ""
            assert TimeTool.datetime_to_text(badValue) == ""
            assert TimeTool.get_relative_text(badValue, value) == ""
            assert TimeTool.get_seconds_between(badValue, value) is None
            assert TimeTool.add_duration(badValue, days=1) is None
            assert TimeTool.add_months(badValue, 1) is None
            assert TimeTool.is_past(badValue) == False
            assert TimeTool.is_future(badValue) == False
            assert TimeTool.is_between(value, badValue, value) == False
            assert TimeTool.is_same_day(badValue, value) == False
            assert TimeTool.iso_format_to_datetime(badValue) is None
            assert TimeTool.custom_format_to_datetime(badValue, "%Y") is None
            assert TimeTool.get_timezone(badValue) is None

    def test_security_first_and_last_dates(self):
        for value in [datetime.min, datetime.max, datetime.min.replace(tzinfo=timezone.utc), datetime.max.replace(tzinfo=timezone.utc)]:
            # the result can be None or a datetime according to the timezone of the computer, but never an exception
            for result in [TimeTool.convert_to_utc(value), TimeTool.normalize_datetime(value), TimeTool.add_duration(value, days=1), TimeTool.add_duration(value, days=-1)]:
                assert result is None or isinstance(result, datetime)

            assert isinstance(TimeTool.datetime_to_text(value), str)

        assert TimeTool.add_months(datetime.max, 1) is None
        assert TimeTool.add_months(datetime.min, -1) is None

        # Windows refuses the local dates before 1970: they must be usable on all the systems
        oldDatetime = datetime(1950, 7, 14, 12, 0)
        assert TimeTool.normalize_datetime(TimeTool.convert_to_utc(oldDatetime)) == oldDatetime
        assert TimeTool.add_duration(oldDatetime, days=1) == datetime(1950, 7, 15, 12, 0)

    def test_security_never_an_endless_wait(self):
        with mock.patch.object(time, "sleep") as sleep:
            for badValue in [float("inf"), float("nan"), -1, 10 ** 400, "1", None]:
                assert TimeTool.wait(badValue) == False

            sleep.assert_not_called()

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableTool.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableTool.from_bytes(badBytes) == False

        for badText in ["2026-12-26'; DROP TABLE times;", "9" * 100_000, "2026-12-26T25:00:00", "\udce9", "\0"]:
            assert TimeTool.iso_format_to_datetime(badText) is None
            assert TimeTool.custom_format_to_datetime(badText, "%d/%m/%Y") is None

    def test_security_oversized_payload_resilience(self):
        largeName = "F" * 100_000
        self.writableTool.toolName = largeName
        assert len(self.writableTool.toolName) == 100_000
        assert self.writableTool.isConform == True
        assert isinstance(self.writableTool.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        tool = TimeTool(id=10, toolId=55, toolConfig={"safe": True}, readOnly=False)
        exported = tool.to_dict()
        trustedChecksum = exported["checksum"]
        assert tool.checksum == trustedChecksum

        tamperedData = exported.copy()
        tamperedData["toolConfig"] = {"safe": False}
        rebuiltTool = TimeTool(readOnly=False)
        assert rebuiltTool.from_dict(tamperedData) == True
        assert rebuiltTool.checksum != trustedChecksum
