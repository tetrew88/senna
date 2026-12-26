"""extra import"""
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.logFiles.bytesLogFile import *

class Test_bytesLogFile_u(unittest.TestCase):
    """
        testing class of the BytesLogFile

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

    def test_creation(self):
        assert self.bytesLogFile.filePath == self.samplePath
        assert self.bytesLogFile.fileExists == True
        assert self.bytesLogFile.id == 1
        assert self.bytesLogFile.tags == ["logTag"]
        assert self.bytesLogFile.logIsAnalyzed == True
        assert self.bytesLogFile.logIsValid == True
        assert self.bytesLogFile.logEntryCount == 2
        assert self.bytesLogFile.logDamagedLineCount == 0
        assert self.bytesLogFile.logLevelCounts == self.levelCounts
        assert self.bytesLogFile.logFirstDatetime == datetime(2026, 1, 1, 8, tzinfo=timezone.utc)
        assert self.bytesLogFile.logLastDatetime == datetime(2026, 1, 1, 9, tzinfo=timezone.utc)
        assert self.bytesLogFile.logFirstDatetimeIsoFormat == "2026-01-01T08:00:00+00:00"
        assert self.bytesLogFile.logLastDatetimeIsoFormat == "2026-01-01T09:00:00+00:00"

        with self.assertRaises(TypeError):
            BytesLogFile(filePath=123)
        with self.assertRaises(TypeError):
            BytesLogFile(filePath=self.samplePath, includeChecksum="bad")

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

    def test_creation_without_analysis(self):
        # includeChecksum=False: the log is never read, for the big files
        with mock.patch.object(BytesLogFileTool, "read_log_summary", side_effect=AssertionError("read")):
            withoutAnalysis = BytesLogFile(self.samplePath, includeChecksum=False)

        assert withoutAnalysis.fileExists == True
        assert withoutAnalysis.fileChecksum == ""
        assert withoutAnalysis.logIsAnalyzed == False
        assert withoutAnalysis.logEntryCount == -1
        assert withoutAnalysis.isConform == True

    def test_properties(self):
        otherPath = str(Path(self.directory) / "other.log")
        FileTool.write_file(otherPath, "damaged\n")

        self.bytesLogFile.filePath = otherPath
        assert self.bytesLogFile.fileName == "other.log"
        assert self.bytesLogFile.logIsAnalyzed == True
        assert self.bytesLogFile.logIsValid == False
        assert self.bytesLogFile.logEntryCount == 0
        assert self.bytesLogFile.logDamagedLineCount == 1

    def test_readOnly_properties(self):
        for attrName in ["bytesIsAnalyzed", "bytesFormat", "bytesIsBinary", "logIsAnalyzed", "logIsValid", "logEntryCount", "logDamagedLineCount", "logLevelCounts", "logFirstDatetime", "logLastDatetime", "logFirstDatetimeIsoFormat", "logLastDatetimeIsoFormat"]:
            with self.assertRaises(PermissionError):
                setattr(self.bytesLogFile, attrName, getattr(self.bytesLogFile, attrName))

    ###static methods###
    def test__init_from_dict__(self):
        validDict = self.bytesLogFile.to_dict()

        # the saved informations are kept, without search on the disk
        FileTool.delete_file(self.samplePath)
        createdFile = BytesLogFile.__init_from_dict__(validDict)

        assert isinstance(createdFile, BytesLogFile)
        assert createdFile.uuid == self.bytesLogFile.uuid
        assert createdFile.logEntryCount == 2
        assert createdFile == self.bytesLogFile

        with self.assertRaises(TypeError):
            BytesLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFile.__init_from_dict__({"filePath": self.samplePath})
        with self.assertRaises(KeyError):
            BytesLogFile.__init_from_dict__(File(self.samplePath).to_dict())

    def test__init_from_json__(self):
        assert BytesLogFile.__init_from_json__(self.bytesLogFile.to_json()) == self.bytesLogFile
        with self.assertRaises(TypeError):
            BytesLogFile.__init_from_json__(False)

    def test__init_from_bytes__(self):
        assert BytesLogFile.__init_from_bytes__(self.bytesLogFile.to_bytes()) == self.bytesLogFile
        with self.assertRaises(TypeError):
            BytesLogFile.__init_from_bytes__(False)

    def test_convert_log_summary(self):
        assert BytesLogFile.convert_log_summary(False) == {"logIsAnalyzed": False, "logEntryCount": -1, "logDamagedLineCount": -1, "logLevelCounts": {}, "logFirstDatetimeIsoFormat": "", "logLastDatetimeIsoFormat": ""}
        assert BytesLogFile.convert_log_summary(BytesLogFileTool.read_log_summary(self.samplePath)) == {"logIsAnalyzed": True, "logEntryCount": 2, "logDamagedLineCount": 0, "logLevelCounts": self.levelCounts, "logFirstDatetimeIsoFormat": "2026-01-01T08:00:00+00:00", "logLastDatetimeIsoFormat": "2026-01-01T09:00:00+00:00"}

    def test_search_log_informations(self):
        assert BytesLogFile.search_log_informations(self.samplePath)["logEntryCount"] == 2
        assert BytesLogFile.search_log_informations(self.samplePath, withAnalysis=False)["logEntryCount"] == -1
        assert BytesLogFile.search_log_informations("")["logIsAnalyzed"] == False

    def test_search_file_informations(self):
        informations = BytesLogFile.search_file_informations(self.samplePath)
        assert informations["filePath"] == self.samplePath
        assert informations["logEntryCount"] == 2
        assert BytesLogFile.search_file_informations(self.samplePath, False)["logIsAnalyzed"] == False
        assert BytesLogFile.search_file_informations("")["logIsAnalyzed"] == False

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
    def test_check_methods(self):
        assert self.bytesLogFile.check_attributes_conformity() == True

        for attrName, badValues in [("logIsAnalyzed", ["bad", 1]), ("logEntryCount", ["bad", 1.5]), ("logDamagedLineCount", ["bad", None]), ("logLevelCounts", ["bad", {1: 1}, {"INFO": "bad"}])]:
            checkMethod = getattr(self.bytesLogFile, f"check_{attrName}_conformity")
            validValue = getattr(self.bytesLogFile, attrName)
            assert checkMethod() == True

            for badValue in badValues:
                setattr(self.bytesLogFile, f"_{attrName}", badValue)
                assert checkMethod() == False
                assert self.bytesLogFile.check_attributes_conformity() == False
            setattr(self.bytesLogFile, f"_{attrName}", validValue)

        # the calculated properties are replaced on the class
        for attrName, badValue in [("logIsValid", "bad"), ("logFirstDatetime", "bad"), ("logLastDatetime", 123), ("logFirstDatetimeIsoFormat", 123), ("logLastDatetimeIsoFormat", None)]:
            checkMethod = getattr(self.bytesLogFile, f"check_{attrName}_conformity")
            assert checkMethod() == True
            with mock.patch.object(BytesLogFile, attrName, new=badValue):
                assert checkMethod() == False
                assert self.bytesLogFile.check_attributes_conformity() == False

        self.bytesLogFile._fileSize = "bad"
        assert self.bytesLogFile.check_attributes_conformity() == False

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

    def test_update(self):
        otherPath = str(Path(self.directory) / "other.log")
        FileTool.write_file(otherPath, "")

        assert self.bytesLogFile.update({"filePath": otherPath, "description": "updated"}) == True
        assert self.bytesLogFile.logEntryCount == 0
        assert self.bytesLogFile.description == "updated"
        assert self.bytesLogFile.update({"logEntryCount": 5}) == False
        assert self.bytesLogFile.logEntryCount == 0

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

    def test__str__(self):
        assert "fileName: sample.log" in str(self.bytesLogFile)
        assert "logIsValid: True" in str(self.bytesLogFile)
        assert "logEntryCount: 2" in str(self.bytesLogFile)
        assert "logLastDatetimeIsoFormat: 2026-01-01T09:00:00" in str(self.bytesLogFile)
        assert str(self.bytesLogFile).count("filePath:") == 1
        self.bytesLogFile._logEntryCount = "bad"
        assert str(self.bytesLogFile) == "class not conform"
