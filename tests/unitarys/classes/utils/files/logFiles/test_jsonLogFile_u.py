"""extra import"""
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.utils.files.logFiles.jsonLogFile import *

class Test_jsonLogFile_u(unittest.TestCase):
    """
        testing class of the JsonLogFile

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

    def test_creation(self):
        assert self.jsonLogFile.filePath == self.samplePath
        assert self.jsonLogFile.fileExists == True
        assert self.jsonLogFile.id == 1
        assert self.jsonLogFile.tags == ["logTag"]
        assert self.jsonLogFile.logIsAnalyzed == True
        assert self.jsonLogFile.logIsValid == True
        assert self.jsonLogFile.logEntryCount == 2
        assert self.jsonLogFile.logDamagedLineCount == 0
        assert self.jsonLogFile.logLevelCounts == self.levelCounts
        assert self.jsonLogFile.logFirstDatetime == datetime(2026, 1, 1, 8, tzinfo=timezone.utc)
        assert self.jsonLogFile.logLastDatetime == datetime(2026, 1, 1, 9, tzinfo=timezone.utc)
        assert self.jsonLogFile.logFirstDatetimeIsoFormat == "2026-01-01T08:00:00+00:00"
        assert self.jsonLogFile.logLastDatetimeIsoFormat == "2026-01-01T09:00:00+00:00"

        with self.assertRaises(TypeError):
            JsonLogFile(filePath=123)
        with self.assertRaises(TypeError):
            JsonLogFile(filePath=self.samplePath, includeChecksum="bad")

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

    def test_creation_without_analysis(self):
        # includeChecksum=False: the log is never read, for the big files
        with mock.patch.object(JsonLogFileTool, "read_log_summary", side_effect=AssertionError("read")):
            withoutAnalysis = JsonLogFile(self.samplePath, includeChecksum=False)

        assert withoutAnalysis.fileExists == True
        assert withoutAnalysis.fileChecksum == ""
        assert withoutAnalysis.logIsAnalyzed == False
        assert withoutAnalysis.logEntryCount == -1
        assert withoutAnalysis.isConform == True

    def test_properties(self):
        otherPath = str(Path(self.directory) / "other.log")
        FileTool.write_file(otherPath, "damaged\n")

        self.jsonLogFile.filePath = otherPath
        assert self.jsonLogFile.fileName == "other.log"
        assert self.jsonLogFile.logIsAnalyzed == True
        assert self.jsonLogFile.logIsValid == False
        assert self.jsonLogFile.logEntryCount == 0
        assert self.jsonLogFile.logDamagedLineCount == 1

    def test_readOnly_properties(self):
        for attrName in ["jsonIsValid", "jsonRootType", "jsonKeys", "jsonLength", "logIsAnalyzed", "logIsValid", "logEntryCount", "logDamagedLineCount", "logLevelCounts", "logFirstDatetime", "logLastDatetime", "logFirstDatetimeIsoFormat", "logLastDatetimeIsoFormat"]:
            with self.assertRaises(PermissionError):
                setattr(self.jsonLogFile, attrName, getattr(self.jsonLogFile, attrName))

    ###static methods###
    def test__init_from_dict__(self):
        validDict = self.jsonLogFile.to_dict()

        # the saved informations are kept, without search on the disk
        FileTool.delete_file(self.samplePath)
        createdFile = JsonLogFile.__init_from_dict__(validDict)

        assert isinstance(createdFile, JsonLogFile)
        assert createdFile.uuid == self.jsonLogFile.uuid
        assert createdFile.logEntryCount == 2
        assert createdFile == self.jsonLogFile

        with self.assertRaises(TypeError):
            JsonLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFile.__init_from_dict__({"filePath": self.samplePath})
        with self.assertRaises(KeyError):
            JsonLogFile.__init_from_dict__(File(self.samplePath).to_dict())

    def test__init_from_json__(self):
        assert JsonLogFile.__init_from_json__(self.jsonLogFile.to_json()) == self.jsonLogFile
        with self.assertRaises(TypeError):
            JsonLogFile.__init_from_json__(False)

    def test__init_from_bytes__(self):
        assert JsonLogFile.__init_from_bytes__(self.jsonLogFile.to_bytes()) == self.jsonLogFile
        with self.assertRaises(TypeError):
            JsonLogFile.__init_from_bytes__(False)

    def test_convert_log_summary(self):
        assert JsonLogFile.convert_log_summary(False) == {"logIsAnalyzed": False, "logEntryCount": -1, "logDamagedLineCount": -1, "logLevelCounts": {}, "logFirstDatetimeIsoFormat": "", "logLastDatetimeIsoFormat": ""}
        assert JsonLogFile.convert_log_summary(JsonLogFileTool.read_log_summary(self.samplePath)) == {"logIsAnalyzed": True, "logEntryCount": 2, "logDamagedLineCount": 0, "logLevelCounts": self.levelCounts, "logFirstDatetimeIsoFormat": "2026-01-01T08:00:00+00:00", "logLastDatetimeIsoFormat": "2026-01-01T09:00:00+00:00"}

    def test_search_log_informations(self):
        assert JsonLogFile.search_log_informations(self.samplePath)["logEntryCount"] == 2
        assert JsonLogFile.search_log_informations(self.samplePath, withAnalysis=False)["logEntryCount"] == -1
        assert JsonLogFile.search_log_informations("")["logIsAnalyzed"] == False

    def test_search_file_informations(self):
        informations = JsonLogFile.search_file_informations(self.samplePath)
        assert informations["filePath"] == self.samplePath
        assert informations["logEntryCount"] == 2
        assert JsonLogFile.search_file_informations(self.samplePath, False)["logIsAnalyzed"] == False
        assert JsonLogFile.search_file_informations("")["logIsAnalyzed"] == False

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
    def test_check_methods(self):
        assert self.jsonLogFile.check_attributes_conformity() == True

        for attrName, badValues in [("logIsAnalyzed", ["bad", 1]), ("logEntryCount", ["bad", 1.5]), ("logDamagedLineCount", ["bad", None]), ("logLevelCounts", ["bad", {1: 1}, {"INFO": "bad"}])]:
            checkMethod = getattr(self.jsonLogFile, f"check_{attrName}_conformity")
            validValue = getattr(self.jsonLogFile, attrName)
            assert checkMethod() == True

            for badValue in badValues:
                setattr(self.jsonLogFile, f"_{attrName}", badValue)
                assert checkMethod() == False
                assert self.jsonLogFile.check_attributes_conformity() == False
            setattr(self.jsonLogFile, f"_{attrName}", validValue)

        # the calculated properties are replaced on the class
        for attrName, badValue in [("logIsValid", "bad"), ("logFirstDatetime", "bad"), ("logLastDatetime", 123), ("logFirstDatetimeIsoFormat", 123), ("logLastDatetimeIsoFormat", None)]:
            checkMethod = getattr(self.jsonLogFile, f"check_{attrName}_conformity")
            assert checkMethod() == True
            with mock.patch.object(JsonLogFile, attrName, new=badValue):
                assert checkMethod() == False
                assert self.jsonLogFile.check_attributes_conformity() == False

        self.jsonLogFile._fileSize = "bad"
        assert self.jsonLogFile.check_attributes_conformity() == False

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

    def test_update(self):
        otherPath = str(Path(self.directory) / "other.log")
        FileTool.write_file(otherPath, "")

        assert self.jsonLogFile.update({"filePath": otherPath, "description": "updated"}) == True
        assert self.jsonLogFile.logEntryCount == 0
        assert self.jsonLogFile.description == "updated"
        assert self.jsonLogFile.update({"logEntryCount": 5}) == False
        assert self.jsonLogFile.logEntryCount == 0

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

    def test__str__(self):
        assert "fileName: sample.log" in str(self.jsonLogFile)
        assert "logIsValid: True" in str(self.jsonLogFile)
        assert "logEntryCount: 2" in str(self.jsonLogFile)
        assert "logLastDatetimeIsoFormat: 2026-01-01T09:00:00" in str(self.jsonLogFile)
        assert str(self.jsonLogFile).count("filePath:") == 1
        self.jsonLogFile._logEntryCount = "bad"
        assert str(self.jsonLogFile) == "class not conform"
