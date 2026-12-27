"""extra import"""
import tempfile
import unittest
from pathlib import Path
from datetime import datetime, timezone
from unittest import mock

"""core imports"""
from classes.tools.fileTools.logFileTools.encryptedLogFileTool import *
from tests.commons.commonClassTests_u import *

# secret keys only used by these tests
SECRET_KEY = "secret key of the tests, 32 characters or more"
OTHER_KEY = "other secret key of the tests, 32 characters or more"

class Test_encryptedLogFileTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileTool

            heritage:
                CommonClassTests_u

            test list:
                class conformity
                creation
                convert_log_entry_to_line
                convert_line_to_log_entry
                append_log_entry
                read_log_entries
                read_log_summary
    """

    coreClass = EncryptedLogFileTool

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.samplePath = str(Path(self.tempDir.name) / "données été.sen")
        self.instance = EncryptedLogFileTool(id=1, toolId=10, toolConfig={"chunkSize": 8192}, readOnly=False, description="testDescription", tags=["encryptedTag"], timeToLive=60, priority=2)

    def tearDown(self):
        self.tempDir.cleanup()

    def test_class_conformity(self):
        for mother in (EncryptedLogFileTool, EncryptedFileTool, LogFileTool, FileTool, Tool, MainClass):
            assert isinstance(self.instance, mother)
        assert self.instance.isConform == True

    def test_creation(self):
        defaultTool = EncryptedLogFileTool()
        assert defaultTool.toolId == 8
        assert defaultTool.toolType == "encryptedLogFileTool"
        assert defaultTool.toolName == "EncryptedLogFileTool"
        assert defaultTool.classType == "EncryptedLogFileTool"
        assert defaultTool.className == "EncryptedLogFileTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            EncryptedLogFileTool(toolId="bad_int")

    def test_convert_log_entry(self):
        for message in ("message", "", "two\nlines", "a\tb\r\n", "C:\\new\\table", "été"):
            entry = EncryptedLogFileTool.create_log_entry(message, level="WARNING", sourceName="source\twith\nall")
            line = EncryptedLogFileTool.convert_log_entry_to_line(entry, SECRET_KEY)
            assert line.endswith(b"\n")
            assert line.count(b"\n") == 1
            assert EncryptedLogFileTool.convert_line_to_log_entry(line.removesuffix(b"\n"), SECRET_KEY) == entry
            assert EncryptedLogFileTool.convert_line_to_log_entry(line.removesuffix(b"\n"), OTHER_KEY) is False

        for badEntry in (False, None, {}, {"message": "message"}, "entry"):
            assert EncryptedLogFileTool.convert_log_entry_to_line(badEntry, SECRET_KEY) is False
        for badKey in ("too short", "", None, 123):
            assert EncryptedLogFileTool.convert_log_entry_to_line(entry, badKey) is False
            assert EncryptedLogFileTool.convert_line_to_log_entry(line.removesuffix(b"\n"), badKey) is False

        for damagedLine in (b"", b"text", b"\xff\xfe", b"U0VOMQ==", b"2026-01-01T00:00:00\tINFO\tsource\tin clear", None, 123, line[:-2]):
            assert EncryptedLogFileTool.convert_line_to_log_entry(damagedLine, SECRET_KEY) is False

        # a line well encrypted, but which is not an entry
        notAnEntry = base64.b64encode(EncryptionTool.encrypt_data(b"not an entry", SECRET_KEY))
        assert EncryptedLogFileTool.convert_line_to_log_entry(notAnEntry, SECRET_KEY) is False

    def test_append_and_read_log_entries(self):
        # the file is created by the first entry
        assert EncryptedLogFileTool.append_log_entry(self.samplePath, "first", SECRET_KEY) == True
        assert EncryptedLogFileTool.append_log_entry(self.samplePath, "second\nline", SECRET_KEY, level="error", sourceName="scanner", entryDatetime=datetime(2026, 1, 1, tzinfo=timezone.utc)) == True

        entries = EncryptedLogFileTool.read_log_entries(self.samplePath, SECRET_KEY)
        assert [entry["message"] for entry in entries] == ["first", "second\nline"]
        assert entries[0]["level"] == "INFO"
        assert entries[1] == {"datetime": datetime(2026, 1, 1, tzinfo=timezone.utc), "level": "ERROR", "sourceName": "scanner", "message": "second\nline"}

    def test_append_log_entry_failure(self):
        assert EncryptedLogFileTool.append_log_entry(self.samplePath, "first", SECRET_KEY) == True
        content = Path(self.samplePath).read_bytes()

        for badMessage in (b"bytes", None, 123):
            assert EncryptedLogFileTool.append_log_entry(self.samplePath, badMessage, SECRET_KEY) == False
        for badKey in ("too short", "", None, 123):
            assert EncryptedLogFileTool.append_log_entry(self.samplePath, "second", badKey) == False
        for badPath in (self.tempDir.name, "", 123, None, str(Path(self.tempDir.name) / "missing" / "sample.log")):
            assert EncryptedLogFileTool.append_log_entry(badPath, "second", SECRET_KEY) == False
        assert EncryptedLogFileTool.append_log_entry(self.samplePath, "second", SECRET_KEY, level="UNKNOWN") == False
        assert Path(self.samplePath).read_bytes() == content

    def test_append_log_entry_never_reads_the_log_again(self):
        assert EncryptedLogFileTool.append_log_entry(self.samplePath, "first", SECRET_KEY) == True
        contentBefore = Path(self.samplePath).read_bytes()

        with mock.patch.object(Path, "read_bytes", side_effect=AssertionError("read")), mock.patch.object(Path, "write_bytes", side_effect=AssertionError("written")):
            assert EncryptedLogFileTool.append_log_entry(self.samplePath, "second", SECRET_KEY) == True
        assert Path(self.samplePath).read_bytes().startswith(contentBefore)

    def test_read_log_entries_filters(self):
        for number, level in enumerate(["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"], start=1):
            assert EncryptedLogFileTool.append_log_entry(self.samplePath, f"message {level}", SECRET_KEY, level=level, sourceName=f"source{number % 2}", entryDatetime=datetime(2026, 1, number, tzinfo=timezone.utc)) == True

        for filters, awaitedDays in [
            ({}, [1, 2, 3, 4, 5]),
            ({"minimumLevel": "warning"}, [3, 4, 5]),
            ({"startDatetime": datetime(2026, 1, 2, tzinfo=timezone.utc)}, [2, 3, 4, 5]),
            ({"endDatetime": datetime(2026, 1, 2, tzinfo=timezone.utc)}, [1, 2]),
            ({"sourceName": "source1"}, [1, 3, 5]),
            ({"searchedMessage": "ERROR"}, [4]),
            ({"maxEntries": 2}, [4, 5]),
            ({"searchedMessage": "nothing"}, [])
        ]:
            assert [entry["datetime"].day for entry in EncryptedLogFileTool.read_log_entries(self.samplePath, SECRET_KEY, **filters)] == awaitedDays

        for badFilter in ({"minimumLevel": "UNKNOWN"}, {"startDatetime": "2026"}, {"sourceName": 1}, {"searchedMessage": b"bytes"}, {"maxEntries": -1}):
            assert EncryptedLogFileTool.read_log_entries(self.samplePath, SECRET_KEY, **badFilter) is False
            assert EncryptedLogFileTool.read_log_entries(self.samplePath, SECRET_KEY, defaultValue=None, **badFilter) is None

    def test_read_failure(self):
        for badPath in (self.samplePath, self.tempDir.name, "", 123):
            assert EncryptedLogFileTool.read_log_entries(badPath, SECRET_KEY) is False
            assert EncryptedLogFileTool.read_log_summary(badPath, SECRET_KEY) is False

        # an empty log is not a failure
        Path(self.samplePath).write_bytes(b"")
        assert EncryptedLogFileTool.read_log_entries(self.samplePath, SECRET_KEY) == []
        assert EncryptedLogFileTool.read_log_summary(self.samplePath, SECRET_KEY)["entryCount"] == 0

        assert EncryptedLogFileTool.append_log_entry(self.samplePath, "first", SECRET_KEY) == True
        for badKey in (OTHER_KEY, "too short", None):
            assert EncryptedLogFileTool.read_log_entries(self.samplePath, badKey) is False
            assert EncryptedLogFileTool.read_log_entries(self.samplePath, badKey, defaultValue="failure") == "failure"
            assert EncryptedLogFileTool.read_log_summary(self.samplePath, badKey) is False

    def test_read_log_summary(self):
        for day, level in [(2, "INFO"), (3, "ERROR"), (1, "INFO")]:
            assert EncryptedLogFileTool.append_log_entry(self.samplePath, "message", SECRET_KEY, level=level, entryDatetime=datetime(2026, 1, day, tzinfo=timezone.utc)) == True
        with open(self.samplePath, "ab") as fileHandle:
            fileHandle.write(b"\n\r\ndamaged line\n")

        assert EncryptedLogFileTool.read_log_summary(self.samplePath, SECRET_KEY) == {
            "entryCount": 3,
            "damagedLineCount": 1,
            "levelCounts": {"DEBUG": 0, "INFO": 2, "WARNING": 0, "ERROR": 1, "CRITICAL": 0},
            "firstDatetime": datetime(2026, 1, 1, tzinfo=timezone.utc),
            "lastDatetime": datetime(2026, 1, 3, tzinfo=timezone.utc)
        }
