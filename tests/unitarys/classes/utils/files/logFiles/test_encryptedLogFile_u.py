"""extra import"""
import tempfile
import unittest
from pathlib import Path
from datetime import datetime, timezone
from unittest import mock

"""core imports"""
from classes.utils.files.logFiles.encryptedLogFile import *
from tests.commons.commonClassTests_u import *

# secret keys only used by these tests
SECRET_KEY = "secret key of the tests, 32 characters or more"
OTHER_KEY = "other secret key of the tests, 32 characters or more"

class Test_encryptedLogFile_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFile

            heritage:
                CommonClassTests_u

            test list:
                creation
                creation without file
                readOnly properties
                check of each attribute
                restore_file_informations
                to_dict, from_dict
                __str__
                analyze
                informations of the log
                search_encrypted_informations
                search_log_informations, search_content_informations
                append_log_entry, read_log_entries
                read_content, write_content
    """

    coreClass = EncryptedLogFile

    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FileTool.get_file_path(self.tempDir.name)
        self.samplePath = str(Path(self.directory) / "journal été.log")
        self.instance = EncryptedLogFile(filePath=self.samplePath, id=1, readOnly=False, description="testDescription", tags=["encryptedTag"], timeToLive=60, priority=2)
        for hour, level in [(8, "INFO"), (9, "ERROR")]:
            assert self.instance.append_log_entry(f"message {hour}", SECRET_KEY, level=level, sourceName="scanner", entryDatetime=datetime(2026, 1, 1, hour, tzinfo=timezone.utc)) == True
        assert self.instance.analyze(SECRET_KEY) == True

    def tearDown(self):
        self.tempDir.cleanup()

    def test_creation(self):
        assert self.instance.filePath == self.samplePath
        assert self.instance.fileExists == True
        assert self.instance.id == 1
        assert self.instance.encryptedIsAnalyzed == True

        # without the secret key, only the outside of the file is known
        otherInstance = EncryptedLogFile(self.samplePath)
        assert otherInstance.classType == otherInstance.className == "EncryptedLogFile"
        assert otherInstance.encryptedIsAnalyzed == False
        assert otherInstance.encryptedFormat == "SEN1"
        assert otherInstance.encryptedIsValid == True
        assert otherInstance.isConform == True
        assert otherInstance.logIsAnalyzed == False
        assert otherInstance.logIsValid == False
        assert otherInstance.logEntryCount == -1

        with self.assertRaises(TypeError):
            EncryptedLogFile(filePath=123)
        with self.assertRaises(TypeError):
            EncryptedLogFile(includeChecksum="bad")

    def test_creation_without_file(self):
        for instance in (EncryptedLogFile(), EncryptedLogFile(str(Path(self.directory) / "missing.sen")), EncryptedLogFile(self.directory)):
            assert instance.isConform == True
            assert instance.fileExists == False
            assert instance.encryptedIsAnalyzed == False
            assert instance.encryptedFormat == ""
            assert instance.encryptedIsValid == False

    def test_readOnly_properties(self):
        for attrName in ["encryptedIsAnalyzed", "encryptedFormat", "encryptedIsValid", "logIsAnalyzed", "logEntryCount", "logDamagedLineCount", "logLevelCounts"]:
            with self.assertRaises(PermissionError):
                setattr(self.instance, attrName, getattr(self.instance, attrName))

    def test_check_methods(self):
        assert self.instance.check_attributes_conformity() == True

        for attrName, badValue in [("encryptedIsAnalyzed", "bad"), ("encryptedFormat", 123), ("encryptedIsValid", "bad"), ("logIsAnalyzed", "bad"), ("logEntryCount", "bad"), ("logDamagedLineCount", "bad"), ("logLevelCounts", {"INFO": "1"})]:
            validValue = getattr(self.instance, attrName)
            assert getattr(self.instance, f"check_{attrName}_conformity")() == True
            setattr(self.instance, f"_{attrName}", badValue)
            assert getattr(self.instance, f"check_{attrName}_conformity")() == False
            assert self.instance.check_attributes_conformity() == False
            assert self.instance.to_dict() == {}
            assert str(self.instance) == "class not conform"
            setattr(self.instance, f"_{attrName}", validValue)

        self.instance._fileSize = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_restore_file_informations(self):
        informations = self.instance.to_dict()
        otherInstance = EncryptedLogFile(readOnly=False)

        for key, badValue in [("encryptedIsAnalyzed", "bad"), ("encryptedFormat", 123), ("encryptedIsValid", "bad"), ("logIsAnalyzed", "bad"), ("logEntryCount", "bad"), ("logDamagedLineCount", "bad"), ("logLevelCounts", {"INFO": "1"})]:
            with self.assertRaises(TypeError):
                otherInstance.restore_file_informations(informations | {key: badValue})
        with self.assertRaises(KeyError):
            otherInstance.restore_file_informations({})
        assert otherInstance.encryptedFormat == ""

        with mock.patch.object(EncryptedFile, "restore_file_informations", return_value=False):
            assert otherInstance.restore_file_informations(informations) == False
        assert otherInstance.restore_file_informations(informations) == True
        assert otherInstance.encryptedIsAnalyzed == True

    def test_to_dict_and_from_dict(self):
        exported = self.instance.to_dict()
        for attrName in ["encryptedIsAnalyzed", "encryptedFormat", "encryptedIsValid", "logIsAnalyzed", "logEntryCount", "logDamagedLineCount", "logLevelCounts"]:
            assert exported[attrName] == getattr(self.instance, attrName)
        assert "checksum" not in self.instance.to_dict(excludeChecksum=True)

        rebuilt = EncryptedLogFile(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.instance
        assert rebuilt.from_dict(exported | {"encryptedFormat": "forged", "id": "bad"}) == False
        assert rebuilt == self.instance

        with mock.patch.object(EncryptedFile, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        for text in ["encryptedFormat: SEN1", "logIsValid: True", "logEntryCount: 2", "logFirstDatetimeIsoFormat: 2026-01-01T08:00:00+00:00"]:
            assert text in str(self.instance)
        assert str(self.instance).count("filePath:") == 1

    def test_analyze(self):
        # the informations of the content are forgotten by a refresh, which has no secret key
        assert self.instance.refresh() == True
        assert self.instance.encryptedIsAnalyzed == False
        assert self.instance.encryptedIsValid == True

        for badKey in (OTHER_KEY, "too short", None):
            assert self.instance.analyze(badKey) == False
            assert self.instance.encryptedIsAnalyzed == False

        version = self.instance.instanceVersion
        assert self.instance.analyze(SECRET_KEY) == True
        assert self.instance.encryptedIsAnalyzed == True
        assert self.instance.instanceVersion == version + 1

        self.instance.lock()
        assert self.instance.analyze(SECRET_KEY) == False
        assert self.instance.encryptedIsAnalyzed == True
        assert EncryptedLogFile(readOnly=False).analyze(SECRET_KEY) == False

        with self.assertRaises(TypeError):
            EncryptedLogFile(readOnly=False).restore_file_informations(self.instance.to_dict() | {"logFirstDatetimeIsoFormat": 123})

    def test_log_informations(self):
        assert self.instance.logIsAnalyzed == True
        assert self.instance.logIsValid == True
        assert self.instance.logEntryCount == 2
        assert self.instance.logDamagedLineCount == 0
        assert self.instance.logLevelCounts == {"DEBUG": 0, "INFO": 1, "WARNING": 0, "ERROR": 1, "CRITICAL": 0}
        assert self.instance.logFirstDatetime == datetime(2026, 1, 1, 8, tzinfo=timezone.utc)
        assert self.instance.logLastDatetime == datetime(2026, 1, 1, 9, tzinfo=timezone.utc)

        FileTool.append_file(self.samplePath, "damaged line\n")
        assert self.instance.analyze(SECRET_KEY) == True
        assert self.instance.logIsValid == False
        assert self.instance.logDamagedLineCount == 1

        # analyze is an explicit request: the log is read whatever includeChecksum
        self.instance.includeChecksum = False
        assert self.instance.analyze(SECRET_KEY) == True
        assert self.instance.fileChecksum == ""
        assert self.instance.logEntryCount == 2

    def test_search_encrypted_informations(self):
        firstLine = Path(self.samplePath).read_bytes().split(b"\n")[0]

        for content, awaitedFormat, isValid in [
            (firstLine, "SEN1", True),
            (b"\xef\xbb\xbf" + firstLine + b"\r\n", "SEN1", True),
            (firstLine[:9], "SEN1", False),
            (b"", "", False),
            (b"text in clear\n", "", False),
            (b"\xff\xfe", "", False)
        ]:
            Path(self.samplePath).write_bytes(content)
            assert EncryptedLogFile.search_encrypted_informations(self.samplePath) == {"encryptedIsAnalyzed": False, "encryptedFormat": awaitedFormat, "encryptedIsValid": isValid}

        # an entry longer than the sample is recognized
        Path(self.samplePath).unlink()
        assert self.instance.append_log_entry("very long message " * 5000, SECRET_KEY) == True
        assert self.instance.refresh() == True
        assert self.instance.encryptedIsValid == True

    def test_search_log_informations(self):
        for withAnalysis in (True, False):
            assert EncryptedLogFile.search_log_informations(self.samplePath, withAnalysis) == EncryptedLogFile.convert_log_summary(False)

        assert EncryptedLogFile.search_content_informations(self.samplePath, SECRET_KEY)["logEntryCount"] == 2
        assert EncryptedLogFile.search_content_informations(self.samplePath, SECRET_KEY)["encryptedIsAnalyzed"] == True
        assert EncryptedLogFile.search_content_informations(self.samplePath, OTHER_KEY)["encryptedIsAnalyzed"] == False
        assert EncryptedLogFile.search_content_informations(self.samplePath, OTHER_KEY)["logEntryCount"] == -1

    def test_append_and_read_log_entries(self):
        assert self.instance.append_log_entry("default values", SECRET_KEY) == True
        assert self.instance.logEntryCount == 2
        assert self.instance.analyze(SECRET_KEY) == True
        assert self.instance.logEntryCount == 3

        entries = self.instance.read_log_entries(SECRET_KEY)
        assert [entry["message"] for entry in entries] == ["message 8", "message 9", "default values"]
        assert entries[2]["level"] == "INFO"
        assert entries[2]["sourceName"] == "senna core"

        for filters, awaitedMessages in [
            ({"minimumLevel": "ERROR"}, ["message 9"]),
            ({"endDatetime": datetime(2026, 1, 1, 8, tzinfo=timezone.utc)}, ["message 8"]),
            ({"startDatetime": datetime(2026, 1, 1, 9, tzinfo=timezone.utc), "sourceName": "scanner"}, ["message 9"]),
            ({"searchedMessage": "default"}, ["default values"]),
            ({"maxEntries": 1}, ["default values"])
        ]:
            assert [entry["message"] for entry in self.instance.read_log_entries(SECRET_KEY, **filters)] == awaitedMessages
        assert self.instance.read_log_entries(OTHER_KEY) is False
        assert self.instance.read_log_entries(OTHER_KEY, defaultValue=None) is None

        assert self.instance.append_log_entry(123, SECRET_KEY) == False
        assert self.instance.append_log_entry("message", "too short") == False
        self.instance.lock()
        assert self.instance.append_log_entry("locked", SECRET_KEY) == False
        assert len(self.instance.read_log_entries(SECRET_KEY)) == 3

    def test_read_and_write_content(self):
        assert self.instance.read_content(SECRET_KEY) == (
            b"2026-01-01T08:00:00.000000+00:00\tINFO\tscanner\tmessage 8\n"
            b"2026-01-01T09:00:00.000000+00:00\tERROR\tscanner\tmessage 9\n"
        )
        assert self.instance.read_content(OTHER_KEY) is False
        assert self.instance.read_content(OTHER_KEY, defaultValue=None) is None

        # a log is never replaced by another content
        assert self.instance.write_content(b"content", SECRET_KEY) == False
        assert len(self.instance.read_log_entries(SECRET_KEY)) == 2
