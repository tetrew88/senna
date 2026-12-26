"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.failedCheckBytesLogFileDiff import *

class Test_failedCheckBytesLogFileDiff_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileDiff

            attribute:
                failedCheckBytesLogFileDiff: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.failedCheckBytesLogFileDiff = FailedCheckBytesLogFileDiff(
            id=1,
            comparedId=99,
            comparedClassUuid="compared-target-uuid-5678",
            comparedClassName="ComparedTargetFile",
            comparedClassId=20,
            comparedClassCode=0x200,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesLogFileComparisonError",
            event="failed check bytes log file diff",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesLogFileDiff",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesLogFileDiff",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileDiffTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckBytesLogFileDiff, FailedCheckBytesLogFileDiff)
        assert isinstance(self.failedCheckBytesLogFileDiff, FileComparisonError)
        assert isinstance(self.failedCheckBytesLogFileDiff, ClassComparisonError)
        assert isinstance(self.failedCheckBytesLogFileDiff, ClassComparisonEvent)
        assert isinstance(self.failedCheckBytesLogFileDiff, ClassError)
        assert isinstance(self.failedCheckBytesLogFileDiff, BytesLogFileError)
        assert isinstance(self.failedCheckBytesLogFileDiff, BytesLogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileDiff, ClassEvent)
        assert isinstance(self.failedCheckBytesLogFileDiff, Error)
        assert isinstance(self.failedCheckBytesLogFileDiff, Event)
        assert isinstance(self.failedCheckBytesLogFileDiff, MainClass)
        assert isinstance(self.failedCheckBytesLogFileDiff, Exception)

        assert self.failedCheckBytesLogFileDiff.id == 1
        assert self.failedCheckBytesLogFileDiff.comparedId == 99
        assert self.failedCheckBytesLogFileDiff.comparedClassUuid == "compared-target-uuid-5678"
        assert self.failedCheckBytesLogFileDiff.targetId == 42
        assert self.failedCheckBytesLogFileDiff.eventType == "bytesLogFileComparisonError"
        assert self.failedCheckBytesLogFileDiff.event == "failed check bytes log file diff"
        assert self.failedCheckBytesLogFileDiff.eventCode == 500
        assert self.failedCheckBytesLogFileDiff.classType == "FailedCheckBytesLogFileDiff"
        assert self.failedCheckBytesLogFileDiff.className == "FailedCheckBytesLogFileDiff"
        assert self.failedCheckBytesLogFileDiff.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesLogFileDiff(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileComparisonError"
        assert defaultErr.event == "failed check bytes log file diff"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesLogFileDiff"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesLogFileDiff):
            raise defaultErr
        with self.assertRaises(FileComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonError):
            raise defaultErr
        with self.assertRaises(ClassComparisonEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(BytesLogFileError):
            raise defaultErr
        with self.assertRaises(BytesLogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileDiff(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileDiff(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileDiff(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesLogFileDiff.to_dict()
        createdError = FailedCheckBytesLogFileDiff.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesLogFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "bytesLogFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileDiff.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileDiff.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesLogFileDiff.to_json()
        createdError = FailedCheckBytesLogFileDiff.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesLogFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesLogFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileDiff.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileDiff.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesLogFileDiff.to_bytes()
        createdError = FailedCheckBytesLogFileDiff.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesLogFileDiff)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesLogFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileDiff.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileDiff.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = BytesLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedCheckBytesLogFileDiff.set_target_from_file, self.failedCheckBytesLogFileDiff.set_target_from_instance):
            self.failedCheckBytesLogFileDiff.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileDiff.targetId == 55
            assert self.failedCheckBytesLogFileDiff.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileDiff.targetClassName == "CustomFile"
            assert self.failedCheckBytesLogFileDiff.targetClassId == 12
            assert self.failedCheckBytesLogFileDiff.targetClassCode == 0x120
            assert self.failedCheckBytesLogFileDiff.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileDiff.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesLogFileDiff.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesLogFileDiff.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesLogFileDiff.targetId == 55
            assert self.failedCheckBytesLogFileDiff.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesLogFileDiff.lock()
        assert self.failedCheckBytesLogFileDiff.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesLogFileDiff.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesLogFileDiff.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesLogFileDiff(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesLogFileDiff.update({
            "targetBytesIsAnalyzed": True,
            "targetBytesFormat": "png",
            "targetBytesIsBinary": True,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedCheckBytesLogFileDiff.targetFilePath == "data/updated.log"
        assert self.failedCheckBytesLogFileDiff.targetFileName == "updated.log"
        assert self.failedCheckBytesLogFileDiff.targetFileSize == 88
        assert self.failedCheckBytesLogFileDiff.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesLogFileDiff.targetId == 43
        assert self.failedCheckBytesLogFileDiff.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesLogFileDiff(
            comparedId=1,
            comparedClassUuid="_identity",
            comparedClassName="_identity",
            comparedClassId=1,
            comparedClassCode=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="_identity",
            targetBytesIsBinary=True,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
            targetFilePath="_identity",
            targetFileName="_identity",
            targetFileSize=1,
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileComparisonError_identity",
            event="failed check bytes log file diff_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileDiff_identity",
            description="instance of failed check bytes log file diff error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileDiff_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes log file diff error_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_restore_identity_all_values(self):
        instance = self.build_identity_instance()
        data = {
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }

        assert instance.restore_identity(data) == True
        assert instance.uuid == "restored-uuid"
        assert instance.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert instance.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"


    def test_restore_identity_empty_dict(self):
        instance = self.build_identity_instance()
        checksum = instance.checksum

        assert instance.restore_identity({}) == False
        assert instance.checksum == checksum


    def test_restore_identity_invalid_values(self):
        instance = self.build_identity_instance()

        with self.assertRaises(TypeError):
            instance.restore_identity({"uuid": 42})

        with self.assertRaises(ValueError):
            instance.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})


    def test_init_from_dict_json_bytes_keep_identity(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()

        with freeze_time("2026-02-02 12:00:00"):
            rebuiltInstances = [
                FailedCheckBytesLogFileDiff.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesLogFileDiff.__init_from_json__(instance.to_json()),
                FailedCheckBytesLogFileDiff.__init_from_bytes__(instance.to_bytes())
            ]

        for rebuilt in rebuiltInstances:
            assert rebuilt.uuid == instance.uuid
            assert rebuilt.instantiationDatetime == instance.instantiationDatetime
            assert rebuilt.lastModificationDatetime == instance.lastModificationDatetime
            assert rebuilt.checksum == instance.checksum
            assert rebuilt == instance


    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-01-01 10:00:00"):
            instance = self.build_identity_instance()
            checksum = instance.checksum

        with freeze_time("2026-02-02 12:00:00"):
            clone = instance.clone()

            assert clone.uuid != instance.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)
            assert clone.lastModificationDatetime == datetime.now(timezone.utc)

        assert instance.checksum == checksum
        original = instance.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original:
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key


    def test_unlock_updates_version_only_when_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        version = instance.instanceVersion

        assert instance.unlock() == True
        assert instance.instanceVersion == version + 1
        assert instance.unlock() == False
        assert instance.instanceVersion == version + 1


    def test_containers_are_same_object_when_writable(self):
        instance = self.build_identity_instance()

        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedCheckBytesLogFileDiff, FileEvent)
        assert isinstance(self.failedCheckBytesLogFileDiff, FileError)
        assert isinstance(self.failedCheckBytesLogFileDiff, FileComparisonError)
        assert isinstance(self.failedCheckBytesLogFileDiff, FailedCheckFileDiff)
        assert isinstance(self.failedCheckBytesLogFileDiff, BytesFileEvent)
        assert isinstance(self.failedCheckBytesLogFileDiff, BytesFileError)
        assert isinstance(self.failedCheckBytesLogFileDiff, BytesFileComparisonError)
        assert isinstance(self.failedCheckBytesLogFileDiff, FailedCheckBytesFileDiff)
        assert isinstance(self.failedCheckBytesLogFileDiff, LogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileDiff, LogFileError)
        assert isinstance(self.failedCheckBytesLogFileDiff, LogFileComparisonError)
        assert isinstance(self.failedCheckBytesLogFileDiff, FailedCheckLogFileDiff)
        assert isinstance(self.failedCheckBytesLogFileDiff, BytesLogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileDiff, BytesLogFileError)
        assert isinstance(self.failedCheckBytesLogFileDiff, BytesLogFileComparisonError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedCheckBytesLogFileDiff.set_target_from_file, self.failedCheckBytesLogFileDiff.set_target_from_instance):
            self.failedCheckBytesLogFileDiff.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileDiff.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileDiff.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileDiff.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesLogFileDiff.targetBytesFormat == "png"
            assert self.failedCheckBytesLogFileDiff.targetBytesIsBinary == True

            checksum = self.failedCheckBytesLogFileDiff.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesLogFileDiff.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesLogFileDiff()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileDiff(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileDiff(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileDiff(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesLogFileDiff, attrName, newValue)
            assert getattr(self.failedCheckBytesLogFileDiff, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesLogFileDiff, attrName, badValue)

            assert getattr(self.failedCheckBytesLogFileDiff, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesLogFileDiff, attrName)
            assert getattr(self.failedCheckBytesLogFileDiff, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesLogFileDiff, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesLogFileDiff, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesLogFileDiff.check_attributes_conformity() == False
            assert self.failedCheckBytesLogFileDiff.to_dict() == {}
            assert str(self.failedCheckBytesLogFileDiff) == "class not conform"

            setattr(self.failedCheckBytesLogFileDiff, f"_{attrName}", goodValue)
            assert self.failedCheckBytesLogFileDiff.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesLogFileDiff.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesLogFileDiff.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesLogFileDiff(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesLogFileDiff
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert BytesLogFileTool.append_log_entry(filePath, "start".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, "failure".encode(BYTES_ENCODING), level="ERROR") == True
            sourceFile = BytesLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = BytesLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.failedCheckBytesLogFileDiff.set_target_from_file, self.failedCheckBytesLogFileDiff.set_target_from_instance):
            self.failedCheckBytesLogFileDiff.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileDiff.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileDiff.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileDiff.targetLogIsValid == True
            assert self.failedCheckBytesLogFileDiff.targetLogEntryCount == 2
            assert self.failedCheckBytesLogFileDiff.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedCheckBytesLogFileDiff.targetLogIsValid == False
            assert self.failedCheckBytesLogFileDiff.targetLogEntryCount == 2
            assert self.failedCheckBytesLogFileDiff.targetLogDamagedLineCount == 1

            checksum = self.failedCheckBytesLogFileDiff.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesLogFileDiff.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedCheckBytesLogFileDiff()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileDiff(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileDiff(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileDiff(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedCheckBytesLogFileDiff, attrName, newValue)
            assert getattr(self.failedCheckBytesLogFileDiff, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesLogFileDiff, attrName, badValue)

            assert getattr(self.failedCheckBytesLogFileDiff, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckBytesLogFileDiff, attrName)
            assert getattr(self.failedCheckBytesLogFileDiff, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesLogFileDiff, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesLogFileDiff, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesLogFileDiff.check_attributes_conformity() == False
            assert self.failedCheckBytesLogFileDiff.to_dict() == {}
            assert str(self.failedCheckBytesLogFileDiff) == "class not conform"

            setattr(self.failedCheckBytesLogFileDiff, f"_{attrName}", goodValue)
            assert self.failedCheckBytesLogFileDiff.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedCheckBytesLogFileDiff.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedCheckBytesLogFileDiff.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedCheckBytesLogFileDiff(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesLogFileDiff
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedCheckBytesLogFileDiff.to_dict()
        checksum = self.failedCheckBytesLogFileDiff.checksum

        assert self.failedCheckBytesLogFileDiff.update("not_a_dict") == False
        assert self.failedCheckBytesLogFileDiff.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesLogFileDiff.from_dict("not_a_dict") == False
        assert self.failedCheckBytesLogFileDiff.from_dict({"targetLogIsValid": False}) == False
        assert self.failedCheckBytesLogFileDiff.checksum == checksum

        with mock.patch.object(FailedCheckBytesFileDiff, "to_dict", return_value=False):
            assert self.failedCheckBytesLogFileDiff.to_dict() == {}
        with mock.patch.object(FailedCheckBytesFileDiff, "from_dict", return_value=False):
            assert self.failedCheckBytesLogFileDiff.from_dict(data) == False
        with mock.patch.object(FailedCheckBytesFileDiff, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesLogFileDiff.check_attributes_conformity() == False

        self.failedCheckBytesLogFileDiff.lock()
        assert self.failedCheckBytesLogFileDiff.update({"targetLogIsValid": False}) == False
        assert self.failedCheckBytesLogFileDiff.from_dict(data) == False