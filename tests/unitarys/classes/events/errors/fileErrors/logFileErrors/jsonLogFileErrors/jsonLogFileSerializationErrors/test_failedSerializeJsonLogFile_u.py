"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileSerializationErrors.failedSerializeJsonLogFile import *

class Test_failedSerializeJsonLogFile_u(unittest.TestCase):
    """
        testing class of the FailedSerializeJsonLogFile

            attribute:
                failedSerializeJsonLogFile: class to test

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
        self.failedSerializeJsonLogFile = FailedSerializeJsonLogFile(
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
            event="failed serialize json log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedSerializeJsonLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedSerializeJsonLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedSerializeFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedSerializeJsonLogFile, FailedSerializeJsonLogFile)
        assert isinstance(self.failedSerializeJsonLogFile, FileSerializationError)
        assert isinstance(self.failedSerializeJsonLogFile, ClassSerializationError)
        assert isinstance(self.failedSerializeJsonLogFile, ClassSerializationEvent)
        assert isinstance(self.failedSerializeJsonLogFile, ClassError)
        assert isinstance(self.failedSerializeJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedSerializeJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedSerializeJsonLogFile, ClassEvent)
        assert isinstance(self.failedSerializeJsonLogFile, Error)
        assert isinstance(self.failedSerializeJsonLogFile, Event)
        assert isinstance(self.failedSerializeJsonLogFile, MainClass)
        assert isinstance(self.failedSerializeJsonLogFile, Exception)

        assert self.failedSerializeJsonLogFile.id == 1
        assert self.failedSerializeJsonLogFile.serializationFormat == "json"
        assert self.failedSerializeJsonLogFile.targetId == 42
        assert self.failedSerializeJsonLogFile.eventType == "jsonLogFileSerializationError"
        assert self.failedSerializeJsonLogFile.event == "failed serialize json log file"
        assert self.failedSerializeJsonLogFile.eventCode == 500
        assert self.failedSerializeJsonLogFile.classType == "FailedSerializeJsonLogFile"
        assert self.failedSerializeJsonLogFile.className == "FailedSerializeJsonLogFile"
        assert self.failedSerializeJsonLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedSerializeJsonLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.serializationFormat == "json"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileSerializationError"
        assert defaultErr.event == "failed serialize json log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedSerializeJsonLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedSerializeJsonLogFile):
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
            FailedSerializeJsonLogFile(serializationFormat=123)
        with self.assertRaises(TypeError):
            FailedSerializeJsonLogFile(targetId="bad_int")
        with self.assertRaises(TypeError):
            FailedSerializeJsonLogFile(eventType=123)
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedSerializeJsonLogFile.to_dict()
        createdError = FailedSerializeJsonLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedSerializeJsonLogFile)
        assert isinstance(createdError, FileSerializationError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.serializationFormat == "json"
        assert createdError.targetId == 42
        assert createdError.eventType == "jsonLogFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSerializeJsonLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSerializeJsonLogFile.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedSerializeJsonLogFile.to_json()
        createdError = FailedSerializeJsonLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedSerializeJsonLogFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "jsonLogFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSerializeJsonLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSerializeJsonLogFile.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedSerializeJsonLogFile.to_bytes()
        createdError = FailedSerializeJsonLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedSerializeJsonLogFile)
        assert isinstance(createdError, FileSerializationError)
        assert createdError.serializationFormat == "json"
        assert createdError.eventType == "jsonLogFileSerializationError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSerializeJsonLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSerializeJsonLogFile.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedSerializeJsonLogFile.set_target_from_file, self.failedSerializeJsonLogFile.set_target_from_instance):
            self.failedSerializeJsonLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedSerializeJsonLogFile.targetId == 55
            assert self.failedSerializeJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedSerializeJsonLogFile.targetClassName == "CustomFile"
            assert self.failedSerializeJsonLogFile.targetClassId == 12
            assert self.failedSerializeJsonLogFile.targetClassCode == 0x120
            assert self.failedSerializeJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedSerializeJsonLogFile.targetFileName == sourceFile.fileName
            assert self.failedSerializeJsonLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedSerializeJsonLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedSerializeJsonLogFile.targetId == 55
            assert self.failedSerializeJsonLogFile.targetFileSize == sourceFile.fileSize

        self.failedSerializeJsonLogFile.lock()
        assert self.failedSerializeJsonLogFile.set_target_from_file(sourceFile) == False
        assert self.failedSerializeJsonLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedSerializeJsonLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedSerializeJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedSerializeJsonLogFile.update({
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
        assert self.failedSerializeJsonLogFile.targetFilePath == "data/updated.log"
        assert self.failedSerializeJsonLogFile.targetFileName == "updated.log"
        assert self.failedSerializeJsonLogFile.targetFileSize == 88
        assert self.failedSerializeJsonLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedSerializeJsonLogFile.targetId == 43
        assert self.failedSerializeJsonLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedSerializeJsonLogFile(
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
            event="failed serialize file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedSerializeFile_identity",
            description="instance of failed serialize json log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedSerializeFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed serialize json log file error_identity",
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
                FailedSerializeJsonLogFile.__init_from_dict__(instance.to_dict()),
                FailedSerializeJsonLogFile.__init_from_json__(instance.to_json()),
                FailedSerializeJsonLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedSerializeJsonLogFile, FileEvent)
        assert isinstance(self.failedSerializeJsonLogFile, FileError)
        assert isinstance(self.failedSerializeJsonLogFile, FileSerializationError)
        assert isinstance(self.failedSerializeJsonLogFile, FailedSerializeFile)
        assert isinstance(self.failedSerializeJsonLogFile, JsonFileEvent)
        assert isinstance(self.failedSerializeJsonLogFile, JsonFileError)
        assert isinstance(self.failedSerializeJsonLogFile, JsonFileSerializationError)
        assert isinstance(self.failedSerializeJsonLogFile, FailedSerializeJsonFile)
        assert isinstance(self.failedSerializeJsonLogFile, LogFileEvent)
        assert isinstance(self.failedSerializeJsonLogFile, LogFileError)
        assert isinstance(self.failedSerializeJsonLogFile, LogFileSerializationError)
        assert isinstance(self.failedSerializeJsonLogFile, FailedSerializeLogFile)
        assert isinstance(self.failedSerializeJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedSerializeJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedSerializeJsonLogFile, JsonLogFileSerializationError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedSerializeJsonLogFile.set_target_from_file, self.failedSerializeJsonLogFile.set_target_from_instance):
            self.failedSerializeJsonLogFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedSerializeJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedSerializeJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedSerializeJsonLogFile.targetJsonIsValid == True
            assert self.failedSerializeJsonLogFile.targetJsonRootType == "lines"
            assert self.failedSerializeJsonLogFile.targetJsonLength == 2

            checksum = self.failedSerializeJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedSerializeJsonLogFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedSerializeJsonLogFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedSerializeJsonLogFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedSerializeJsonLogFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedSerializeJsonLogFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedSerializeJsonLogFile, attrName, newValue)
            assert getattr(self.failedSerializeJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSerializeJsonLogFile, attrName, badValue)

            assert getattr(self.failedSerializeJsonLogFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedSerializeJsonLogFile, attrName)
            assert getattr(self.failedSerializeJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedSerializeJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedSerializeJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedSerializeJsonLogFile.check_attributes_conformity() == False
            assert self.failedSerializeJsonLogFile.to_dict() == {}
            assert str(self.failedSerializeJsonLogFile) == "class not conform"

            setattr(self.failedSerializeJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedSerializeJsonLogFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedSerializeJsonLogFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedSerializeJsonLogFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedSerializeJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedSerializeJsonLogFile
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

        for setTarget in (self.failedSerializeJsonLogFile.set_target_from_file, self.failedSerializeJsonLogFile.set_target_from_instance):
            self.failedSerializeJsonLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedSerializeJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedSerializeJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedSerializeJsonLogFile.targetLogIsValid == True
            assert self.failedSerializeJsonLogFile.targetLogEntryCount == 2
            assert self.failedSerializeJsonLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedSerializeJsonLogFile.targetLogIsValid == False
            assert self.failedSerializeJsonLogFile.targetLogEntryCount == 2
            assert self.failedSerializeJsonLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedSerializeJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedSerializeJsonLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedSerializeJsonLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedSerializeJsonLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedSerializeJsonLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedSerializeJsonLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedSerializeJsonLogFile, attrName, newValue)
            assert getattr(self.failedSerializeJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSerializeJsonLogFile, attrName, badValue)

            assert getattr(self.failedSerializeJsonLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedSerializeJsonLogFile, attrName)
            assert getattr(self.failedSerializeJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedSerializeJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedSerializeJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedSerializeJsonLogFile.check_attributes_conformity() == False
            assert self.failedSerializeJsonLogFile.to_dict() == {}
            assert str(self.failedSerializeJsonLogFile) == "class not conform"

            setattr(self.failedSerializeJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedSerializeJsonLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedSerializeJsonLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedSerializeJsonLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedSerializeJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedSerializeJsonLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedSerializeJsonLogFile.to_dict()
        checksum = self.failedSerializeJsonLogFile.checksum

        assert self.failedSerializeJsonLogFile.update("not_a_dict") == False
        assert self.failedSerializeJsonLogFile.update({"unknownKey": 1}) == False
        assert self.failedSerializeJsonLogFile.from_dict("not_a_dict") == False
        assert self.failedSerializeJsonLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedSerializeJsonLogFile.checksum == checksum

        with mock.patch.object(FailedSerializeJsonFile, "to_dict", return_value=False):
            assert self.failedSerializeJsonLogFile.to_dict() == {}
        with mock.patch.object(FailedSerializeJsonFile, "from_dict", return_value=False):
            assert self.failedSerializeJsonLogFile.from_dict(data) == False
        with mock.patch.object(FailedSerializeJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedSerializeJsonLogFile.check_attributes_conformity() == False

        self.failedSerializeJsonLogFile.lock()
        assert self.failedSerializeJsonLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedSerializeJsonLogFile.from_dict(data) == False