"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.failedCheckBytesLogFileEquality import *

class Test_failedCheckBytesLogFileEquality_u(unittest.TestCase):
    """
        testing class of the FailedCheckBytesLogFileEquality

            attribute:
                failedCheckBytesLogFileEquality: class to test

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
        self.failedCheckBytesLogFileEquality = FailedCheckBytesLogFileEquality(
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
            event="failed check bytes log file equality",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedCheckBytesLogFileEquality",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedCheckBytesLogFileEquality",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedCheckFileEqualityTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedCheckBytesLogFileEquality, FailedCheckBytesLogFileEquality)
        assert isinstance(self.failedCheckBytesLogFileEquality, FileComparisonError)
        assert isinstance(self.failedCheckBytesLogFileEquality, ClassComparisonError)
        assert isinstance(self.failedCheckBytesLogFileEquality, ClassComparisonEvent)
        assert isinstance(self.failedCheckBytesLogFileEquality, ClassError)
        assert isinstance(self.failedCheckBytesLogFileEquality, BytesLogFileError)
        assert isinstance(self.failedCheckBytesLogFileEquality, BytesLogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileEquality, ClassEvent)
        assert isinstance(self.failedCheckBytesLogFileEquality, Error)
        assert isinstance(self.failedCheckBytesLogFileEquality, Event)
        assert isinstance(self.failedCheckBytesLogFileEquality, MainClass)
        assert isinstance(self.failedCheckBytesLogFileEquality, Exception)

        assert self.failedCheckBytesLogFileEquality.id == 1
        assert self.failedCheckBytesLogFileEquality.comparedId == 99
        assert self.failedCheckBytesLogFileEquality.comparedClassUuid == "compared-target-uuid-5678"
        assert self.failedCheckBytesLogFileEquality.targetId == 42
        assert self.failedCheckBytesLogFileEquality.eventType == "bytesLogFileComparisonError"
        assert self.failedCheckBytesLogFileEquality.event == "failed check bytes log file equality"
        assert self.failedCheckBytesLogFileEquality.eventCode == 500
        assert self.failedCheckBytesLogFileEquality.classType == "FailedCheckBytesLogFileEquality"
        assert self.failedCheckBytesLogFileEquality.className == "FailedCheckBytesLogFileEquality"
        assert self.failedCheckBytesLogFileEquality.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedCheckBytesLogFileEquality(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.comparedId == 0
        assert defaultErr.comparedClassUuid == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "bytesLogFileComparisonError"
        assert defaultErr.event == "failed check bytes log file equality"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedCheckBytesLogFileEquality"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedCheckBytesLogFileEquality):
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
            FailedCheckBytesLogFileEquality(comparedId="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileEquality(comparedClassUuid=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileEquality(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedCheckBytesLogFileEquality.to_dict()
        createdError = FailedCheckBytesLogFileEquality.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedCheckBytesLogFileEquality)
        assert isinstance(createdError, FileComparisonError)
        assert isinstance(createdError, BytesLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.comparedId == 99
        assert createdError.comparedClassUuid == "compared-target-uuid-5678"
        assert createdError.eventType == "bytesLogFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileEquality.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileEquality.__init_from_dict__({"comparedId": 99})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedCheckBytesLogFileEquality.to_json()
        createdError = FailedCheckBytesLogFileEquality.__init_from_json__(validJson)

        assert isinstance(createdError, FailedCheckBytesLogFileEquality)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesLogFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileEquality.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileEquality.__init_from_json__(json.dumps({"comparedId": 99}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedCheckBytesLogFileEquality.to_bytes()
        createdError = FailedCheckBytesLogFileEquality.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedCheckBytesLogFileEquality)
        assert isinstance(createdError, FileComparisonError)
        assert createdError.comparedId == 99
        assert createdError.eventType == "bytesLogFileComparisonError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileEquality.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckBytesLogFileEquality.__init_from_bytes__(json.dumps({"comparedId": 99}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedCheckBytesLogFileEquality.set_target_from_file, self.failedCheckBytesLogFileEquality.set_target_from_instance):
            self.failedCheckBytesLogFileEquality.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileEquality.targetId == 55
            assert self.failedCheckBytesLogFileEquality.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileEquality.targetClassName == "CustomFile"
            assert self.failedCheckBytesLogFileEquality.targetClassId == 12
            assert self.failedCheckBytesLogFileEquality.targetClassCode == 0x120
            assert self.failedCheckBytesLogFileEquality.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileEquality.targetFileName == sourceFile.fileName
            assert self.failedCheckBytesLogFileEquality.targetFileSize == sourceFile.fileSize
            assert self.failedCheckBytesLogFileEquality.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedCheckBytesLogFileEquality.targetId == 55
            assert self.failedCheckBytesLogFileEquality.targetFileSize == sourceFile.fileSize

        self.failedCheckBytesLogFileEquality.lock()
        assert self.failedCheckBytesLogFileEquality.set_target_from_file(sourceFile) == False
        assert self.failedCheckBytesLogFileEquality.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedCheckBytesLogFileEquality.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedCheckBytesLogFileEquality(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedCheckBytesLogFileEquality.update({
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
        assert self.failedCheckBytesLogFileEquality.targetFilePath == "data/updated.log"
        assert self.failedCheckBytesLogFileEquality.targetFileName == "updated.log"
        assert self.failedCheckBytesLogFileEquality.targetFileSize == 88
        assert self.failedCheckBytesLogFileEquality.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedCheckBytesLogFileEquality.targetId == 43
        assert self.failedCheckBytesLogFileEquality.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedCheckBytesLogFileEquality(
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
            event="failed check bytes log file equality_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedCheckFileEquality_identity",
            description="instance of failed check bytes log file equality error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedCheckFileEquality_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed check bytes log file equality error_identity",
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
                FailedCheckBytesLogFileEquality.__init_from_dict__(instance.to_dict()),
                FailedCheckBytesLogFileEquality.__init_from_json__(instance.to_json()),
                FailedCheckBytesLogFileEquality.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedCheckBytesLogFileEquality, FileEvent)
        assert isinstance(self.failedCheckBytesLogFileEquality, FileError)
        assert isinstance(self.failedCheckBytesLogFileEquality, FileComparisonError)
        assert isinstance(self.failedCheckBytesLogFileEquality, FailedCheckFileEquality)
        assert isinstance(self.failedCheckBytesLogFileEquality, BytesFileEvent)
        assert isinstance(self.failedCheckBytesLogFileEquality, BytesFileError)
        assert isinstance(self.failedCheckBytesLogFileEquality, BytesFileComparisonError)
        assert isinstance(self.failedCheckBytesLogFileEquality, FailedCheckBytesFileEquality)
        assert isinstance(self.failedCheckBytesLogFileEquality, LogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileEquality, LogFileError)
        assert isinstance(self.failedCheckBytesLogFileEquality, LogFileComparisonError)
        assert isinstance(self.failedCheckBytesLogFileEquality, FailedCheckLogFileEquality)
        assert isinstance(self.failedCheckBytesLogFileEquality, BytesLogFileEvent)
        assert isinstance(self.failedCheckBytesLogFileEquality, BytesLogFileError)
        assert isinstance(self.failedCheckBytesLogFileEquality, BytesLogFileComparisonError)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.failedCheckBytesLogFileEquality.set_target_from_file, self.failedCheckBytesLogFileEquality.set_target_from_instance):
            self.failedCheckBytesLogFileEquality.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileEquality.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileEquality.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileEquality.targetBytesIsAnalyzed == True
            assert self.failedCheckBytesLogFileEquality.targetBytesFormat == "png"
            assert self.failedCheckBytesLogFileEquality.targetBytesIsBinary == True

            checksum = self.failedCheckBytesLogFileEquality.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesLogFileEquality.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = FailedCheckBytesLogFileEquality()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileEquality(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileEquality(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileEquality(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.failedCheckBytesLogFileEquality, attrName, newValue)
            assert getattr(self.failedCheckBytesLogFileEquality, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesLogFileEquality, attrName, badValue)

            assert getattr(self.failedCheckBytesLogFileEquality, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.failedCheckBytesLogFileEquality, attrName)
            assert getattr(self.failedCheckBytesLogFileEquality, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesLogFileEquality, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesLogFileEquality, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesLogFileEquality.check_attributes_conformity() == False
            assert self.failedCheckBytesLogFileEquality.to_dict() == {}
            assert str(self.failedCheckBytesLogFileEquality) == "class not conform"

            setattr(self.failedCheckBytesLogFileEquality, f"_{attrName}", goodValue)
            assert self.failedCheckBytesLogFileEquality.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.failedCheckBytesLogFileEquality.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.failedCheckBytesLogFileEquality.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = FailedCheckBytesLogFileEquality(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesLogFileEquality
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

        for setTarget in (self.failedCheckBytesLogFileEquality.set_target_from_file, self.failedCheckBytesLogFileEquality.set_target_from_instance):
            self.failedCheckBytesLogFileEquality.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedCheckBytesLogFileEquality.targetClassUuid == sourceFile.uuid
            assert self.failedCheckBytesLogFileEquality.targetFilePath == sourceFile.filePath
            assert self.failedCheckBytesLogFileEquality.targetLogIsValid == True
            assert self.failedCheckBytesLogFileEquality.targetLogEntryCount == 2
            assert self.failedCheckBytesLogFileEquality.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedCheckBytesLogFileEquality.targetLogIsValid == False
            assert self.failedCheckBytesLogFileEquality.targetLogEntryCount == 2
            assert self.failedCheckBytesLogFileEquality.targetLogDamagedLineCount == 1

            checksum = self.failedCheckBytesLogFileEquality.checksum
            assert setTarget(basicFile) == False
            assert self.failedCheckBytesLogFileEquality.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedCheckBytesLogFileEquality()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileEquality(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileEquality(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedCheckBytesLogFileEquality(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedCheckBytesLogFileEquality, attrName, newValue)
            assert getattr(self.failedCheckBytesLogFileEquality, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckBytesLogFileEquality, attrName, badValue)

            assert getattr(self.failedCheckBytesLogFileEquality, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedCheckBytesLogFileEquality, attrName)
            assert getattr(self.failedCheckBytesLogFileEquality, f"check_{attrName}_conformity")() == True

            setattr(self.failedCheckBytesLogFileEquality, f"_{attrName}", badValue)
            assert getattr(self.failedCheckBytesLogFileEquality, f"check_{attrName}_conformity")() == False
            assert self.failedCheckBytesLogFileEquality.check_attributes_conformity() == False
            assert self.failedCheckBytesLogFileEquality.to_dict() == {}
            assert str(self.failedCheckBytesLogFileEquality) == "class not conform"

            setattr(self.failedCheckBytesLogFileEquality, f"_{attrName}", goodValue)
            assert self.failedCheckBytesLogFileEquality.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedCheckBytesLogFileEquality.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedCheckBytesLogFileEquality.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedCheckBytesLogFileEquality(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedCheckBytesLogFileEquality
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedCheckBytesLogFileEquality.to_dict()
        checksum = self.failedCheckBytesLogFileEquality.checksum

        assert self.failedCheckBytesLogFileEquality.update("not_a_dict") == False
        assert self.failedCheckBytesLogFileEquality.update({"unknownKey": 1}) == False
        assert self.failedCheckBytesLogFileEquality.from_dict("not_a_dict") == False
        assert self.failedCheckBytesLogFileEquality.from_dict({"targetLogIsValid": False}) == False
        assert self.failedCheckBytesLogFileEquality.checksum == checksum

        with mock.patch.object(FailedCheckBytesFileEquality, "to_dict", return_value=False):
            assert self.failedCheckBytesLogFileEquality.to_dict() == {}
        with mock.patch.object(FailedCheckBytesFileEquality, "from_dict", return_value=False):
            assert self.failedCheckBytesLogFileEquality.from_dict(data) == False
        with mock.patch.object(FailedCheckBytesFileEquality, "check_attributes_conformity", return_value=False):
            assert self.failedCheckBytesLogFileEquality.check_attributes_conformity() == False

        self.failedCheckBytesLogFileEquality.lock()
        assert self.failedCheckBytesLogFileEquality.update({"targetLogIsValid": False}) == False
        assert self.failedCheckBytesLogFileEquality.from_dict(data) == False