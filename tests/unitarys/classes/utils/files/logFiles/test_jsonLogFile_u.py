"""extra import"""
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.logFiles.jsonLogFile import *
from tests.commons.commonClassTests_u import *
from tests.commons.commonLogFileTests_u import *

class Test_jsonLogFile_u(CommonLogFileTests_u, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFile

            heritage:
                CommonLogFileTests_u
                CommonClassTests_u

            attribute:
                jsonLogFile: class to test

            test list:
                class conformity
                creation
                creation without file
                creation without analysis
                properties
                readOnly properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                        convert_log_summary
                        search_log_informations
                        search_file_informations
                        search_json_informations
                    check methods:
                        check of each attribute
                        check_attributes_conformity
                    restore methods:
                        restore_file_informations
                    refresh methods:
                        refresh
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__
    """

    coreClass = JsonLogFile
    toolClass = JsonLogFileTool

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.samplePath = str(Path(self.directory) / "sample.log")
        JsonLogFileTool.append_log_entry(self.samplePath, "start", level="INFO", entryDatetime=datetime(2026, 1, 1, 8, tzinfo=timezone.utc))
        JsonLogFileTool.append_log_entry(self.samplePath, "failure", level="ERROR", entryDatetime=datetime(2026, 1, 1, 9, tzinfo=timezone.utc))

        self.jsonLogFile = JsonLogFile(
            filePath=self.samplePath,
            includeChecksum=True,
            id=1,
            readOnly=False,
            description="testDescription",
            extraData={"key": "value"},
            tags=["logTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )
        self.levelCounts = {"DEBUG": 0, "INFO": 1, "WARNING": 0, "ERROR": 1, "CRITICAL": 0}
        self.instance = self.jsonLogFile

    def tearDown(self):
        self.tempDir.cleanup()

    def test_class_conformity(self):
        assert isinstance(self.jsonLogFile, JsonLogFile)
        assert isinstance(self.jsonLogFile, JsonFile)
        assert isinstance(self.jsonLogFile, LogFile)
        assert isinstance(self.jsonLogFile, File)
        assert isinstance(self.jsonLogFile, MainClass)
        assert self.jsonLogFile.classType == "JsonLogFile"
        assert self.jsonLogFile.className == "JsonLogFile"
        assert self.jsonLogFile.isConform == True

    def test_creation_without_file(self):
        for jsonLogFile in (JsonLogFile(), JsonLogFile(str(Path(self.directory) / "missing.log")), JsonLogFile(self.directory)):
            assert jsonLogFile.isConform == True
            assert jsonLogFile.fileExists == False
            assert jsonLogFile.logIsAnalyzed == False
            assert jsonLogFile.logIsValid == False
            assert jsonLogFile.logEntryCount == -1
            assert jsonLogFile.logDamagedLineCount == -1
            assert jsonLogFile.logLevelCounts == {}
            assert jsonLogFile.logFirstDatetime is None
            assert jsonLogFile.logLastDatetimeIsoFormat == ""

        # An empty log is analyzed and valid
        FileTool.write_file(self.samplePath, "")
        emptyFile = JsonLogFile(self.samplePath)
        assert emptyFile.logIsAnalyzed == True
        assert emptyFile.logIsValid == True
        assert emptyFile.logEntryCount == 0
        assert emptyFile.logFirstDatetime is None

    def test_readOnly_properties(self):
        for attrName in ["jsonIsValid", "jsonRootType", "jsonKeys", "jsonLength", "logIsAnalyzed", "logIsValid", "logEntryCount", "logDamagedLineCount", "logLevelCounts", "logFirstDatetime", "logLastDatetime", "logFirstDatetimeIsoFormat", "logLastDatetimeIsoFormat"]:
            with self.assertRaises(PermissionError):
                setattr(self.jsonLogFile, attrName, getattr(self.jsonLogFile, attrName))

    ###static methods###
    def test_json_informations(self):
        # A json log is not one json document: the json informations describe its lines
        assert JsonFile(self.samplePath).jsonIsValid == False
        assert self.jsonLogFile.jsonIsValid == True
        assert self.jsonLogFile.jsonRootType == "lines"
        assert self.jsonLogFile.jsonKeys == []
        assert self.jsonLogFile.jsonLength == 2
        assert JsonLogFile.search_json_informations(self.samplePath) == {"jsonIsValid": True, "jsonRootType": "lines", "jsonKeys": [], "jsonLength": 2}
        assert JsonLogFile.search_json_informations("") == {"jsonIsValid": False, "jsonRootType": "", "jsonKeys": [], "jsonLength": -1}

        FileTool.append_file(self.samplePath, '{"message": "not complete"}\n')
        assert self.jsonLogFile.refresh() == True
        assert self.jsonLogFile.jsonIsValid == False
        assert self.jsonLogFile.jsonLength == 2

    def test_json_log_read_only_once(self):
        with mock.patch.object(JsonLogFileTool, "read_log_summary", return_value=False) as mockedRead:
            with mock.patch.object(JsonFileTool, "read_json_file", side_effect=AssertionError("all the file loaded")):
                assert self.jsonLogFile.refresh() == True
        assert mockedRead.call_count == 1

    ###methods###
    def test_restore_file_informations(self):
        informations = JsonLogFile.search_file_informations(self.samplePath)
        jsonLogFile = JsonLogFile(readOnly=False)
        assert jsonLogFile.restore_file_informations(informations) == True
        assert jsonLogFile.fileName == "sample.log"
        assert jsonLogFile.logLevelCounts == self.levelCounts

        for key, badValue in [("logIsAnalyzed", "bad"), ("logEntryCount", "bad"), ("logDamagedLineCount", None), ("logLevelCounts", []), ("logLevelCounts", {1: 1}), ("logLevelCounts", {"INFO": "bad"}), ("logFirstDatetimeIsoFormat", None), ("logLastDatetimeIsoFormat", 123), ("fileSize", "bad")]:
            with self.assertRaises(TypeError):
                jsonLogFile.restore_file_informations(informations | {"logEntryCount": 99} | {key: badValue})
        with self.assertRaises(ValueError):
            jsonLogFile.restore_file_informations(informations | {"logFirstDatetimeIsoFormat": "yesterday"})
        with self.assertRaises(KeyError):
            jsonLogFile.restore_file_informations({})
        assert jsonLogFile.logEntryCount == 2

        with mock.patch.object(JsonFile, "restore_file_informations", return_value=False):
            assert jsonLogFile.restore_file_informations(informations | {"logEntryCount": 99}) == False
        assert jsonLogFile.logEntryCount == 2

    def test_refresh(self):
        JsonLogFileTool.append_log_entry(self.samplePath, "stop", level="INFO", entryDatetime=datetime(2026, 1, 1, 10, tzinfo=timezone.utc))
        assert self.jsonLogFile.logEntryCount == 2
        assert self.jsonLogFile.refresh() == True
        assert self.jsonLogFile.logEntryCount == 3
        assert self.jsonLogFile.logLastDatetime == datetime(2026, 1, 1, 10, tzinfo=timezone.utc)

        self.jsonLogFile.lock()
        assert self.jsonLogFile.refresh() == False

    def test_to_dict_and_from_dict(self):
        exported = self.jsonLogFile.to_dict()
        assert exported["logIsAnalyzed"] == True
        assert exported["logIsValid"] == True
        assert exported["logEntryCount"] == 2
        assert exported["logDamagedLineCount"] == 0
        assert exported["logLevelCounts"] == self.levelCounts
        assert exported["logFirstDatetimeIsoFormat"] == "2026-01-01T08:00:00+00:00"
        assert exported["logLastDatetimeIsoFormat"] == "2026-01-01T09:00:00+00:00"
        assert "checksum" in exported
        assert "checksum" not in self.jsonLogFile.to_dict(excludeChecksum=True)

        rebuilt = JsonLogFile(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.jsonLogFile

        assert rebuilt.from_dict(exported | {"logEntryCount": 99, "id": "bad"}) == False
        assert rebuilt.from_dict({}) == False
        assert rebuilt == self.jsonLogFile

        with mock.patch.object(JsonFile, "to_dict", return_value=False):
            assert self.jsonLogFile.to_dict() == {}

        self.jsonLogFile._logEntryCount = "bad"
        assert self.jsonLogFile.to_dict() == {}
