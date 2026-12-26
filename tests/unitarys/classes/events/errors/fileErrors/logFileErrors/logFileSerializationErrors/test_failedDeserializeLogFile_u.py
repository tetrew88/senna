"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileSerializationErrors.failedDeserializeLogFile import *

class Test_failedDeserializeLogFile_u(unittest.TestCase):
    """
        testing class of the FailedDeserializeLogFile

            attribute:
                failedDeserializeLogFile: class to test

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
        self.failedDeserializeLogFile = FailedDeserializeLogFile(
            id=1,
            serializationFormat="json",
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
            eventType="logFileSerializationError",
            event="failed deserialize log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDeserializeLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDeserializeLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedDeserializeFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedDeserializeLogFile, FailedDeserializeLogFile)
        assert isinstance(self.failedDeserializeLogFile, FileSerializationError)
        assert isinstance(self.failedDeserializeLogFile, ClassSerializationError)
        assert isinstance(self.failedDeserializeLogFile, ClassSerializationEvent)
        assert isinstance(self.failedDeserializeLogFile, ClassError)
        assert isinstance(self.failedDeserializeLogFile, LogFileError)
        assert isinstance(self.failedDeserializeLogFile, LogFileEvent)
        assert isinstance(self.failedDeserializeLogFile, ClassEvent)
        assert isinstance(self.failedDeserializeLogFile, Error)
        assert isinstance(self.failedDeserializeLogFile, Event)
        assert isinstance(self.failedDeserializeLogFile, MainClass)
        assert isinstance(self.failedDeserializeLogFile, Exception)

        assert self.failedDeserializeLogFile.id == 1
        assert self.failedDeserializeLogFile.serializationFormat == "json"
        assert self.failedDeserializeLogFile.targetId == 42
        assert self.failedDeserializeLogFile.eventType == "logFileSerializationError"
        assert self.failedDeserializeLogFile.event == "failed deserialize log file"
        assert self.failedDeserializeLogFile.eventCode == 422
        assert self.failedDeserializeLogFile.classType == "FailedDeserializeLogFile"
        assert self.failedDeserializeLogFile.className == "FailedDeserializeLogFile"
        assert self.failedDeserializeLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDeserializeLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "logFileSerializationError"
        assert defaultErr.event == "failed deserialize log file"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDeserializeLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDeserializeLogFile):
            raise defaultErr
        with self.assertRaises(FileSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(LogFileError):
            raise defaultErr
        with self.assertRaises(LogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedDeserializeLogFile(serializationFormat=123)
        with self.assertRaises(TypeError):
            FailedDeserializeLogFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedDeserializeLogFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDeserializeLogFile.to_dict()
        createdError = FailedDeserializeLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDeserializeLogFile)
        assert isinstance(createdError, FileSerializationError)
        assert isinstance(createdError, LogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "logFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeLogFile.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDeserializeLogFile.to_json()
        createdError = FailedDeserializeLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDeserializeLogFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "logFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeLogFile.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDeserializeLogFile.to_bytes()
        createdError = FailedDeserializeLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDeserializeLogFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "logFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeLogFile.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = LogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedDeserializeLogFile.set_target_from_file, self.failedDeserializeLogFile.set_target_from_instance):
            self.failedDeserializeLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedDeserializeLogFile.targetId == 55
            assert self.failedDeserializeLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeserializeLogFile.targetClassName == "CustomFile"
            assert self.failedDeserializeLogFile.targetClassId == 12
            assert self.failedDeserializeLogFile.targetClassCode == 0x120
            assert self.failedDeserializeLogFile.targetFilePath == sourceFile.filePath
            assert self.failedDeserializeLogFile.targetFileName == sourceFile.fileName
            assert self.failedDeserializeLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedDeserializeLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedDeserializeLogFile.targetId == 55
            assert self.failedDeserializeLogFile.targetFileSize == sourceFile.fileSize

        self.failedDeserializeLogFile.lock()
        assert self.failedDeserializeLogFile.set_target_from_file(sourceFile) == False
        assert self.failedDeserializeLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedDeserializeLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedDeserializeLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedDeserializeLogFile.update({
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
        assert self.failedDeserializeLogFile.targetFilePath == "data/updated.log"
        assert self.failedDeserializeLogFile.targetFileName == "updated.log"
        assert self.failedDeserializeLogFile.targetFileSize == 88
        assert self.failedDeserializeLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedDeserializeLogFile.targetId == 43
        assert self.failedDeserializeLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDeserializeLogFile(
            serializationFormat="json_identity",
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
            eventType="fileSerializationError_identity",
            event="failed deserialize file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=423,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedDeserializeFile_identity",
            description="instance of failed deserialize log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDeserializeFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed deserialize log file error_identity",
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
                FailedDeserializeLogFile.__init_from_dict__(instance.to_dict()),
                FailedDeserializeLogFile.__init_from_json__(instance.to_json()),
                FailedDeserializeLogFile.__init_from_bytes__(instance.to_bytes())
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


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedDeserializeLogFile, FileEvent)
        assert isinstance(self.failedDeserializeLogFile, FileError)
        assert isinstance(self.failedDeserializeLogFile, FileSerializationError)
        assert isinstance(self.failedDeserializeLogFile, FailedDeserializeFile)
        assert isinstance(self.failedDeserializeLogFile, LogFileEvent)
        assert isinstance(self.failedDeserializeLogFile, LogFileError)
        assert isinstance(self.failedDeserializeLogFile, LogFileSerializationError)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.failedDeserializeLogFile.set_target_from_file, self.failedDeserializeLogFile.set_target_from_instance):
            self.failedDeserializeLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedDeserializeLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeserializeLogFile.targetFilePath == sourceFile.filePath
            assert self.failedDeserializeLogFile.targetLogIsValid == True
            assert self.failedDeserializeLogFile.targetLogEntryCount == 2
            assert self.failedDeserializeLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedDeserializeLogFile.targetLogIsValid == False
            assert self.failedDeserializeLogFile.targetLogEntryCount == 2
            assert self.failedDeserializeLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedDeserializeLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDeserializeLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedDeserializeLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedDeserializeLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedDeserializeLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedDeserializeLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedDeserializeLogFile, attrName, newValue)
            assert getattr(self.failedDeserializeLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeserializeLogFile, attrName, badValue)

            assert getattr(self.failedDeserializeLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedDeserializeLogFile, attrName)
            assert getattr(self.failedDeserializeLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDeserializeLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedDeserializeLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedDeserializeLogFile.check_attributes_conformity() == False
            assert self.failedDeserializeLogFile.to_dict() == {}
            assert str(self.failedDeserializeLogFile) == "class not conform"

            setattr(self.failedDeserializeLogFile, f"_{attrName}", goodValue)
            assert self.failedDeserializeLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedDeserializeLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedDeserializeLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedDeserializeLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDeserializeLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedDeserializeLogFile.to_dict()
        checksum = self.failedDeserializeLogFile.checksum

        assert self.failedDeserializeLogFile.update("not_a_dict") == False
        assert self.failedDeserializeLogFile.update({"unknownKey": 1}) == False
        assert self.failedDeserializeLogFile.from_dict("not_a_dict") == False
        assert self.failedDeserializeLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedDeserializeLogFile.checksum == checksum

        with mock.patch.object(FailedDeserializeFile, "to_dict", return_value=False):
            assert self.failedDeserializeLogFile.to_dict() == {}
        with mock.patch.object(FailedDeserializeFile, "from_dict", return_value=False):
            assert self.failedDeserializeLogFile.from_dict(data) == False
        with mock.patch.object(FailedDeserializeFile, "check_attributes_conformity", return_value=False):
            assert self.failedDeserializeLogFile.check_attributes_conformity() == False

        self.failedDeserializeLogFile.lock()
        assert self.failedDeserializeLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedDeserializeLogFile.from_dict(data) == False