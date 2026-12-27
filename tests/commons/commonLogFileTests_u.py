"""extra import"""
from unittest import mock
from datetime import datetime, timezone
from pathlib import Path

"""core imports"""
from classes.utils.files.logFiles.logFile import *

class CommonLogFileTests_u:
    """
        unitary tests shared by the log files

            each test class inherit of this class and give:
                coreClass: class to test
                toolClass: tool used by the class to test
                instance: instance of the class to test, created by the setUp

            a test class can write again a test: its own version is then used

            test list:
                creation
                creation_without_analysis
                properties
                _init_from_dict__
                convert_log_summary
                search_log_informations
                search_file_informations
                check_methods
                update
                _str__
    """

    coreClass = None
    toolClass = None

    def test_creation(self):
        assert self.instance.filePath == self.samplePath
        assert self.instance.fileExists == True
        assert self.instance.id == 1
        assert self.instance.tags == ["logTag"]
        assert self.instance.logIsAnalyzed == True
        assert self.instance.logIsValid == True
        assert self.instance.logEntryCount == 2
        assert self.instance.logDamagedLineCount == 0
        assert self.instance.logLevelCounts == self.levelCounts
        assert self.instance.logFirstDatetime == datetime(2026, 1, 1, 8, tzinfo=timezone.utc)
        assert self.instance.logLastDatetime == datetime(2026, 1, 1, 9, tzinfo=timezone.utc)
        assert self.instance.logFirstDatetimeIsoFormat == "2026-01-01T08:00:00+00:00"
        assert self.instance.logLastDatetimeIsoFormat == "2026-01-01T09:00:00+00:00"

        with self.assertRaises(TypeError):
            self.coreClass(filePath=123)
        with self.assertRaises(TypeError):
            self.coreClass(filePath=self.samplePath, includeChecksum="bad")

    def test_creation_without_analysis(self):
        # includeChecksum=False: the log is never read, for the big files
        with mock.patch.object(self.toolClass, "read_log_summary", side_effect=AssertionError("read")):
            withoutAnalysis = self.coreClass(self.samplePath, includeChecksum=False)

        assert withoutAnalysis.fileExists == True
        assert withoutAnalysis.fileChecksum == ""
        assert withoutAnalysis.logIsAnalyzed == False
        assert withoutAnalysis.logEntryCount == -1
        assert withoutAnalysis.isConform == True

    def test_properties(self):
        otherPath = str(Path(self.directory) / "other.log")
        FileTool.write_file(otherPath, "damaged\n")

        self.instance.filePath = otherPath
        assert self.instance.fileName == "other.log"
        assert self.instance.logIsAnalyzed == True
        assert self.instance.logIsValid == False
        assert self.instance.logEntryCount == 0
        assert self.instance.logDamagedLineCount == 1

    def test__init_from_dict__(self):
        validDict = self.instance.to_dict()

        # the saved informations are kept, without search on the disk
        FileTool.delete_file(self.samplePath)
        createdFile = self.coreClass.__init_from_dict__(validDict)

        assert isinstance(createdFile, self.coreClass)
        assert createdFile.uuid == self.instance.uuid
        assert createdFile.logEntryCount == 2
        assert createdFile == self.instance

        with self.assertRaises(TypeError):
            self.coreClass.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            self.coreClass.__init_from_dict__({"filePath": self.samplePath})
        with self.assertRaises(KeyError):
            self.coreClass.__init_from_dict__(File(self.samplePath).to_dict())

    def test_convert_log_summary(self):
        assert self.coreClass.convert_log_summary(False) == {"logIsAnalyzed": False, "logEntryCount": -1, "logDamagedLineCount": -1, "logLevelCounts": {}, "logFirstDatetimeIsoFormat": "", "logLastDatetimeIsoFormat": ""}
        assert self.coreClass.convert_log_summary(self.toolClass.read_log_summary(self.samplePath)) == {"logIsAnalyzed": True, "logEntryCount": 2, "logDamagedLineCount": 0, "logLevelCounts": self.levelCounts, "logFirstDatetimeIsoFormat": "2026-01-01T08:00:00+00:00", "logLastDatetimeIsoFormat": "2026-01-01T09:00:00+00:00"}

    def test_search_log_informations(self):
        assert self.coreClass.search_log_informations(self.samplePath)["logEntryCount"] == 2
        assert self.coreClass.search_log_informations(self.samplePath, withAnalysis=False)["logEntryCount"] == -1
        assert self.coreClass.search_log_informations("")["logIsAnalyzed"] == False

    def test_search_file_informations(self):
        informations = self.coreClass.search_file_informations(self.samplePath)
        assert informations["filePath"] == self.samplePath
        assert informations["logEntryCount"] == 2
        assert self.coreClass.search_file_informations(self.samplePath, False)["logIsAnalyzed"] == False
        assert self.coreClass.search_file_informations("")["logIsAnalyzed"] == False

    def test_check_methods(self):
        assert self.instance.check_attributes_conformity() == True

        for attrName, badValues in [("logIsAnalyzed", ["bad", 1]), ("logEntryCount", ["bad", 1.5]), ("logDamagedLineCount", ["bad", None]), ("logLevelCounts", ["bad", {1: 1}, {"INFO": "bad"}])]:
            checkMethod = getattr(self.instance, f"check_{attrName}_conformity")
            validValue = getattr(self.instance, attrName)
            assert checkMethod() == True

            for badValue in badValues:
                setattr(self.instance, f"_{attrName}", badValue)
                assert checkMethod() == False
                assert self.instance.check_attributes_conformity() == False
            setattr(self.instance, f"_{attrName}", validValue)

        # the calculated properties are replaced on the class
        for attrName, badValue in [("logIsValid", "bad"), ("logFirstDatetime", "bad"), ("logLastDatetime", 123), ("logFirstDatetimeIsoFormat", 123), ("logLastDatetimeIsoFormat", None)]:
            checkMethod = getattr(self.instance, f"check_{attrName}_conformity")
            assert checkMethod() == True
            with mock.patch.object(self.coreClass, attrName, new=badValue):
                assert checkMethod() == False
                assert self.instance.check_attributes_conformity() == False

        self.instance._fileSize = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_update(self):
        otherPath = str(Path(self.directory) / "other.log")
        FileTool.write_file(otherPath, "")

        assert self.instance.update({"filePath": otherPath, "description": "updated"}) == True
        assert self.instance.logEntryCount == 0
        assert self.instance.description == "updated"
        assert self.instance.update({"logEntryCount": 5}) == False
        assert self.instance.logEntryCount == 0

    def test__str__(self):
        assert "fileName: sample.log" in str(self.instance)
        assert "logIsValid: True" in str(self.instance)
        assert "logEntryCount: 2" in str(self.instance)
        assert "logLastDatetimeIsoFormat: 2026-01-01T09:00:00" in str(self.instance)
        assert str(self.instance).count("filePath:") == 1
        self.instance._logEntryCount = "bad"
        assert str(self.instance) == "class not conform"
