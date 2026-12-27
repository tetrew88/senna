"""extra import"""
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.logFiles.logFile import *
from tests.commons.commonClassTests_u import *
from tests.commons.commonLogFileTests_u import *

class Test_logFile_u(CommonLogFileTests_u, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the LogFile

            heritage:
                CommonLogFileTests_u
                CommonClassTests_u

            attribute:
                logFile: class to test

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

    coreClass = LogFile
    toolClass = LogFileTool

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.samplePath = str(Path(self.directory) / "sample.log")
        LogFileTool.append_log_entry(self.samplePath, "start", level="INFO", entryDatetime=datetime(2026, 1, 1, 8, tzinfo=timezone.utc))
        LogFileTool.append_log_entry(self.samplePath, "failure", level="ERROR", entryDatetime=datetime(2026, 1, 1, 9, tzinfo=timezone.utc))

        self.logFile = LogFile(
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
        self.instance = self.logFile

    def tearDown(self):
        self.tempDir.cleanup()

    def test_class_conformity(self):
        assert isinstance(self.logFile, LogFile)
        assert isinstance(self.logFile, File)
        assert isinstance(self.logFile, MainClass)
        assert self.logFile.classType == "LogFile"
        assert self.logFile.className == "LogFile"
        assert self.logFile.isConform == True

    def test_creation_without_file(self):
        for logFile in (LogFile(), LogFile(str(Path(self.directory) / "missing.log")), LogFile(self.directory)):
            assert logFile.isConform == True
            assert logFile.fileExists == False
            assert logFile.logIsAnalyzed == False
            assert logFile.logIsValid == False
            assert logFile.logEntryCount == -1
            assert logFile.logDamagedLineCount == -1
            assert logFile.logLevelCounts == {}
            assert logFile.logFirstDatetime is None
            assert logFile.logLastDatetimeIsoFormat == ""

        # An empty log is analyzed and valid
        FileTool.write_file(self.samplePath, "")
        emptyFile = LogFile(self.samplePath)
        assert emptyFile.logIsAnalyzed == True
        assert emptyFile.logIsValid == True
        assert emptyFile.logEntryCount == 0
        assert emptyFile.logFirstDatetime is None

    def test_readOnly_properties(self):
        for attrName in ["logIsAnalyzed", "logIsValid", "logEntryCount", "logDamagedLineCount", "logLevelCounts", "logFirstDatetime", "logLastDatetime", "logFirstDatetimeIsoFormat", "logLastDatetimeIsoFormat"]:
            with self.assertRaises(PermissionError):
                setattr(self.logFile, attrName, getattr(self.logFile, attrName))

    ###static methods###
    ###methods###
    def test_restore_file_informations(self):
        informations = LogFile.search_file_informations(self.samplePath)
        logFile = LogFile(readOnly=False)
        assert logFile.restore_file_informations(informations) == True
        assert logFile.fileName == "sample.log"
        assert logFile.logLevelCounts == self.levelCounts

        for key, badValue in [("logIsAnalyzed", "bad"), ("logEntryCount", "bad"), ("logDamagedLineCount", None), ("logLevelCounts", []), ("logLevelCounts", {1: 1}), ("logLevelCounts", {"INFO": "bad"}), ("logFirstDatetimeIsoFormat", None), ("logLastDatetimeIsoFormat", 123), ("fileSize", "bad")]:
            with self.assertRaises(TypeError):
                logFile.restore_file_informations(informations | {"logEntryCount": 99} | {key: badValue})
        with self.assertRaises(ValueError):
            logFile.restore_file_informations(informations | {"logFirstDatetimeIsoFormat": "yesterday"})
        with self.assertRaises(KeyError):
            logFile.restore_file_informations({})
        assert logFile.logEntryCount == 2

        with mock.patch.object(File, "restore_file_informations", return_value=False):
            assert logFile.restore_file_informations(informations | {"logEntryCount": 99}) == False
        assert logFile.logEntryCount == 2

    def test_refresh(self):
        LogFileTool.append_log_entry(self.samplePath, "stop", level="INFO", entryDatetime=datetime(2026, 1, 1, 10, tzinfo=timezone.utc))
        assert self.logFile.logEntryCount == 2
        assert self.logFile.refresh() == True
        assert self.logFile.logEntryCount == 3
        assert self.logFile.logLastDatetime == datetime(2026, 1, 1, 10, tzinfo=timezone.utc)

        self.logFile.lock()
        assert self.logFile.refresh() == False

    def test_to_dict_and_from_dict(self):
        exported = self.logFile.to_dict()
        assert exported["logIsAnalyzed"] == True
        assert exported["logIsValid"] == True
        assert exported["logEntryCount"] == 2
        assert exported["logDamagedLineCount"] == 0
        assert exported["logLevelCounts"] == self.levelCounts
        assert exported["logFirstDatetimeIsoFormat"] == "2026-01-01T08:00:00+00:00"
        assert exported["logLastDatetimeIsoFormat"] == "2026-01-01T09:00:00+00:00"
        assert "checksum" in exported
        assert "checksum" not in self.logFile.to_dict(excludeChecksum=True)

        rebuilt = LogFile(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.logFile

        assert rebuilt.from_dict(exported | {"logEntryCount": 99, "id": "bad"}) == False
        assert rebuilt.from_dict({}) == False
        assert rebuilt == self.logFile

        with mock.patch.object(File, "to_dict", return_value=False):
            assert self.logFile.to_dict() == {}

        self.logFile._logEntryCount = "bad"
        assert self.logFile.to_dict() == {}
