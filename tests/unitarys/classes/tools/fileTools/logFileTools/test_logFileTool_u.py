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
from classes.tools.fileTools.logFileTools.logFileTool import *

class Test_logFileTool_u(unittest.TestCase):
    """
        testing class of the LogFileTool

            attribute:
                logFileTool: class to test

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
                            check_log_level_conformity
                            normalize_log_datetime
                            escape_log_text
                            unescape_log_text
                            clean_log_line
                            is_log_entry_wanted
                            search_log_entries
                            summarize_log_file
                            append_log_line
                            is_log_rotation_needed
                            get_log_archive_path
                            get_log_archives
                            rotate_log_file
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.logFileTool = LogFileTool(
            id=1,
            toolId=10,
            toolType="logFileTool",
            toolName="LogFileTool",
            toolVersion="1.0.0",
            toolConfig={"chunkSize": 8192},
            readOnly=False,
            classType="LogFileTool",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileTool",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["logFileToolTag"],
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
        assert isinstance(self.logFileTool, LogFileTool)
        assert isinstance(self.logFileTool, FileTool)
        assert isinstance(self.logFileTool, Tool)
        assert isinstance(self.logFileTool, MainClass)

        assert self.logFileTool.toolType == "logFileTool"
        assert self.logFileTool.toolName == "LogFileTool"
        assert self.logFileTool.classType == "LogFileTool"
        assert self.logFileTool.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultTool = LogFileTool(readOnly=False)
        assert defaultTool.toolId == 4
        assert defaultTool.toolType == "logFileTool"
        assert defaultTool.toolName == "LogFileTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            LogFileTool(toolId="bad_int")

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileTool.to_dict()
        createdTool = LogFileTool.__init_from_dict__(validDict)

        assert isinstance(createdTool, LogFileTool)
        assert isinstance(createdTool, Tool)
        assert createdTool.uuid == self.logFileTool.uuid
        assert createdTool.isConform == True

        with self.assertRaises(TypeError):
            LogFileTool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileTool.__init_from_dict__({"toolId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdTool = LogFileTool.__init_from_json__(self.logFileTool.to_json())
        assert isinstance(createdTool, LogFileTool)
        assert createdTool.uuid == self.logFileTool.uuid
        with self.assertRaises(TypeError):
            LogFileTool.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdTool = LogFileTool.__init_from_bytes__(self.logFileTool.to_bytes())
        assert isinstance(createdTool, LogFileTool)
        assert createdTool.uuid == self.logFileTool.uuid
        with self.assertRaises(TypeError):
            LogFileTool.__init_from_bytes__(False)

    def test_create_log_entry(self):
        entryDatetime = datetime(2026, 1, 2, 3, 4, 5, 6, tzinfo=timezone.utc)
        entry = LogFileTool.create_log_entry("message", level="error", sourceName="scanner", entryDatetime=entryDatetime)
        assert entry["datetime"] == entryDatetime
        assert entry["level"] == "ERROR"
        assert entry["sourceName"] == "scanner"
        assert entry["message"] == "message"

        with freeze_time("2026-01-01 10:00:00"):
            defaultEntry = LogFileTool.create_log_entry("")
        assert defaultEntry["datetime"] == datetime(2026, 1, 1, 10, 0, 0, tzinfo=timezone.utc)
        assert defaultEntry["level"] == "INFO"
        assert defaultEntry["sourceName"] == "senna core"
        assert defaultEntry["message"] == ""

        for badMessage in (b"bytes", None, 123, ["message"]):
            assert LogFileTool.create_log_entry(badMessage) is False
        for badLevel in ("UNKNOWN", "", None, 2):
            assert LogFileTool.create_log_entry("message", level=badLevel) is False
        assert LogFileTool.create_log_entry("message", sourceName=None) is False
        assert LogFileTool.create_log_entry("message", entryDatetime="2026-01-01") is False

    def test_convert_log_entry(self):
        for message in ("message", "", "two\nlines", "a\r\nb\tc", "C:\\new\\table\\root", "\\\\n\\\n", " spaces "):
            entry = LogFileTool.create_log_entry(message, level="WARNING", sourceName="source\twith\nall\\n")
            line = LogFileTool.convert_log_entry_to_line(entry)

            assert isinstance(line, bytes)
            assert line.endswith(b"\n")
            assert line.count(b"\n") == 1
            assert LogFileTool.convert_line_to_log_entry(line.removesuffix(b"\n")) == entry

        for badEntry in (False, None, {}, {"message": "message"}, "entry"):
            assert LogFileTool.convert_log_entry_to_line(badEntry) is False

        badEntry = LogFileTool.create_log_entry("message")
        badEntry["level"] = "UNKNOWN"
        assert LogFileTool.convert_log_entry_to_line(badEntry) is False

        for damagedLine in (b"", b"text", b"\xff\xfe", b"\t\t\t", b"a\tb\tc\td", b"{}", b"[]", None):
            assert LogFileTool.convert_line_to_log_entry(damagedLine) is False

    def test_append_and_read_log_entries(self):
        # The file is created by the first entry
        assert LogFileTool.append_log_entry(self.sampleFile, "first") == True
        assert LogFileTool.append_log_entry(self.sampleFile, "second\nline", level="error", sourceName="scanner", entryDatetime=datetime(2026, 1, 1, tzinfo=timezone.utc)) == True

        entries = LogFileTool.read_log_entries(self.sampleFile)
        assert [entry["message"] for entry in entries] == ["first", "second\nline"]
        assert entries[1]["level"] == "ERROR"
        assert entries[1]["sourceName"] == "scanner"
        assert entries[1]["datetime"] == datetime(2026, 1, 1, tzinfo=timezone.utc)

        assert LogFileTool.append_log_entry(self.sampleFile, b"bytes") == False
        assert LogFileTool.append_log_entry(self.sampleFile, "message", level="UNKNOWN") == False
        assert len(LogFileTool.read_log_entries(self.sampleFile)) == 2

    def test_append_log_entry_never_reads_the_log_again(self):
        assert LogFileTool.append_log_entry(self.sampleFile, "first") == True
        contentBefore = Path(self.sampleFile).read_bytes()

        with mock.patch.object(Path, "read_text", side_effect=AssertionError("read")):
            with mock.patch.object(Path, "read_bytes", side_effect=AssertionError("read")):
                with mock.patch.object(Path, "write_bytes", side_effect=AssertionError("written")):
                    assert LogFileTool.append_log_entry(self.sampleFile, "second") == True

        assert Path(self.sampleFile).read_bytes().startswith(contentBefore)

    def test_append_log_entry_after_a_cut_line(self):
        assert LogFileTool.append_log_entry(self.sampleFile, "first") == True
        with open(self.sampleFile, "ab") as fileHandle:
            fileHandle.write(b"cut li")

        assert LogFileTool.append_log_entry(self.sampleFile, "second") == True
        assert [entry["message"] for entry in LogFileTool.read_log_entries(self.sampleFile)] == ["first", "second"]
        assert LogFileTool.read_log_summary(self.sampleFile)["damagedLineCount"] == 1

    def test_append_log_entry_failure(self):
        missingDirectoryFile = str(Path(self.tempDir.name) / "missing" / "sample.log")
        assert LogFileTool.append_log_entry(missingDirectoryFile, "message") == False
        for badPath in (self.tempDir.name, "", "   ", 123, None):
            assert LogFileTool.append_log_entry(badPath, "message") == False

        assert LogFileTool.append_log_entry(self.sampleFile, "first") == True
        content = Path(self.sampleFile).read_bytes()

        with mock.patch.object(Path, "open", side_effect=PermissionError("denied")):
            assert LogFileTool.append_log_entry(self.sampleFile, "second") == False
        assert Path(self.sampleFile).read_bytes() == content

    def test_read_log_entries_filters(self):
        for number, level in enumerate(["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"], start=1):
            assert LogFileTool.append_log_entry(self.sampleFile, "message " + level, level=level, sourceName=f"source{number % 2}", entryDatetime=datetime(2026, 1, number, tzinfo=timezone.utc)) == True

        def read_days(**filters):
            return [entry["datetime"].day for entry in LogFileTool.read_log_entries(self.sampleFile, **filters)]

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
            assert LogFileTool.read_log_entries(self.sampleFile, **badFilter) is False
            assert LogFileTool.read_log_entries(self.sampleFile, defaultValue=None, **badFilter) is None

    def test_read_log_entries_failure(self):
        for badPath in (self.sampleFile, self.tempDir.name, "", 123):
            assert LogFileTool.read_log_entries(badPath) is False
            assert LogFileTool.read_log_summary(badPath) is False

        # An empty log is not a failure
        Path(self.sampleFile).write_bytes(b"")
        assert LogFileTool.read_log_entries(self.sampleFile) == []
        assert LogFileTool.read_log_summary(self.sampleFile)["entryCount"] == 0

        with mock.patch.object(Path, "open", side_effect=PermissionError("denied")):
            assert LogFileTool.read_log_entries(self.sampleFile) is False
            assert LogFileTool.read_log_entries(self.sampleFile, defaultValue="failure") == "failure"
            assert LogFileTool.read_log_summary(self.sampleFile) is False

    def test_read_log_summary(self):
        assert LogFileTool.append_log_entry(self.sampleFile, "b", level="INFO", entryDatetime=datetime(2026, 1, 2, tzinfo=timezone.utc)) == True
        assert LogFileTool.append_log_entry(self.sampleFile, "c", level="ERROR", entryDatetime=datetime(2026, 1, 3, tzinfo=timezone.utc)) == True
        assert LogFileTool.append_log_entry(self.sampleFile, "a", level="INFO", entryDatetime=datetime(2026, 1, 1, tzinfo=timezone.utc)) == True
        with open(self.sampleFile, "ab") as fileHandle:
            fileHandle.write(b"\n\r\ndamaged \xff line\n")

        assert LogFileTool.read_log_summary(self.sampleFile) == {
            "entryCount": 3,
            "damagedLineCount": 1,
            "levelCounts": {"DEBUG": 0, "INFO": 2, "WARNING": 0, "ERROR": 1, "CRITICAL": 0},
            "firstDatetime": datetime(2026, 1, 1, tzinfo=timezone.utc),
            "lastDatetime": datetime(2026, 1, 3, tzinfo=timezone.utc)
        }

    def test_log_saved_by_a_windows_editor(self):
        assert LogFileTool.append_log_entry(self.sampleFile, "first") == True
        assert LogFileTool.append_log_entry(self.sampleFile, "second") == True
        content = Path(self.sampleFile).read_bytes()
        Path(self.sampleFile).write_bytes(b"\xef\xbb\xbf" + content.replace(b"\n", b"\r\n"))

        assert [entry["message"] for entry in LogFileTool.read_log_entries(self.sampleFile)] == ["first", "second"]
        assert LogFileTool.read_log_summary(self.sampleFile)["damagedLineCount"] == 0

    def test_check_log_level_conformity(self):
        for level in LOG_LEVELS:
            assert LogFileTool.check_log_level_conformity(level) == True
            assert LogFileTool.check_log_level_conformity(level.lower()) == True
        for badLevel in ("", "UNKNOWN", " INFO", None, 1):
            assert LogFileTool.check_log_level_conformity(badLevel) == False

    def test_normalize_log_datetime(self):
        utcDatetime = datetime(2026, 1, 1, 12, tzinfo=timezone.utc)
        assert LogFileTool.normalize_log_datetime(utcDatetime) == utcDatetime

        # A datetime without timezone is in the local time of the computer
        naiveDatetime = datetime(2026, 1, 1, 12)
        assert LogFileTool.normalize_log_datetime(naiveDatetime) == naiveDatetime.astimezone(timezone.utc)

        # The same moment, in UTC
        awareDatetime = datetime(2026, 1, 1, 12, tzinfo=timezone(timedelta(hours=5)))
        normalizedDatetime = LogFileTool.normalize_log_datetime(awareDatetime)
        assert normalizedDatetime.tzinfo is timezone.utc
        assert normalizedDatetime == awareDatetime

        # Before the first year in UTC
        assert LogFileTool.normalize_log_datetime(datetime(1, 1, 1, tzinfo=timezone(timedelta(hours=23)))) is None
        for badValue in ("2026-01-01", None, 0):
            assert LogFileTool.normalize_log_datetime(badValue) is None

    def test_old_lines_without_timezone(self):
        # The lines written by the old versions of the core were in the local time of the computer
        Path(self.sampleFile).write_bytes(b"2026-01-02T03:04:05.000000\tINFO\tsenna core\told\n")
        newDatetime = datetime(2026, 1, 2, 3, 4, 5).astimezone(timezone.utc) + timedelta(minutes=1)
        assert LogFileTool.append_log_entry(self.sampleFile, "new", entryDatetime=newDatetime) == True

        entries = LogFileTool.read_log_entries(self.sampleFile)
        assert [entry["message"] for entry in entries] == ["old", "new"]
        assert entries[1]["datetime"] - entries[0]["datetime"] == timedelta(minutes=1)

        # The filters accept a local datetime
        assert [entry["message"] for entry in LogFileTool.read_log_entries(self.sampleFile, startDatetime=datetime(2026, 1, 2, 3, 4, 30))] == ["new"]
        assert LogFileTool.is_log_entry_wanted(entries[0], startDatetime=datetime(2026, 1, 2, 3, 4, 30)) == False

    def test_escape_and_unescape_log_text(self):
        assert LogFileTool.escape_log_text("a\nb\rc\td\\e") == "a\\nb\\rc\\td\\\\e"
        for text in ("", "simple", "\n", "\\n", "\\\n", "\\\\n", "\\\\\n", "C:\\new\\table\\root", "é\u2028\x85\x0b"):
            escapedText = LogFileTool.escape_log_text(text)
            assert "\n" not in escapedText and "\r" not in escapedText and "\t" not in escapedText
            assert LogFileTool.unescape_log_text(escapedText) == text

    def test_clean_log_line(self):
        assert LogFileTool.clean_log_line(b"line\n") == b"line"
        assert LogFileTool.clean_log_line(b"line\r\n") == b"line"
        assert LogFileTool.clean_log_line(b"line") == b"line"
        assert LogFileTool.clean_log_line(b"\xef\xbb\xbfline\n") == b"line"
        assert LogFileTool.clean_log_line(b"\n") == b""

    def test_is_log_entry_wanted(self):
        entry = LogFileTool.create_log_entry("message", level="WARNING", sourceName="scanner", entryDatetime=datetime(2026, 1, 2, tzinfo=timezone.utc))
        assert LogFileTool.is_log_entry_wanted(entry) == True
        assert LogFileTool.is_log_entry_wanted(entry, "WARNING", datetime(2026, 1, 2, tzinfo=timezone.utc), datetime(2026, 1, 2, tzinfo=timezone.utc), "scanner", "mess") == True
        assert LogFileTool.is_log_entry_wanted(entry, minimumLevel="ERROR") == False
        assert LogFileTool.is_log_entry_wanted(entry, startDatetime=datetime(2026, 1, 3, tzinfo=timezone.utc)) == False
        assert LogFileTool.is_log_entry_wanted(entry, endDatetime=datetime(2026, 1, 1, tzinfo=timezone.utc)) == False
        assert LogFileTool.is_log_entry_wanted(entry, sourceName="other") == False
        assert LogFileTool.is_log_entry_wanted(entry, searchedMessage="other") == False

    def test_log_line_format(self):
        assert LogFileTool.append_log_entry(self.sampleFile, "message", entryDatetime=datetime(2026, 1, 2, 3, 4, 5, tzinfo=timezone.utc)) == True
        assert Path(self.sampleFile).read_bytes() == b"2026-01-02T03:04:05.000000+00:00\tINFO\tsenna core\tmessage\n"

        # A character who can't be encoded is refused, nothing is written
        assert LogFileTool.append_log_entry(self.sampleFile, "bad \ud800 character") == False
        assert LogFileTool.read_log_summary(self.sampleFile)["entryCount"] == 1

    def test_append_log_line(self):
        assert LogFileTool.append_log_line(self.sampleFile, b"line\n") == True
        for badLine in (b"line", b"two\nlines\n", b"", "line\n", False, None):
            assert LogFileTool.append_log_line(self.sampleFile, badLine) == False
        assert Path(self.sampleFile).read_bytes() == b"line\n"

    def test_append_log_line_disk_full(self):
        Path(self.sampleFile).write_bytes(b"old\n")

        # The disk is full after a part of the line: the part is removed
        def partial_write(line):
            with open(self.sampleFile, "ab") as fileHandle:
                fileHandle.write(line[:1])
            raise OSError("disk full")

        with mock.patch.object(Path, "open") as mockedOpen:
            mockedOpen.return_value.__exit__.return_value = False
            mockedHandle = mockedOpen.return_value.__enter__.return_value
            mockedHandle.seek.return_value = 4
            mockedHandle.read.return_value = b"\n"
            mockedHandle.write.side_effect = partial_write

            assert LogFileTool.append_log_line(self.sampleFile, b"new\n") == False
            assert LogFileTool.get_file_size(self.sampleFile) == 4

            # No exception even if the original size can't be restored
            with mock.patch.object(os, "truncate", side_effect=OSError("denied")):
                assert LogFileTool.append_log_line(self.sampleFile, b"new\n") == False

            # Nothing was written before the failure
            Path(self.sampleFile).unlink()
            mockedHandle.write.side_effect = OSError("disk full")
            assert LogFileTool.append_log_line(self.sampleFile, b"new\n") == False

    def test_is_log_rotation_needed(self):
        Path(self.sampleFile).write_bytes(b"12345")
        assert LogFileTool.is_log_rotation_needed(self.sampleFile, 5) == True
        assert LogFileTool.is_log_rotation_needed(self.sampleFile, 6) == False
        for badSize in (0, -1, "5", None):
            assert LogFileTool.is_log_rotation_needed(self.sampleFile, badSize) == False
        assert LogFileTool.is_log_rotation_needed(str(Path(self.tempDir.name) / "missing.log"), 1) == False

    def test_get_log_archive_path(self):
        directory = Path(self.tempDir.name).resolve()
        assert LogFileTool.get_log_archive_path(self.sampleFile, 1) == str(directory / "sample.1.log")
        assert LogFileTool.get_log_archive_path(str(directory / "sample"), 12) == str(directory / "sample.12")

        for badPath in ("", "  ", None, 1):
            assert LogFileTool.get_log_archive_path(badPath, 1) == ""
        for badNumber in (0, -1, "1", None):
            assert LogFileTool.get_log_archive_path(self.sampleFile, badNumber) == ""
        with mock.patch.object(Path, "resolve", side_effect=OSError("denied")):
            assert LogFileTool.get_log_archive_path(self.sampleFile, 1) == ""

    def test_get_log_archives(self):
        directory = Path(self.tempDir.name).resolve()
        assert LogFileTool.get_log_archives(self.sampleFile) == []

        # 10 is after 2, the missing number 1 and the other names are ignored
        for name in ("sample.log", "sample.2.log", "sample.10.log", "sample.01.log", "sample.0.log", "sample.old.log", "other.1.log", "sample.\u00b2.log"):
            (directory / name).write_bytes(b"")
        (directory / "sample.3.log").mkdir()
        assert LogFileTool.get_log_archives(self.sampleFile) == [str(directory / "sample.2.log"), str(directory / "sample.10.log")]

        for badPath in ("", None, 123, str(directory / "missing" / "sample.log")):
            assert LogFileTool.get_log_archives(badPath) == []

    def test_rotate_log_file(self):
        directory = Path(self.tempDir.name).resolve()

        for number in range(1, 5):
            Path(self.sampleFile).write_bytes(str(number).encode(BYTES_ENCODING))
            assert LogFileTool.rotate_log_file(self.sampleFile, maxArchives=3) == True
            assert LogFileTool.file_exists(self.sampleFile) == False

        # The oldest (1) is deleted, the newest is always the number 1
        assert [Path(path).read_bytes() for path in LogFileTool.get_log_archives(self.sampleFile)] == [b"4", b"3", b"2"]

        # A free number is used before the deletion of an archive
        (directory / "sample.2.log").unlink()
        Path(self.sampleFile).write_bytes(b"5")
        assert LogFileTool.rotate_log_file(self.sampleFile, maxArchives=3) == True
        assert [Path(path).read_bytes() for path in LogFileTool.get_log_archives(self.sampleFile)] == [b"5", b"4", b"2"]

    def test_rotate_log_file_failure(self):
        assert LogFileTool.rotate_log_file(self.sampleFile) == False
        for content in (b"old", b"new"):
            Path(self.sampleFile).write_bytes(content)
            for badMaximum in (0, -1, "3", None):
                assert LogFileTool.rotate_log_file(self.sampleFile, maxArchives=badMaximum) == False
            if content == b"old":
                assert LogFileTool.rotate_log_file(self.sampleFile) == True

        # Nothing is lost when the system refuses the first or the last move
        with mock.patch.object(os, "replace", side_effect=PermissionError("denied")):
            assert LogFileTool.rotate_log_file(self.sampleFile) == False
        with mock.patch.object(os, "replace", side_effect=[None, PermissionError("denied")]):
            assert LogFileTool.rotate_log_file(self.sampleFile) == False
        assert Path(self.sampleFile).read_bytes() == b"new"
        assert Path(LogFileTool.get_log_archives(self.sampleFile)[0]).read_bytes() == b"old"

        with mock.patch.object(Path, "resolve", side_effect=OSError("denied")):
            assert LogFileTool.rotate_log_file(self.sampleFile) == False

        # The rotation stops at the first refused move: the other archives don't move
        assert LogFileTool.rotate_log_file(self.sampleFile) == True
        Path(self.sampleFile).write_bytes(b"last")
        with mock.patch.object(os, "replace", side_effect=PermissionError("denied")) as mockedReplace:
            assert LogFileTool.rotate_log_file(self.sampleFile) == False
        assert mockedReplace.call_count == 1
        assert [Path(path).read_bytes() for path in LogFileTool.get_log_archives(self.sampleFile)] == [b"new", b"old"]
