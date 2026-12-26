"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStorageErrors.failedUnregisterJsonLogFile import *

class Test_failedUnregisterJsonLogFile_u(unittest.TestCase):
    """
        testing class of the FailedUnregisterJsonLogFile

            attribute:
                failedUnregisterJsonLogFile: class to test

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
        self.failedUnregisterJsonLogFile = FailedUnregisterJsonLogFile(
            id=1,
            storageName="core_registry",
            storageAction="unregister",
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
            eventType="jsonLogFileStorageError",
            event="failed unregister json log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUnregisterJsonLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUnregisterJsonLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUnregisterFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUnregisterJsonLogFile, FailedUnregisterJsonLogFile)
        assert isinstance(self.failedUnregisterJsonLogFile, FileStorageError)
        assert isinstance(self.failedUnregisterJsonLogFile, ClassStorageError)
        assert isinstance(self.failedUnregisterJsonLogFile, ClassStorageEvent)
        assert isinstance(self.failedUnregisterJsonLogFile, ClassError)
        assert isinstance(self.failedUnregisterJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedUnregisterJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedUnregisterJsonLogFile, ClassEvent)
        assert isinstance(self.failedUnregisterJsonLogFile, Error)
        assert isinstance(self.failedUnregisterJsonLogFile, Event)
        assert isinstance(self.failedUnregisterJsonLogFile, MainClass)
        assert isinstance(self.failedUnregisterJsonLogFile, Exception)

        assert self.failedUnregisterJsonLogFile.id == 1
        assert self.failedUnregisterJsonLogFile.storageName == "core_registry"
        assert self.failedUnregisterJsonLogFile.storageAction == "unregister"
        assert self.failedUnregisterJsonLogFile.targetId == 42
        assert self.failedUnregisterJsonLogFile.eventType == "jsonLogFileStorageError"
        assert self.failedUnregisterJsonLogFile.event == "failed unregister json log file"
        assert self.failedUnregisterJsonLogFile.eventCode == 500
        assert self.failedUnregisterJsonLogFile.classType == "FailedUnregisterJsonLogFile"
        assert self.failedUnregisterJsonLogFile.className == "FailedUnregisterJsonLogFile"
        assert self.failedUnregisterJsonLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUnregisterJsonLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "unregister"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileStorageError"
        assert defaultErr.event == "failed unregister json log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUnregisterJsonLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUnregisterJsonLogFile):
            raise defaultErr
        with self.assertRaises(FileStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageError):
            raise defaultErr
        with self.assertRaises(ClassStorageEvent):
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
            FailedUnregisterJsonLogFile(storageName=123)
        with self.assertRaises(TypeError):
            FailedUnregisterJsonLogFile(storageAction=123)
        with self.assertRaises(TypeError):
            FailedUnregisterJsonLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUnregisterJsonLogFile.to_dict()
        createdError = FailedUnregisterJsonLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUnregisterJsonLogFile)
        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "core_registry"
        assert createdError.storageAction == "unregister"
        assert createdError.eventType == "jsonLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterJsonLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterJsonLogFile.__init_from_dict__({"storageName": "core_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUnregisterJsonLogFile.to_json()
        createdError = FailedUnregisterJsonLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUnregisterJsonLogFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "jsonLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterJsonLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterJsonLogFile.__init_from_json__(json.dumps({"storageName": "core_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUnregisterJsonLogFile.to_bytes()
        createdError = FailedUnregisterJsonLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUnregisterJsonLogFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "core_registry"
        assert createdError.eventType == "jsonLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUnregisterJsonLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnregisterJsonLogFile.__init_from_bytes__(json.dumps({"storageName": "core_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUnregisterJsonLogFile.set_target_from_file, self.failedUnregisterJsonLogFile.set_target_from_instance):
            self.failedUnregisterJsonLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUnregisterJsonLogFile.targetId == 55
            assert self.failedUnregisterJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedUnregisterJsonLogFile.targetClassName == "CustomFile"
            assert self.failedUnregisterJsonLogFile.targetClassId == 12
            assert self.failedUnregisterJsonLogFile.targetClassCode == 0x120
            assert self.failedUnregisterJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedUnregisterJsonLogFile.targetFileName == sourceFile.fileName
            assert self.failedUnregisterJsonLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedUnregisterJsonLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUnregisterJsonLogFile.targetId == 55
            assert self.failedUnregisterJsonLogFile.targetFileSize == sourceFile.fileSize

        self.failedUnregisterJsonLogFile.lock()
        assert self.failedUnregisterJsonLogFile.set_target_from_file(sourceFile) == False
        assert self.failedUnregisterJsonLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUnregisterJsonLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUnregisterJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUnregisterJsonLogFile.update({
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
        assert self.failedUnregisterJsonLogFile.targetFilePath == "data/updated.log"
        assert self.failedUnregisterJsonLogFile.targetFileName == "updated.log"
        assert self.failedUnregisterJsonLogFile.targetFileSize == 88
        assert self.failedUnregisterJsonLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUnregisterJsonLogFile.targetId == 43
        assert self.failedUnregisterJsonLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUnregisterJsonLogFile(
            storageName="_identity",
            storageAction="unregister_identity",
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
            eventType="fileStorageError_identity",
            event="failed unregister file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUnregisterFile_identity",
            description="instance of failed unregister json log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUnregisterFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed unregister json log file error_identity",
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
                FailedUnregisterJsonLogFile.__init_from_dict__(instance.to_dict()),
                FailedUnregisterJsonLogFile.__init_from_json__(instance.to_json()),
                FailedUnregisterJsonLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedUnregisterJsonLogFile, FileEvent)
        assert isinstance(self.failedUnregisterJsonLogFile, FileError)
        assert isinstance(self.failedUnregisterJsonLogFile, FileStorageError)
        assert isinstance(self.failedUnregisterJsonLogFile, FailedUnregisterFile)
        assert isinstance(self.failedUnregisterJsonLogFile, JsonFileEvent)
        assert isinstance(self.failedUnregisterJsonLogFile, JsonFileError)
        assert isinstance(self.failedUnregisterJsonLogFile, JsonFileStorageError)
        assert isinstance(self.failedUnregisterJsonLogFile, FailedUnregisterJsonFile)
        assert isinstance(self.failedUnregisterJsonLogFile, LogFileEvent)
        assert isinstance(self.failedUnregisterJsonLogFile, LogFileError)
        assert isinstance(self.failedUnregisterJsonLogFile, LogFileStorageError)
        assert isinstance(self.failedUnregisterJsonLogFile, FailedUnregisterLogFile)
        assert isinstance(self.failedUnregisterJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedUnregisterJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedUnregisterJsonLogFile, JsonLogFileStorageError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedUnregisterJsonLogFile.set_target_from_file, self.failedUnregisterJsonLogFile.set_target_from_instance):
            self.failedUnregisterJsonLogFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUnregisterJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedUnregisterJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedUnregisterJsonLogFile.targetJsonIsValid == True
            assert self.failedUnregisterJsonLogFile.targetJsonRootType == "lines"
            assert self.failedUnregisterJsonLogFile.targetJsonLength == 2

            checksum = self.failedUnregisterJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedUnregisterJsonLogFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUnregisterJsonLogFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUnregisterJsonLogFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUnregisterJsonLogFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUnregisterJsonLogFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUnregisterJsonLogFile, attrName, newValue)
            assert getattr(self.failedUnregisterJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnregisterJsonLogFile, attrName, badValue)

            assert getattr(self.failedUnregisterJsonLogFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUnregisterJsonLogFile, attrName)
            assert getattr(self.failedUnregisterJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedUnregisterJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedUnregisterJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedUnregisterJsonLogFile.check_attributes_conformity() == False
            assert self.failedUnregisterJsonLogFile.to_dict() == {}
            assert str(self.failedUnregisterJsonLogFile) == "class not conform"

            setattr(self.failedUnregisterJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedUnregisterJsonLogFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUnregisterJsonLogFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUnregisterJsonLogFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUnregisterJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUnregisterJsonLogFile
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

        for setTarget in (self.failedUnregisterJsonLogFile.set_target_from_file, self.failedUnregisterJsonLogFile.set_target_from_instance):
            self.failedUnregisterJsonLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUnregisterJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedUnregisterJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedUnregisterJsonLogFile.targetLogIsValid == True
            assert self.failedUnregisterJsonLogFile.targetLogEntryCount == 2
            assert self.failedUnregisterJsonLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedUnregisterJsonLogFile.targetLogIsValid == False
            assert self.failedUnregisterJsonLogFile.targetLogEntryCount == 2
            assert self.failedUnregisterJsonLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedUnregisterJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedUnregisterJsonLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedUnregisterJsonLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedUnregisterJsonLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUnregisterJsonLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedUnregisterJsonLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedUnregisterJsonLogFile, attrName, newValue)
            assert getattr(self.failedUnregisterJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnregisterJsonLogFile, attrName, badValue)

            assert getattr(self.failedUnregisterJsonLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedUnregisterJsonLogFile, attrName)
            assert getattr(self.failedUnregisterJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedUnregisterJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedUnregisterJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedUnregisterJsonLogFile.check_attributes_conformity() == False
            assert self.failedUnregisterJsonLogFile.to_dict() == {}
            assert str(self.failedUnregisterJsonLogFile) == "class not conform"

            setattr(self.failedUnregisterJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedUnregisterJsonLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedUnregisterJsonLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedUnregisterJsonLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedUnregisterJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUnregisterJsonLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedUnregisterJsonLogFile.to_dict()
        checksum = self.failedUnregisterJsonLogFile.checksum

        assert self.failedUnregisterJsonLogFile.update("not_a_dict") == False
        assert self.failedUnregisterJsonLogFile.update({"unknownKey": 1}) == False
        assert self.failedUnregisterJsonLogFile.from_dict("not_a_dict") == False
        assert self.failedUnregisterJsonLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedUnregisterJsonLogFile.checksum == checksum

        with mock.patch.object(FailedUnregisterJsonFile, "to_dict", return_value=False):
            assert self.failedUnregisterJsonLogFile.to_dict() == {}
        with mock.patch.object(FailedUnregisterJsonFile, "from_dict", return_value=False):
            assert self.failedUnregisterJsonLogFile.from_dict(data) == False
        with mock.patch.object(FailedUnregisterJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedUnregisterJsonLogFile.check_attributes_conformity() == False

        self.failedUnregisterJsonLogFile.lock()
        assert self.failedUnregisterJsonLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedUnregisterJsonLogFile.from_dict(data) == False