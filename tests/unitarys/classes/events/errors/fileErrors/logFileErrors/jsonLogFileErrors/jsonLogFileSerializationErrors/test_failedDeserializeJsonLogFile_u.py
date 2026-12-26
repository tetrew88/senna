"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileSerializationErrors.failedDeserializeJsonLogFile import *

class Test_failedDeserializeJsonLogFile_u(unittest.TestCase):
    """
        testing class of the FailedDeserializeJsonLogFile

            attribute:
                failedDeserializeJsonLogFile: class to test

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
        self.failedDeserializeJsonLogFile = FailedDeserializeJsonLogFile(
            id=1,
            serializationFormat="json",
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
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
            eventType="jsonLogFileSerializationError",
            event="failed deserialize json log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedDeserializeJsonLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedDeserializeJsonLogFile",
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
        assert isinstance(self.failedDeserializeJsonLogFile, FailedDeserializeJsonLogFile)
        assert isinstance(self.failedDeserializeJsonLogFile, FileSerializationError)
        assert isinstance(self.failedDeserializeJsonLogFile, ClassSerializationError)
        assert isinstance(self.failedDeserializeJsonLogFile, ClassSerializationEvent)
        assert isinstance(self.failedDeserializeJsonLogFile, ClassError)
        assert isinstance(self.failedDeserializeJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedDeserializeJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedDeserializeJsonLogFile, ClassEvent)
        assert isinstance(self.failedDeserializeJsonLogFile, Error)
        assert isinstance(self.failedDeserializeJsonLogFile, Event)
        assert isinstance(self.failedDeserializeJsonLogFile, MainClass)
        assert isinstance(self.failedDeserializeJsonLogFile, Exception)

        assert self.failedDeserializeJsonLogFile.id == 1
        assert self.failedDeserializeJsonLogFile.serializationFormat == "json"
        assert self.failedDeserializeJsonLogFile.targetId == 42
        assert self.failedDeserializeJsonLogFile.eventType == "jsonLogFileSerializationError"
        assert self.failedDeserializeJsonLogFile.event == "failed deserialize json log file"
        assert self.failedDeserializeJsonLogFile.eventCode == 422
        assert self.failedDeserializeJsonLogFile.classType == "FailedDeserializeJsonLogFile"
        assert self.failedDeserializeJsonLogFile.className == "FailedDeserializeJsonLogFile"
        assert self.failedDeserializeJsonLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedDeserializeJsonLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileSerializationError"
        assert defaultErr.event == "failed deserialize json log file"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedDeserializeJsonLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedDeserializeJsonLogFile):
            raise defaultErr
        with self.assertRaises(FileSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationError):
            raise defaultErr
        with self.assertRaises(ClassSerializationEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonLogFileError):
            raise defaultErr
        with self.assertRaises(JsonLogFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedDeserializeJsonLogFile(serializationFormat=123)
        with self.assertRaises(TypeError):
            FailedDeserializeJsonLogFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedDeserializeJsonLogFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedDeserializeJsonLogFile.to_dict()
        createdError = FailedDeserializeJsonLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedDeserializeJsonLogFile)
        assert isinstance(createdError, FileSerializationError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonLogFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeJsonLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeJsonLogFile.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedDeserializeJsonLogFile.to_json()
        createdError = FailedDeserializeJsonLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedDeserializeJsonLogFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "jsonLogFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeJsonLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeJsonLogFile.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedDeserializeJsonLogFile.to_bytes()
        createdError = FailedDeserializeJsonLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedDeserializeJsonLogFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "jsonLogFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedDeserializeJsonLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDeserializeJsonLogFile.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.failedDeserializeJsonLogFile.set_target_from_file, self.failedDeserializeJsonLogFile.set_target_from_instance):
            self.failedDeserializeJsonLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedDeserializeJsonLogFile.targetId == 55
            assert self.failedDeserializeJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeserializeJsonLogFile.targetClassName == "CustomFile"
            assert self.failedDeserializeJsonLogFile.targetClassId == 12
            assert self.failedDeserializeJsonLogFile.targetClassCode == 0x120
            assert self.failedDeserializeJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedDeserializeJsonLogFile.targetFileName == sourceFile.fileName
            assert self.failedDeserializeJsonLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedDeserializeJsonLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedDeserializeJsonLogFile.targetId == 55
            assert self.failedDeserializeJsonLogFile.targetFileSize == sourceFile.fileSize

        self.failedDeserializeJsonLogFile.lock()
        assert self.failedDeserializeJsonLogFile.set_target_from_file(sourceFile) == False
        assert self.failedDeserializeJsonLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedDeserializeJsonLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedDeserializeJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedDeserializeJsonLogFile.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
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
        assert self.failedDeserializeJsonLogFile.targetFilePath == "data/updated.log"
        assert self.failedDeserializeJsonLogFile.targetFileName == "updated.log"
        assert self.failedDeserializeJsonLogFile.targetFileSize == 88
        assert self.failedDeserializeJsonLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedDeserializeJsonLogFile.targetId == 43
        assert self.failedDeserializeJsonLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedDeserializeJsonLogFile(
            serializationFormat="json_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            description="instance of failed deserialize json log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedDeserializeFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed deserialize json log file error_identity",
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
                FailedDeserializeJsonLogFile.__init_from_dict__(instance.to_dict()),
                FailedDeserializeJsonLogFile.__init_from_json__(instance.to_json()),
                FailedDeserializeJsonLogFile.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedDeserializeJsonLogFile, FileEvent)
        assert isinstance(self.failedDeserializeJsonLogFile, FileError)
        assert isinstance(self.failedDeserializeJsonLogFile, FileSerializationError)
        assert isinstance(self.failedDeserializeJsonLogFile, FailedDeserializeFile)
        assert isinstance(self.failedDeserializeJsonLogFile, JsonFileEvent)
        assert isinstance(self.failedDeserializeJsonLogFile, JsonFileError)
        assert isinstance(self.failedDeserializeJsonLogFile, JsonFileSerializationError)
        assert isinstance(self.failedDeserializeJsonLogFile, FailedDeserializeJsonFile)
        assert isinstance(self.failedDeserializeJsonLogFile, LogFileEvent)
        assert isinstance(self.failedDeserializeJsonLogFile, LogFileError)
        assert isinstance(self.failedDeserializeJsonLogFile, LogFileSerializationError)
        assert isinstance(self.failedDeserializeJsonLogFile, FailedDeserializeLogFile)
        assert isinstance(self.failedDeserializeJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedDeserializeJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedDeserializeJsonLogFile, JsonLogFileSerializationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedDeserializeJsonLogFile.set_target_from_file, self.failedDeserializeJsonLogFile.set_target_from_instance):
            self.failedDeserializeJsonLogFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedDeserializeJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeserializeJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedDeserializeJsonLogFile.targetJsonIsValid == True
            assert self.failedDeserializeJsonLogFile.targetJsonRootType == "lines"
            assert self.failedDeserializeJsonLogFile.targetJsonLength == 2

            checksum = self.failedDeserializeJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDeserializeJsonLogFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedDeserializeJsonLogFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedDeserializeJsonLogFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedDeserializeJsonLogFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedDeserializeJsonLogFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedDeserializeJsonLogFile, attrName, newValue)
            assert getattr(self.failedDeserializeJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeserializeJsonLogFile, attrName, badValue)

            assert getattr(self.failedDeserializeJsonLogFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedDeserializeJsonLogFile, attrName)
            assert getattr(self.failedDeserializeJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDeserializeJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedDeserializeJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedDeserializeJsonLogFile.check_attributes_conformity() == False
            assert self.failedDeserializeJsonLogFile.to_dict() == {}
            assert str(self.failedDeserializeJsonLogFile) == "class not conform"

            setattr(self.failedDeserializeJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedDeserializeJsonLogFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedDeserializeJsonLogFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedDeserializeJsonLogFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedDeserializeJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDeserializeJsonLogFile
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = JsonLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.failedDeserializeJsonLogFile.set_target_from_file, self.failedDeserializeJsonLogFile.set_target_from_instance):
            self.failedDeserializeJsonLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedDeserializeJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedDeserializeJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedDeserializeJsonLogFile.targetLogIsValid == True
            assert self.failedDeserializeJsonLogFile.targetLogEntryCount == 2
            assert self.failedDeserializeJsonLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedDeserializeJsonLogFile.targetLogIsValid == False
            assert self.failedDeserializeJsonLogFile.targetLogEntryCount == 2
            assert self.failedDeserializeJsonLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedDeserializeJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedDeserializeJsonLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedDeserializeJsonLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedDeserializeJsonLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedDeserializeJsonLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedDeserializeJsonLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedDeserializeJsonLogFile, attrName, newValue)
            assert getattr(self.failedDeserializeJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDeserializeJsonLogFile, attrName, badValue)

            assert getattr(self.failedDeserializeJsonLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedDeserializeJsonLogFile, attrName)
            assert getattr(self.failedDeserializeJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedDeserializeJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedDeserializeJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedDeserializeJsonLogFile.check_attributes_conformity() == False
            assert self.failedDeserializeJsonLogFile.to_dict() == {}
            assert str(self.failedDeserializeJsonLogFile) == "class not conform"

            setattr(self.failedDeserializeJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedDeserializeJsonLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedDeserializeJsonLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedDeserializeJsonLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedDeserializeJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedDeserializeJsonLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedDeserializeJsonLogFile.to_dict()
        checksum = self.failedDeserializeJsonLogFile.checksum

        assert self.failedDeserializeJsonLogFile.update("not_a_dict") == False
        assert self.failedDeserializeJsonLogFile.update({"unknownKey": 1}) == False
        assert self.failedDeserializeJsonLogFile.from_dict("not_a_dict") == False
        assert self.failedDeserializeJsonLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedDeserializeJsonLogFile.checksum == checksum

        with mock.patch.object(FailedDeserializeJsonFile, "to_dict", return_value=False):
            assert self.failedDeserializeJsonLogFile.to_dict() == {}
        with mock.patch.object(FailedDeserializeJsonFile, "from_dict", return_value=False):
            assert self.failedDeserializeJsonLogFile.from_dict(data) == False
        with mock.patch.object(FailedDeserializeJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedDeserializeJsonLogFile.check_attributes_conformity() == False

        self.failedDeserializeJsonLogFile.lock()
        assert self.failedDeserializeJsonLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedDeserializeJsonLogFile.from_dict(data) == False