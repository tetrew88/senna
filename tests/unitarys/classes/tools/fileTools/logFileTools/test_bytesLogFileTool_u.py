"""extra import"""
import json
import os
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.logFileTools.bytesLogFileTool import *

class Test_bytesLogFileTool_u(unittest.TestCase):
    """
        testing class of the BytesLogFileTool

            attribute:
                bytesLogFileTool: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        check methods:
                            check_attribute_type_conformity

                        init methods:
                            __init_from_dict__
                            __init_from_json__
                            __init_from_bytes__

                        entry methods:
                            create_log_entry
                            convert_log_entry_to_line
                            convert_line_to_log_entry

                        read methods:
                            read_log_entries
                            read_log_summary

                        write methods:
                            append_log_entry

                        methods of the format:
                            escape_log_bytes
                            unescape_log_bytes
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.bytesLogFileTool = BytesLogFileTool(
            id=1,
            toolId=10,
            toolType="bytesLogFileTool",
            toolName="BytesLogFileTool",
            toolVersion="1.0.0",
            toolConfig={"chunkSize": 8192},
            readOnly=False,
            classType="BytesLogFileTool",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileTool",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["bytesLogFileToolTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )
        self.tempDir = tempfile.TemporaryDirectory()
        self.sampleFile = str(Path(self.tempDir.name) / "sample.log")

    def tearDown(self):
        self.tempDir.cleanup()

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesLogFileTool, BytesLogFileTool)
        assert isinstance(self.bytesLogFileTool, BytesFileTool)
        assert isinstance(self.bytesLogFileTool, LogFileTool)
        assert isinstance(self.bytesLogFileTool, FileTool)
        assert isinstance(self.bytesLogFileTool, Tool)
        assert isinstance(self.bytesLogFileTool, MainClass)

        assert self.bytesLogFileTool.toolType == "bytesLogFileTool"
        assert self.bytesLogFileTool.toolName == "BytesLogFileTool"
        assert self.bytesLogFileTool.classType == "BytesLogFileTool"
        assert self.bytesLogFileTool.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultTool = BytesLogFileTool(readOnly=False)
        assert defaultTool.toolId == 6
        assert defaultTool.toolType == "bytesLogFileTool"
        assert defaultTool.toolName == "BytesLogFileTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTool(toolId="bad_int")

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileTool.to_dict()
        createdTool = BytesLogFileTool.__init_from_dict__(validDict)

        assert isinstance(createdTool, BytesLogFileTool)
        assert isinstance(createdTool, Tool)
        assert createdTool.uuid == self.bytesLogFileTool.uuid
        assert createdTool.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileTool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileTool.__init_from_dict__({"toolId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdTool = BytesLogFileTool.__init_from_json__(self.bytesLogFileTool.to_json())
        assert isinstance(createdTool, BytesLogFileTool)
        assert createdTool.uuid == self.bytesLogFileTool.uuid
        with self.assertRaises(TypeError):
            BytesLogFileTool.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdTool = BytesLogFileTool.__init_from_bytes__(self.bytesLogFileTool.to_bytes())
        assert isinstance(createdTool, BytesLogFileTool)
        assert createdTool.uuid == self.bytesLogFileTool.uuid
        with self.assertRaises(TypeError):
            BytesLogFileTool.__init_from_bytes__(False)

    def test_create_log_entry(self):
        entryDatetime = datetime(2026, 1, 2, 3, 4, 5, 6, tzinfo=timezone.utc)
        entry = BytesLogFileTool.create_log_entry(b"message", level="error", sourceName="scanner", entryDatetime=entryDatetime)
        assert entry["datetime"] == entryDatetime
        assert entry["level"] == "ERROR"
        assert entry["sourceName"] == "scanner"
        assert entry["message"] == b"message"

        with freeze_time("2026-01-01 10:00:00"):
            defaultEntry = BytesLogFileTool.create_log_entry(b"")
        assert defaultEntry["datetime"] == datetime(2026, 1, 1, 10, 0, 0, tzinfo=timezone.utc)
        assert defaultEntry["level"] == "INFO"
        assert defaultEntry["sourceName"] == "senna core"
        assert defaultEntry["message"] == b""

        for badMessage in ("text", None, 123, ["message"]):
            assert BytesLogFileTool.create_log_entry(badMessage) is False
        for badLevel in ("UNKNOWN", "", None, 2):
            assert BytesLogFileTool.create_log_entry(b"message", level=badLevel) is False
        assert BytesLogFileTool.create_log_entry(b"message", sourceName=None) is False
        assert BytesLogFileTool.create_log_entry(b"message", entryDatetime="2026-01-01") is False

    def test_convert_log_entry(self):
        for message in (b"message", b"", b"two\nlines", b"a\r\nb\tc", b"C:\\new\\table\\root", b"\\\\n\\\n", b" spaces "):
            entry = BytesLogFileTool.create_log_entry(message, level="WARNING", sourceName="source\twith\nall\\n")
            line = BytesLogFileTool.convert_log_entry_to_line(entry)

            assert isinstance(line, bytes)
            assert line.endswith(b"\n")
            assert line.count(b"\n") == 1
            assert BytesLogFileTool.convert_line_to_log_entry(line.removesuffix(b"\n")) == entry

        for badEntry in (False, None, {}, {"message": b"message"}, "entry"):
            assert BytesLogFileTool.convert_log_entry_to_line(badEntry) is False

        badEntry = BytesLogFileTool.create_log_entry(b"message")
        badEntry["level"] = "UNKNOWN"
        assert BytesLogFileTool.convert_log_entry_to_line(badEntry) is False

        for damagedLine in (b"", b"text", b"\xff\xfe", b"\t\t\t", b"a\tb\tc\td", b"{}", b"[]", None):
            assert BytesLogFileTool.convert_line_to_log_entry(damagedLine) is False

    def test_append_and_read_log_entries(self):
        # The file is created by the first entry
        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"first") == True
        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"second\nline", level="error", sourceName="scanner", entryDatetime=datetime(2026, 1, 1, tzinfo=timezone.utc)) == True

        entries = BytesLogFileTool.read_log_entries(self.sampleFile)
        assert [entry["message"] for entry in entries] == [b"first", b"second\nline"]
        assert entries[1]["level"] == "ERROR"
        assert entries[1]["sourceName"] == "scanner"
        assert entries[1]["datetime"] == datetime(2026, 1, 1, tzinfo=timezone.utc)

        assert BytesLogFileTool.append_log_entry(self.sampleFile, "text") == False
        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"message", level="UNKNOWN") == False
        assert len(BytesLogFileTool.read_log_entries(self.sampleFile)) == 2

    def test_append_log_entry_never_reads_the_log_again(self):
        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"first") == True
        contentBefore = Path(self.sampleFile).read_bytes()

        with mock.patch.object(Path, "read_text", side_effect=AssertionError("read")):
            with mock.patch.object(Path, "read_bytes", side_effect=AssertionError("read")):
                with mock.patch.object(Path, "write_bytes", side_effect=AssertionError("written")):
                    assert BytesLogFileTool.append_log_entry(self.sampleFile, b"second") == True

        assert Path(self.sampleFile).read_bytes().startswith(contentBefore)

    def test_append_log_entry_after_a_cut_line(self):
        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"first") == True
        with open(self.sampleFile, "ab") as fileHandle:
            fileHandle.write(b"cut li")

        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"second") == True
        assert [entry["message"] for entry in BytesLogFileTool.read_log_entries(self.sampleFile)] == [b"first", b"second"]
        assert BytesLogFileTool.read_log_summary(self.sampleFile)["damagedLineCount"] == 1

    def test_append_log_entry_failure(self):
        missingDirectoryFile = str(Path(self.tempDir.name) / "missing" / "sample.log")
        assert BytesLogFileTool.append_log_entry(missingDirectoryFile, b"message") == False
        for badPath in (self.tempDir.name, "", "   ", 123, None):
            assert BytesLogFileTool.append_log_entry(badPath, b"message") == False

        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"first") == True
        content = Path(self.sampleFile).read_bytes()

        with mock.patch.object(Path, "open", side_effect=PermissionError("denied")):
            assert BytesLogFileTool.append_log_entry(self.sampleFile, b"second") == False
        assert Path(self.sampleFile).read_bytes() == content

    def test_read_log_entries_filters(self):
        for number, level in enumerate(["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"], start=1):
            assert BytesLogFileTool.append_log_entry(self.sampleFile, b"message " + level.encode(BYTES_ENCODING), level=level, sourceName=f"source{number % 2}", entryDatetime=datetime(2026, 1, number, tzinfo=timezone.utc)) == True

        def read_days(**filters):
            return [entry["datetime"].day for entry in BytesLogFileTool.read_log_entries(self.sampleFile, **filters)]

        assert read_days() == [1, 2, 3, 4, 5]
        assert read_days(minimumLevel="warning") == [3, 4, 5]
        assert read_days(startDatetime=datetime(2026, 1, 2, tzinfo=timezone.utc)) == [2, 3, 4, 5]
        assert read_days(endDatetime=datetime(2026, 1, 2, tzinfo=timezone.utc)) == [1, 2]
        assert read_days(startDatetime=datetime(2026, 1, 2, tzinfo=timezone.utc), endDatetime=datetime(2026, 1, 4, tzinfo=timezone.utc)) == [2, 3, 4]
        assert read_days(sourceName="source1") == [1, 3, 5]
        assert read_days(searchedMessage=b"ERROR") == [4]
        assert read_days(maxEntries=2) == [4, 5]
        assert read_days(sourceName="source1", maxEntries=2) == [3, 5]
        assert read_days(maxEntries=100) == [1, 2, 3, 4, 5]
        assert read_days(searchedMessage=b"nothing") == []

        for badFilter in ({"minimumLevel": "UNKNOWN"}, {"minimumLevel": None}, {"startDatetime": "2026"}, {"endDatetime": 2026}, {"sourceName": 1}, {"searchedMessage": "text"}, {"maxEntries": -1}, {"maxEntries": "2"}):
            assert BytesLogFileTool.read_log_entries(self.sampleFile, **badFilter) is False
            assert BytesLogFileTool.read_log_entries(self.sampleFile, defaultValue=None, **badFilter) is None

    def test_read_log_entries_failure(self):
        for badPath in (self.sampleFile, self.tempDir.name, "", 123):
            assert BytesLogFileTool.read_log_entries(badPath) is False
            assert BytesLogFileTool.read_log_summary(badPath) is False

        # An empty log is not a failure
        Path(self.sampleFile).write_bytes(b"")
        assert BytesLogFileTool.read_log_entries(self.sampleFile) == []
        assert BytesLogFileTool.read_log_summary(self.sampleFile)["entryCount"] == 0

        with mock.patch.object(Path, "open", side_effect=PermissionError("denied")):
            assert BytesLogFileTool.read_log_entries(self.sampleFile) is False
            assert BytesLogFileTool.read_log_entries(self.sampleFile, defaultValue="failure") == "failure"
            assert BytesLogFileTool.read_log_summary(self.sampleFile) is False

    def test_read_log_summary(self):
        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"b", level="INFO", entryDatetime=datetime(2026, 1, 2, tzinfo=timezone.utc)) == True
        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"c", level="ERROR", entryDatetime=datetime(2026, 1, 3, tzinfo=timezone.utc)) == True
        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"a", level="INFO", entryDatetime=datetime(2026, 1, 1, tzinfo=timezone.utc)) == True
        with open(self.sampleFile, "ab") as fileHandle:
            fileHandle.write(b"\n\r\ndamaged \xff line\n")

        assert BytesLogFileTool.read_log_summary(self.sampleFile) == {
            "entryCount": 3,
            "damagedLineCount": 1,
            "levelCounts": {"DEBUG": 0, "INFO": 2, "WARNING": 0, "ERROR": 1, "CRITICAL": 0},
            "firstDatetime": datetime(2026, 1, 1, tzinfo=timezone.utc),
            "lastDatetime": datetime(2026, 1, 3, tzinfo=timezone.utc)
        }

    def test_log_saved_by_a_windows_editor(self):
        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"first") == True
        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"second") == True
        content = Path(self.sampleFile).read_bytes()
        Path(self.sampleFile).write_bytes(b"\xef\xbb\xbf" + content.replace(b"\n", b"\r\n"))

        assert [entry["message"] for entry in BytesLogFileTool.read_log_entries(self.sampleFile)] == [b"first", b"second"]
        assert BytesLogFileTool.read_log_summary(self.sampleFile)["damagedLineCount"] == 0

    def test_bytes_log_line_format(self):
        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"\x00\xff\n", sourceName="été", entryDatetime=datetime(2026, 1, 2, 3, 4, 5, tzinfo=timezone.utc)) == True
        assert Path(self.sampleFile).read_bytes() == b"2026-01-02T03:04:05.000000+00:00\tINFO\t" + "été".encode(BYTES_ENCODING) + b"\t\x00\xff\\n\n"

    def test_escape_and_unescape_log_bytes(self):
        assert BytesLogFileTool.escape_log_bytes(b"a\nb\rc\td\\e") == b"a\\nb\\rc\\td\\\\e"
        for content in (b"", bytes(range(256)), b"\\n", b"\\\n", b"\\\\n", b"\\\\\n", bytes(range(255, -1, -1)) * 3):
            escapedContent = BytesLogFileTool.escape_log_bytes(content)
            assert b"\n" not in escapedContent and b"\r" not in escapedContent and b"\t" not in escapedContent
            assert BytesLogFileTool.unescape_log_bytes(escapedContent) == content

    def test_bytes_log_same_format_as_text_log(self):
        # A bytes log is readable by the LogFileTool when all its messages are text
        assert BytesLogFileTool.append_log_entry(self.sampleFile, "été\n".encode(BYTES_ENCODING)) == True
        assert LogFileTool.read_log_entries(self.sampleFile)[0]["message"] == "été\n"

        assert BytesLogFileTool.append_log_entry(self.sampleFile, b"\xff\xfe") == True
        assert LogFileTool.read_log_summary(self.sampleFile)["damagedLineCount"] == 1
        assert BytesLogFileTool.read_log_summary(self.sampleFile)["damagedLineCount"] == 0
