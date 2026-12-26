"""extra import"""
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.logFiles.logFile import *

class Test_logFile_u(unittest.TestCase):
    """
        testing class of the LogFile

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

    def tearDown(self):
        self.tempDir.cleanup()

    def test_class_conformity(self):
        assert isinstance(self.logFile, LogFile)
        assert isinstance(self.logFile, File)
        assert isinstance(self.logFile, MainClass)
        assert self.logFile.classType == "LogFile"
        assert self.logFile.className == "LogFile"
        assert self.logFile.isConform == True

    def test_creation(self):
        assert self.logFile.filePath == self.samplePath
        assert self.logFile.fileExists == True
        assert self.logFile.id == 1
        assert self.logFile.tags == ["logTag"]
        assert self.logFile.logIsAnalyzed == True
        assert self.logFile.logIsValid == True
        assert self.logFile.logEntryCount == 2
        assert self.logFile.logDamagedLineCount == 0
        assert self.logFile.logLevelCounts == self.levelCounts
        assert self.logFile.logFirstDatetime == datetime(2026, 1, 1, 8, tzinfo=timezone.utc)
        assert self.logFile.logLastDatetime == datetime(2026, 1, 1, 9, tzinfo=timezone.utc)
        assert self.logFile.logFirstDatetimeIsoFormat == "2026-01-01T08:00:00+00:00"
        assert self.logFile.logLastDatetimeIsoFormat == "2026-01-01T09:00:00+00:00"

        with self.assertRaises(TypeError):
            LogFile(filePath=123)
        with self.assertRaises(TypeError):
            LogFile(filePath=self.samplePath, includeChecksum="bad")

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

    def test_creation_without_analysis(self):
        # includeChecksum=False: the log is never read, for the big files
        with mock.patch.object(LogFileTool, "read_log_summary", side_effect=AssertionError("read")):
            withoutAnalysis = LogFile(self.samplePath, includeChecksum=False)

        assert withoutAnalysis.fileExists == True
        assert withoutAnalysis.fileChecksum == ""
        assert withoutAnalysis.logIsAnalyzed == False
        assert withoutAnalysis.logEntryCount == -1
        assert withoutAnalysis.isConform == True

    def test_properties(self):
        otherPath = str(Path(self.directory) / "other.log")
        FileTool.write_file(otherPath, "damaged\n")

        self.logFile.filePath = otherPath
        assert self.logFile.fileName == "other.log"
        assert self.logFile.logIsAnalyzed == True
        assert self.logFile.logIsValid == False
        assert self.logFile.logEntryCount == 0
        assert self.logFile.logDamagedLineCount == 1

    def test_readOnly_properties(self):
        for attrName in ["logIsAnalyzed", "logIsValid", "logEntryCount", "logDamagedLineCount", "logLevelCounts", "logFirstDatetime", "logLastDatetime", "logFirstDatetimeIsoFormat", "logLastDatetimeIsoFormat"]:
            with self.assertRaises(PermissionError):
                setattr(self.logFile, attrName, getattr(self.logFile, attrName))

    ###static methods###
    def test__init_from_dict__(self):
        validDict = self.logFile.to_dict()

        # the saved informations are kept, without search on the disk
        FileTool.delete_file(self.samplePath)
        createdFile = LogFile.__init_from_dict__(validDict)

        assert isinstance(createdFile, LogFile)
        assert createdFile.uuid == self.logFile.uuid
        assert createdFile.logEntryCount == 2
        assert createdFile == self.logFile

        with self.assertRaises(TypeError):
            LogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFile.__init_from_dict__({"filePath": self.samplePath})
        with self.assertRaises(KeyError):
            LogFile.__init_from_dict__(File(self.samplePath).to_dict())

    def test__init_from_json__(self):
        assert LogFile.__init_from_json__(self.logFile.to_json()) == self.logFile
        with self.assertRaises(TypeError):
            LogFile.__init_from_json__(False)

    def test__init_from_bytes__(self):
        assert LogFile.__init_from_bytes__(self.logFile.to_bytes()) == self.logFile
        with self.assertRaises(TypeError):
            LogFile.__init_from_bytes__(False)

    def test_convert_log_summary(self):
        assert LogFile.convert_log_summary(False) == {"logIsAnalyzed": False, "logEntryCount": -1, "logDamagedLineCount": -1, "logLevelCounts": {}, "logFirstDatetimeIsoFormat": "", "logLastDatetimeIsoFormat": ""}
        assert LogFile.convert_log_summary(LogFileTool.read_log_summary(self.samplePath)) == {"logIsAnalyzed": True, "logEntryCount": 2, "logDamagedLineCount": 0, "logLevelCounts": self.levelCounts, "logFirstDatetimeIsoFormat": "2026-01-01T08:00:00+00:00", "logLastDatetimeIsoFormat": "2026-01-01T09:00:00+00:00"}

    def test_search_log_informations(self):
        assert LogFile.search_log_informations(self.samplePath)["logEntryCount"] == 2
        assert LogFile.search_log_informations(self.samplePath, withAnalysis=False)["logEntryCount"] == -1
        assert LogFile.search_log_informations("")["logIsAnalyzed"] == False

    def test_search_file_informations(self):
        informations = LogFile.search_file_informations(self.samplePath)
        assert informations["filePath"] == self.samplePath
        assert informations["logEntryCount"] == 2
        assert LogFile.search_file_informations(self.samplePath, False)["logIsAnalyzed"] == False
        assert LogFile.search_file_informations("")["logIsAnalyzed"] == False

    ###methods###
    def test_check_methods(self):
        assert self.logFile.check_attributes_conformity() == True

        for attrName, badValues in [("logIsAnalyzed", ["bad", 1]), ("logEntryCount", ["bad", 1.5]), ("logDamagedLineCount", ["bad", None]), ("logLevelCounts", ["bad", {1: 1}, {"INFO": "bad"}])]:
            checkMethod = getattr(self.logFile, f"check_{attrName}_conformity")
            validValue = getattr(self.logFile, attrName)
            assert checkMethod() == True

            for badValue in badValues:
                setattr(self.logFile, f"_{attrName}", badValue)
                assert checkMethod() == False
                assert self.logFile.check_attributes_conformity() == False
            setattr(self.logFile, f"_{attrName}", validValue)

        # the calculated properties are replaced on the class
        for attrName, badValue in [("logIsValid", "bad"), ("logFirstDatetime", "bad"), ("logLastDatetime", 123), ("logFirstDatetimeIsoFormat", 123), ("logLastDatetimeIsoFormat", None)]:
            checkMethod = getattr(self.logFile, f"check_{attrName}_conformity")
            assert checkMethod() == True
            with mock.patch.object(LogFile, attrName, new=badValue):
                assert checkMethod() == False
                assert self.logFile.check_attributes_conformity() == False

        self.logFile._fileSize = "bad"
        assert self.logFile.check_attributes_conformity() == False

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

    def test_update(self):
        otherPath = str(Path(self.directory) / "other.log")
        FileTool.write_file(otherPath, "")

        assert self.logFile.update({"filePath": otherPath, "description": "updated"}) == True
        assert self.logFile.logEntryCount == 0
        assert self.logFile.description == "updated"
        assert self.logFile.update({"logEntryCount": 5}) == False
        assert self.logFile.logEntryCount == 0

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

    def test__str__(self):
        assert "fileName: sample.log" in str(self.logFile)
        assert "logIsValid: True" in str(self.logFile)
        assert "logEntryCount: 2" in str(self.logFile)
        assert "logLastDatetimeIsoFormat: 2026-01-01T09:00:00" in str(self.logFile)
        assert str(self.logFile).count("filePath:") == 1
        self.logFile._logEntryCount = "bad"
        assert str(self.logFile) == "class not conform"
