"""extra import"""
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.logFiles.bytesLogFile import *
from tests.commons.commonClassTests_u import *
from tests.commons.commonLogFileTests_u import *

class Test_bytesLogFile_u(CommonLogFileTests_u, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFile

            heritage:
                CommonLogFileTests_u
                CommonClassTests_u

            attribute:
                bytesLogFile: class to test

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

    coreClass = BytesLogFile
    toolClass = BytesLogFileTool

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.samplePath = str(Path(self.directory) / "sample.log")
        BytesLogFileTool.append_log_entry(self.samplePath, b"start", level="INFO", entryDatetime=datetime(2026, 1, 1, 8, tzinfo=timezone.utc))
        BytesLogFileTool.append_log_entry(self.samplePath, b"failure", level="ERROR", entryDatetime=datetime(2026, 1, 1, 9, tzinfo=timezone.utc))

        self.bytesLogFile = BytesLogFile(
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
        self.instance = self.bytesLogFile

    def tearDown(self):
        self.tempDir.cleanup()

    def test_class_conformity(self):
        assert isinstance(self.bytesLogFile, BytesLogFile)
        assert isinstance(self.bytesLogFile, BytesFile)
        assert isinstance(self.bytesLogFile, LogFile)
        assert isinstance(self.bytesLogFile, File)
        assert isinstance(self.bytesLogFile, MainClass)
        assert self.bytesLogFile.classType == "BytesLogFile"
        assert self.bytesLogFile.className == "BytesLogFile"
        assert self.bytesLogFile.isConform == True

    def test_creation_without_file(self):
        for bytesLogFile in (BytesLogFile(), BytesLogFile(str(Path(self.directory) / "missing.log")), BytesLogFile(self.directory)):
            assert bytesLogFile.isConform == True
            assert bytesLogFile.fileExists == False
            assert bytesLogFile.logIsAnalyzed == False
            assert bytesLogFile.logIsValid == False
            assert bytesLogFile.logEntryCount == -1
            assert bytesLogFile.logDamagedLineCount == -1
            assert bytesLogFile.logLevelCounts == {}
            assert bytesLogFile.logFirstDatetime is None
            assert bytesLogFile.logLastDatetimeIsoFormat == ""

        # An empty log is analyzed and valid
        FileTool.write_file(self.samplePath, "")
        emptyFile = BytesLogFile(self.samplePath)
        assert emptyFile.logIsAnalyzed == True
        assert emptyFile.logIsValid == True
        assert emptyFile.logEntryCount == 0
        assert emptyFile.logFirstDatetime is None

    def test_readOnly_properties(self):
        for attrName in ["bytesIsAnalyzed", "bytesFormat", "bytesIsBinary", "logIsAnalyzed", "logIsValid", "logEntryCount", "logDamagedLineCount", "logLevelCounts", "logFirstDatetime", "logLastDatetime", "logFirstDatetimeIsoFormat", "logLastDatetimeIsoFormat"]:
            with self.assertRaises(PermissionError):
                setattr(self.bytesLogFile, attrName, getattr(self.bytesLogFile, attrName))

    ###static methods###
    def test_bytes_informations(self):
        assert self.bytesLogFile.bytesIsAnalyzed == True
        assert self.bytesLogFile.bytesIsBinary == False
        assert self.bytesLogFile.bytesFormat == ""

        BytesLogFileTool.append_log_entry(self.samplePath, b"\x00\xff\n")
        assert self.bytesLogFile.refresh() == True
        assert self.bytesLogFile.bytesIsBinary == True
        assert self.bytesLogFile.logIsValid == True
        assert self.bytesLogFile.logEntryCount == 3

    ###methods###
    def test_restore_file_informations(self):
        informations = BytesLogFile.search_file_informations(self.samplePath)
        bytesLogFile = BytesLogFile(readOnly=False)
        assert bytesLogFile.restore_file_informations(informations) == True
        assert bytesLogFile.fileName == "sample.log"
        assert bytesLogFile.logLevelCounts == self.levelCounts

        for key, badValue in [("logIsAnalyzed", "bad"), ("logEntryCount", "bad"), ("logDamagedLineCount", None), ("logLevelCounts", []), ("logLevelCounts", {1: 1}), ("logLevelCounts", {"INFO": "bad"}), ("logFirstDatetimeIsoFormat", None), ("logLastDatetimeIsoFormat", 123), ("fileSize", "bad")]:
            with self.assertRaises(TypeError):
                bytesLogFile.restore_file_informations(informations | {"logEntryCount": 99} | {key: badValue})
        with self.assertRaises(ValueError):
            bytesLogFile.restore_file_informations(informations | {"logFirstDatetimeIsoFormat": "yesterday"})
        with self.assertRaises(KeyError):
            bytesLogFile.restore_file_informations({})
        assert bytesLogFile.logEntryCount == 2

        with mock.patch.object(BytesFile, "restore_file_informations", return_value=False):
            assert bytesLogFile.restore_file_informations(informations | {"logEntryCount": 99}) == False
        assert bytesLogFile.logEntryCount == 2

    def test_refresh(self):
        BytesLogFileTool.append_log_entry(self.samplePath, b"stop", level="INFO", entryDatetime=datetime(2026, 1, 1, 10, tzinfo=timezone.utc))
        assert self.bytesLogFile.logEntryCount == 2
        assert self.bytesLogFile.refresh() == True
        assert self.bytesLogFile.logEntryCount == 3
        assert self.bytesLogFile.logLastDatetime == datetime(2026, 1, 1, 10, tzinfo=timezone.utc)

        self.bytesLogFile.lock()
        assert self.bytesLogFile.refresh() == False

    def test_to_dict_and_from_dict(self):
        exported = self.bytesLogFile.to_dict()
        assert exported["logIsAnalyzed"] == True
        assert exported["logIsValid"] == True
        assert exported["logEntryCount"] == 2
        assert exported["logDamagedLineCount"] == 0
        assert exported["logLevelCounts"] == self.levelCounts
        assert exported["logFirstDatetimeIsoFormat"] == "2026-01-01T08:00:00+00:00"
        assert exported["logLastDatetimeIsoFormat"] == "2026-01-01T09:00:00+00:00"
        assert "checksum" in exported
        assert "checksum" not in self.bytesLogFile.to_dict(excludeChecksum=True)

        rebuilt = BytesLogFile(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.bytesLogFile

        assert rebuilt.from_dict(exported | {"logEntryCount": 99, "id": "bad"}) == False
        assert rebuilt.from_dict({}) == False
        assert rebuilt == self.bytesLogFile

        with mock.patch.object(BytesFile, "to_dict", return_value=False):
            assert self.bytesLogFile.to_dict() == {}

        self.bytesLogFile._logEntryCount = "bad"
        assert self.bytesLogFile.to_dict() == {}
