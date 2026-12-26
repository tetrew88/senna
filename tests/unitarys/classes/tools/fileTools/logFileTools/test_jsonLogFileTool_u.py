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
from classes.tools.fileTools.logFileTools.jsonLogFileTool import *

class Test_jsonLogFileTool_u(unittest.TestCase):
    """
        testing class of the JsonLogFileTool

            attribute:
                jsonLogFileTool: class to test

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
                            extraData
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.jsonLogFileTool = JsonLogFileTool(
            id=1,
            toolId=10,
            toolType="jsonLogFileTool",
            toolName="JsonLogFileTool",
            toolVersion="1.0.0",
            toolConfig={"chunkSize": 8192},
            readOnly=False,
            classType="JsonLogFileTool",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileTool",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["jsonLogFileToolTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )
        self.tempDir = tempfile.TemporaryDirectory()
        self.sampleFile = str(Path(self.tempDir.name) / "sample.jsonl")

    def tearDown(self):
        self.tempDir.cleanup()

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileTool, JsonLogFileTool)
        assert isinstance(self.jsonLogFileTool, JsonFileTool)
        assert isinstance(self.jsonLogFileTool, LogFileTool)
        assert isinstance(self.jsonLogFileTool, FileTool)
        assert isinstance(self.jsonLogFileTool, Tool)
        assert isinstance(self.jsonLogFileTool, MainClass)

        assert self.jsonLogFileTool.toolType == "jsonLogFileTool"
        assert self.jsonLogFileTool.toolName == "JsonLogFileTool"
        assert self.jsonLogFileTool.classType == "JsonLogFileTool"
        assert self.jsonLogFileTool.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultTool = JsonLogFileTool(readOnly=False)
        assert defaultTool.toolId == 5
        assert defaultTool.toolType == "jsonLogFileTool"
        assert defaultTool.toolName == "JsonLogFileTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTool(toolId="bad_int")

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileTool.to_dict()
        createdTool = JsonLogFileTool.__init_from_dict__(validDict)

        assert isinstance(createdTool, JsonLogFileTool)
        assert isinstance(createdTool, Tool)
        assert createdTool.uuid == self.jsonLogFileTool.uuid
        assert createdTool.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileTool.__init_from_dict__({"toolId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdTool = JsonLogFileTool.__init_from_json__(self.jsonLogFileTool.to_json())
        assert isinstance(createdTool, JsonLogFileTool)
        assert createdTool.uuid == self.jsonLogFileTool.uuid
        with self.assertRaises(TypeError):
            JsonLogFileTool.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdTool = JsonLogFileTool.__init_from_bytes__(self.jsonLogFileTool.to_bytes())
        assert isinstance(createdTool, JsonLogFileTool)
        assert createdTool.uuid == self.jsonLogFileTool.uuid
        with self.assertRaises(TypeError):
            JsonLogFileTool.__init_from_bytes__(False)

    def test_create_log_entry(self):
        entryDatetime = datetime(2026, 1, 2, 3, 4, 5, 6, tzinfo=timezone.utc)
        entry = JsonLogFileTool.create_log_entry("message", level="error", sourceName="scanner", entryDatetime=entryDatetime)
        assert entry["datetime"] == entryDatetime
        assert entry["level"] == "ERROR"
        assert entry["sourceName"] == "scanner"
        assert entry["message"] == "message"

        with freeze_time("2026-01-01 10:00:00"):
            defaultEntry = JsonLogFileTool.create_log_entry("")
        assert defaultEntry["datetime"] == datetime(2026, 1, 1, 10, 0, 0, tzinfo=timezone.utc)
        assert defaultEntry["level"] == "INFO"
        assert defaultEntry["sourceName"] == "senna core"
        assert defaultEntry["message"] == ""

        for badMessage in (b"bytes", None, 123, ["message"]):
            assert JsonLogFileTool.create_log_entry(badMessage) is False
        for badLevel in ("UNKNOWN", "", None, 2):
            assert JsonLogFileTool.create_log_entry("message", level=badLevel) is False
        assert JsonLogFileTool.create_log_entry("message", sourceName=None) is False
        assert JsonLogFileTool.create_log_entry("message", entryDatetime="2026-01-01") is False

    def test_convert_log_entry(self):
        for message in ("message", "", "two\nlines", "a\r\nb\tc", "C:\\new\\table\\root", "\\\\n\\\n", " spaces "):
            entry = JsonLogFileTool.create_log_entry(message, level="WARNING", sourceName="source\twith\nall\\n")
            line = JsonLogFileTool.convert_log_entry_to_line(entry)

            assert isinstance(line, bytes)
            assert line.endswith(b"\n")
            assert line.count(b"\n") == 1
            assert JsonLogFileTool.convert_line_to_log_entry(line.removesuffix(b"\n")) == entry

        for badEntry in (False, None, {}, {"message": "message"}, "entry"):
            assert JsonLogFileTool.convert_log_entry_to_line(badEntry) is False

        badEntry = JsonLogFileTool.create_log_entry("message")
        badEntry["level"] = "UNKNOWN"
        assert JsonLogFileTool.convert_log_entry_to_line(badEntry) is False

        for damagedLine in (b"", b"text", b"\xff\xfe", b"\t\t\t", b"a\tb\tc\td", b"{}", b"[]", None):
            assert JsonLogFileTool.convert_line_to_log_entry(damagedLine) is False

    def test_append_and_read_log_entries(self):
        # The file is created by the first entry
        assert JsonLogFileTool.append_log_entry(self.sampleFile, "first") == True
        assert JsonLogFileTool.append_log_entry(self.sampleFile, "second\nline", level="error", sourceName="scanner", entryDatetime=datetime(2026, 1, 1, tzinfo=timezone.utc)) == True

        entries = JsonLogFileTool.read_log_entries(self.sampleFile)
        assert [entry["message"] for entry in entries] == ["first", "second\nline"]
        assert entries[1]["level"] == "ERROR"
        assert entries[1]["sourceName"] == "scanner"
        assert entries[1]["datetime"] == datetime(2026, 1, 1, tzinfo=timezone.utc)

        assert JsonLogFileTool.append_log_entry(self.sampleFile, b"bytes") == False
        assert JsonLogFileTool.append_log_entry(self.sampleFile, "message", level="UNKNOWN") == False
        assert len(JsonLogFileTool.read_log_entries(self.sampleFile)) == 2

    def test_append_log_entry_never_reads_the_log_again(self):
        assert JsonLogFileTool.append_log_entry(self.sampleFile, "first") == True
        contentBefore = Path(self.sampleFile).read_bytes()

        with mock.patch.object(Path, "read_text", side_effect=AssertionError("read")):
            with mock.patch.object(Path, "read_bytes", side_effect=AssertionError("read")):
                with mock.patch.object(Path, "write_bytes", side_effect=AssertionError("written")):
                    assert JsonLogFileTool.append_log_entry(self.sampleFile, "second") == True

        assert Path(self.sampleFile).read_bytes().startswith(contentBefore)

    def test_append_log_entry_after_a_cut_line(self):
        assert JsonLogFileTool.append_log_entry(self.sampleFile, "first") == True
        with open(self.sampleFile, "ab") as fileHandle:
            fileHandle.write(b"cut li")

        assert JsonLogFileTool.append_log_entry(self.sampleFile, "second") == True
        assert [entry["message"] for entry in JsonLogFileTool.read_log_entries(self.sampleFile)] == ["first", "second"]
        assert JsonLogFileTool.read_log_summary(self.sampleFile)["damagedLineCount"] == 1

    def test_append_log_entry_failure(self):
        missingDirectoryFile = str(Path(self.tempDir.name) / "missing" / "sample.jsonl")
        assert JsonLogFileTool.append_log_entry(missingDirectoryFile, "message") == False
        for badPath in (self.tempDir.name, "", "   ", 123, None):
            assert JsonLogFileTool.append_log_entry(badPath, "message") == False

        assert JsonLogFileTool.append_log_entry(self.sampleFile, "first") == True
        content = Path(self.sampleFile).read_bytes()

        with mock.patch.object(Path, "open", side_effect=PermissionError("denied")):
            assert JsonLogFileTool.append_log_entry(self.sampleFile, "second") == False
        assert Path(self.sampleFile).read_bytes() == content

    def test_read_log_entries_filters(self):
        for number, level in enumerate(["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"], start=1):
            assert JsonLogFileTool.append_log_entry(self.sampleFile, "message " + level, level=level, sourceName=f"source{number % 2}", entryDatetime=datetime(2026, 1, number, tzinfo=timezone.utc)) == True

        def read_days(**filters):
            return [entry["datetime"].day for entry in JsonLogFileTool.read_log_entries(self.sampleFile, **filters)]

        assert read_days() == [1, 2, 3, 4, 5]
        assert read_days(minimumLevel="warning") == [3, 4, 5]
        assert read_days(startDatetime=datetime(2026, 1, 2, tzinfo=timezone.utc)) == [2, 3, 4, 5]
        assert read_days(endDatetime=datetime(2026, 1, 2, tzinfo=timezone.utc)) == [1, 2]
        assert read_days(startDatetime=datetime(2026, 1, 2, tzinfo=timezone.utc), endDatetime=datetime(2026, 1, 4, tzinfo=timezone.utc)) == [2, 3, 4]
        assert read_days(sourceName="source1") == [1, 3, 5]
        assert read_days(searchedMessage="ERROR") == [4]
        assert read_days(maxEntries=2) == [4, 5]
        assert read_days(sourceName="source1", maxEntries=2) == [3, 5]
        assert read_days(maxEntries=100) == [1, 2, 3, 4, 5]
        assert read_days(searchedMessage="nothing") == []

        for badFilter in ({"minimumLevel": "UNKNOWN"}, {"minimumLevel": None}, {"startDatetime": "2026"}, {"endDatetime": 2026}, {"sourceName": 1}, {"searchedMessage": b"bytes"}, {"maxEntries": -1}, {"maxEntries": "2"}):
            assert JsonLogFileTool.read_log_entries(self.sampleFile, **badFilter) is False
            assert JsonLogFileTool.read_log_entries(self.sampleFile, defaultValue=None, **badFilter) is None

    def test_read_log_entries_failure(self):
        for badPath in (self.sampleFile, self.tempDir.name, "", 123):
            assert JsonLogFileTool.read_log_entries(badPath) is False
            assert JsonLogFileTool.read_log_summary(badPath) is False

        # An empty log is not a failure
        Path(self.sampleFile).write_bytes(b"")
        assert JsonLogFileTool.read_log_entries(self.sampleFile) == []
        assert JsonLogFileTool.read_log_summary(self.sampleFile)["entryCount"] == 0

        with mock.patch.object(Path, "open", side_effect=PermissionError("denied")):
            assert JsonLogFileTool.read_log_entries(self.sampleFile) is False
            assert JsonLogFileTool.read_log_entries(self.sampleFile, defaultValue="failure") == "failure"
            assert JsonLogFileTool.read_log_summary(self.sampleFile) is False

    def test_read_log_summary(self):
        assert JsonLogFileTool.append_log_entry(self.sampleFile, "b", level="INFO", entryDatetime=datetime(2026, 1, 2, tzinfo=timezone.utc)) == True
        assert JsonLogFileTool.append_log_entry(self.sampleFile, "c", level="ERROR", entryDatetime=datetime(2026, 1, 3, tzinfo=timezone.utc)) == True
        assert JsonLogFileTool.append_log_entry(self.sampleFile, "a", level="INFO", entryDatetime=datetime(2026, 1, 1, tzinfo=timezone.utc)) == True
        with open(self.sampleFile, "ab") as fileHandle:
            fileHandle.write(b"\n\r\ndamaged \xff line\n")

        assert JsonLogFileTool.read_log_summary(self.sampleFile) == {
            "entryCount": 3,
            "damagedLineCount": 1,
            "levelCounts": {"DEBUG": 0, "INFO": 2, "WARNING": 0, "ERROR": 1, "CRITICAL": 0},
            "firstDatetime": datetime(2026, 1, 1, tzinfo=timezone.utc),
            "lastDatetime": datetime(2026, 1, 3, tzinfo=timezone.utc)
        }

    def test_log_saved_by_a_windows_editor(self):
        assert JsonLogFileTool.append_log_entry(self.sampleFile, "first") == True
        assert JsonLogFileTool.append_log_entry(self.sampleFile, "second") == True
        content = Path(self.sampleFile).read_bytes()
        Path(self.sampleFile).write_bytes(b"\xef\xbb\xbf" + content.replace(b"\n", b"\r\n"))

        assert [entry["message"] for entry in JsonLogFileTool.read_log_entries(self.sampleFile)] == ["first", "second"]
        assert JsonLogFileTool.read_log_summary(self.sampleFile)["damagedLineCount"] == 0

    def test_json_log_line_format(self):
        assert JsonLogFileTool.append_log_entry(self.sampleFile, "été", entryDatetime=datetime(2026, 1, 2, 3, 4, 5, tzinfo=timezone.utc), extraData={"count": 2}) == True
        content = Path(self.sampleFile).read_bytes().decode(BYTES_ENCODING)
        assert content == '{"datetime": "2026-01-02T03:04:05.000000+00:00", "level": "INFO", "sourceName": "senna core", "message": "été", "extraData": {"count": 2}}\n'

        # One json object by line: the complete file is not a json document as soon as there are two entries
        assert JsonLogFileTool.append_log_entry(self.sampleFile, "second") == True
        assert JsonLogFileTool.is_json_file(self.sampleFile) == False
        assert len(JsonLogFileTool.read_log_entries(self.sampleFile)) == 2

    def test_json_log_extraData(self):
        extraData = {"user": {"id": 1}, "list": [1, 2]}
        entry = JsonLogFileTool.create_log_entry("message", extraData=extraData)
        extraData["user"]["id"] = 2
        assert entry["extraData"] == {"user": {"id": 1}, "list": [1, 2]}
        assert JsonLogFileTool.create_log_entry("message")["extraData"] == {}

        for badExtraData in ([], "text", {1: "value"}):
            assert JsonLogFileTool.create_log_entry("message", extraData=badExtraData) is False
        assert JsonLogFileTool.create_log_entry("message", extraData={"generator": (number for number in [])}) is False

        # A value without standard json is refused, nothing is written
        for badValue in (float("nan"), float("inf"), object(), b"bytes"):
            assert JsonLogFileTool.append_log_entry(self.sampleFile, "message", extraData={"value": badValue}) == False
        assert JsonLogFileTool.file_exists(self.sampleFile) == False

    def test_json_log_damaged_lines(self):
        validLine = b'{"datetime": "2026-01-01T00:00:00", "level": "info", "sourceName": "other", "message": "valid", "added": 1}'
        assert JsonLogFileTool.convert_line_to_log_entry(validLine)["extraData"] == {}
        assert JsonLogFileTool.convert_line_to_log_entry(validLine)["level"] == "INFO"

        for old, new in ((b'"valid"', b"1"), (b'"valid"', b"NaN"), (b'"info"', b'"other"'), (b"2026-01-01", b"yesterday"), (b'"added": 1', b'"extraData": []'), (b'"message"', b'"text"'), (b"}", b"")):
            assert JsonLogFileTool.convert_line_to_log_entry(validLine.replace(old, new)) is False
