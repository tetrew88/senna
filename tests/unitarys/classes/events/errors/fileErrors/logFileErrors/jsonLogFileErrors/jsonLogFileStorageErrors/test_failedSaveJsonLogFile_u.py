"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStorageErrors.failedSaveJsonLogFile import *

class Test_failedSaveJsonLogFile_u(unittest.TestCase):
    """
        testing class of the FailedSaveJsonLogFile

            attribute:
                failedSaveJsonLogFile: class to test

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
        self.failedSaveJsonLogFile = FailedSaveJsonLogFile(
            id=1,
            storageName="local_sqlite",
            storageAction="save",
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
            event="failed save json log file",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedSaveJsonLogFile",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedSaveJsonLogFile",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedSaveFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedSaveJsonLogFile, FailedSaveJsonLogFile)
        assert isinstance(self.failedSaveJsonLogFile, FileStorageError)
        assert isinstance(self.failedSaveJsonLogFile, ClassStorageError)
        assert isinstance(self.failedSaveJsonLogFile, ClassStorageEvent)
        assert isinstance(self.failedSaveJsonLogFile, ClassError)
        assert isinstance(self.failedSaveJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedSaveJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedSaveJsonLogFile, ClassEvent)
        assert isinstance(self.failedSaveJsonLogFile, Error)
        assert isinstance(self.failedSaveJsonLogFile, Event)
        assert isinstance(self.failedSaveJsonLogFile, MainClass)
        assert isinstance(self.failedSaveJsonLogFile, Exception)

        assert self.failedSaveJsonLogFile.id == 1
        assert self.failedSaveJsonLogFile.storageName == "local_sqlite"
        assert self.failedSaveJsonLogFile.storageAction == "save"
        assert self.failedSaveJsonLogFile.targetId == 42
        assert self.failedSaveJsonLogFile.eventType == "jsonLogFileStorageError"
        assert self.failedSaveJsonLogFile.event == "failed save json log file"
        assert self.failedSaveJsonLogFile.eventCode == 500
        assert self.failedSaveJsonLogFile.classType == "FailedSaveJsonLogFile"
        assert self.failedSaveJsonLogFile.className == "FailedSaveJsonLogFile"
        assert self.failedSaveJsonLogFile.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedSaveJsonLogFile(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == "save"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileStorageError"
        assert defaultErr.event == "failed save json log file"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedSaveJsonLogFile"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedSaveJsonLogFile):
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
            FailedSaveJsonLogFile(storageName=123)
        with self.assertRaises(TypeError):
            FailedSaveJsonLogFile(storageAction=123)
        with self.assertRaises(TypeError):
            FailedSaveJsonLogFile(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedSaveJsonLogFile.to_dict()
        createdError = FailedSaveJsonLogFile.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedSaveJsonLogFile)
        assert isinstance(createdError, FileStorageError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "save"
        assert createdError.eventType == "jsonLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveJsonLogFile.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedSaveJsonLogFile.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedSaveJsonLogFile.to_json()
        createdError = FailedSaveJsonLogFile.__init_from_json__(validJson)

        assert isinstance(createdError, FailedSaveJsonLogFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "jsonLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveJsonLogFile.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedSaveJsonLogFile.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedSaveJsonLogFile.to_bytes()
        createdError = FailedSaveJsonLogFile.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedSaveJsonLogFile)
        assert isinstance(createdError, FileStorageError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "jsonLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedSaveJsonLogFile.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedSaveJsonLogFile.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedSaveJsonLogFile.set_target_from_file, self.failedSaveJsonLogFile.set_target_from_instance):
            self.failedSaveJsonLogFile.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedSaveJsonLogFile.targetId == 55
            assert self.failedSaveJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedSaveJsonLogFile.targetClassName == "CustomFile"
            assert self.failedSaveJsonLogFile.targetClassId == 12
            assert self.failedSaveJsonLogFile.targetClassCode == 0x120
            assert self.failedSaveJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedSaveJsonLogFile.targetFileName == sourceFile.fileName
            assert self.failedSaveJsonLogFile.targetFileSize == sourceFile.fileSize
            assert self.failedSaveJsonLogFile.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedSaveJsonLogFile.targetId == 55
            assert self.failedSaveJsonLogFile.targetFileSize == sourceFile.fileSize

        self.failedSaveJsonLogFile.lock()
        assert self.failedSaveJsonLogFile.set_target_from_file(sourceFile) == False
        assert self.failedSaveJsonLogFile.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedSaveJsonLogFile.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedSaveJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedSaveJsonLogFile.update({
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
        assert self.failedSaveJsonLogFile.targetFilePath == "data/updated.log"
        assert self.failedSaveJsonLogFile.targetFileName == "updated.log"
        assert self.failedSaveJsonLogFile.targetFileSize == 88
        assert self.failedSaveJsonLogFile.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedSaveJsonLogFile.targetId == 43
        assert self.failedSaveJsonLogFile.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedSaveJsonLogFile(
            storageName="_identity",
            storageAction="save_identity",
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
            event="failed save file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedSaveFile_identity",
            description="instance of failed save json log file error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedSaveFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed save json log file error_identity",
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
                FailedSaveJsonLogFile.__init_from_dict__(instance.to_dict()),
                FailedSaveJsonLogFile.__init_from_json__(instance.to_json()),
                FailedSaveJsonLogFile.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.failedSaveJsonLogFile, FileEvent)
        assert isinstance(self.failedSaveJsonLogFile, FileError)
        assert isinstance(self.failedSaveJsonLogFile, FileStorageError)
        assert isinstance(self.failedSaveJsonLogFile, FailedSaveFile)
        assert isinstance(self.failedSaveJsonLogFile, JsonFileEvent)
        assert isinstance(self.failedSaveJsonLogFile, JsonFileError)
        assert isinstance(self.failedSaveJsonLogFile, JsonFileStorageError)
        assert isinstance(self.failedSaveJsonLogFile, FailedSaveJsonFile)
        assert isinstance(self.failedSaveJsonLogFile, LogFileEvent)
        assert isinstance(self.failedSaveJsonLogFile, LogFileError)
        assert isinstance(self.failedSaveJsonLogFile, LogFileStorageError)
        assert isinstance(self.failedSaveJsonLogFile, FailedSaveLogFile)
        assert isinstance(self.failedSaveJsonLogFile, JsonLogFileEvent)
        assert isinstance(self.failedSaveJsonLogFile, JsonLogFileError)
        assert isinstance(self.failedSaveJsonLogFile, JsonLogFileStorageError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedSaveJsonLogFile.set_target_from_file, self.failedSaveJsonLogFile.set_target_from_instance):
            self.failedSaveJsonLogFile.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedSaveJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedSaveJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedSaveJsonLogFile.targetJsonIsValid == True
            assert self.failedSaveJsonLogFile.targetJsonRootType == "lines"
            assert self.failedSaveJsonLogFile.targetJsonLength == 2

            checksum = self.failedSaveJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedSaveJsonLogFile.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedSaveJsonLogFile()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedSaveJsonLogFile(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedSaveJsonLogFile(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedSaveJsonLogFile(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedSaveJsonLogFile, attrName, newValue)
            assert getattr(self.failedSaveJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSaveJsonLogFile, attrName, badValue)

            assert getattr(self.failedSaveJsonLogFile, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedSaveJsonLogFile, attrName)
            assert getattr(self.failedSaveJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedSaveJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedSaveJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedSaveJsonLogFile.check_attributes_conformity() == False
            assert self.failedSaveJsonLogFile.to_dict() == {}
            assert str(self.failedSaveJsonLogFile) == "class not conform"

            setattr(self.failedSaveJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedSaveJsonLogFile.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedSaveJsonLogFile.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedSaveJsonLogFile.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedSaveJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedSaveJsonLogFile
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

        for setTarget in (self.failedSaveJsonLogFile.set_target_from_file, self.failedSaveJsonLogFile.set_target_from_instance):
            self.failedSaveJsonLogFile.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.failedSaveJsonLogFile.targetClassUuid == sourceFile.uuid
            assert self.failedSaveJsonLogFile.targetFilePath == sourceFile.filePath
            assert self.failedSaveJsonLogFile.targetLogIsValid == True
            assert self.failedSaveJsonLogFile.targetLogEntryCount == 2
            assert self.failedSaveJsonLogFile.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.failedSaveJsonLogFile.targetLogIsValid == False
            assert self.failedSaveJsonLogFile.targetLogEntryCount == 2
            assert self.failedSaveJsonLogFile.targetLogDamagedLineCount == 1

            checksum = self.failedSaveJsonLogFile.checksum
            assert setTarget(basicFile) == False
            assert self.failedSaveJsonLogFile.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = FailedSaveJsonLogFile()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            FailedSaveJsonLogFile(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedSaveJsonLogFile(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            FailedSaveJsonLogFile(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.failedSaveJsonLogFile, attrName, newValue)
            assert getattr(self.failedSaveJsonLogFile, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedSaveJsonLogFile, attrName, badValue)

            assert getattr(self.failedSaveJsonLogFile, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.failedSaveJsonLogFile, attrName)
            assert getattr(self.failedSaveJsonLogFile, f"check_{attrName}_conformity")() == True

            setattr(self.failedSaveJsonLogFile, f"_{attrName}", badValue)
            assert getattr(self.failedSaveJsonLogFile, f"check_{attrName}_conformity")() == False
            assert self.failedSaveJsonLogFile.check_attributes_conformity() == False
            assert self.failedSaveJsonLogFile.to_dict() == {}
            assert str(self.failedSaveJsonLogFile) == "class not conform"

            setattr(self.failedSaveJsonLogFile, f"_{attrName}", goodValue)
            assert self.failedSaveJsonLogFile.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.failedSaveJsonLogFile.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.failedSaveJsonLogFile.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = FailedSaveJsonLogFile(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedSaveJsonLogFile
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.failedSaveJsonLogFile.to_dict()
        checksum = self.failedSaveJsonLogFile.checksum

        assert self.failedSaveJsonLogFile.update("not_a_dict") == False
        assert self.failedSaveJsonLogFile.update({"unknownKey": 1}) == False
        assert self.failedSaveJsonLogFile.from_dict("not_a_dict") == False
        assert self.failedSaveJsonLogFile.from_dict({"targetLogIsValid": False}) == False
        assert self.failedSaveJsonLogFile.checksum == checksum

        with mock.patch.object(FailedSaveJsonFile, "to_dict", return_value=False):
            assert self.failedSaveJsonLogFile.to_dict() == {}
        with mock.patch.object(FailedSaveJsonFile, "from_dict", return_value=False):
            assert self.failedSaveJsonLogFile.from_dict(data) == False
        with mock.patch.object(FailedSaveJsonFile, "check_attributes_conformity", return_value=False):
            assert self.failedSaveJsonLogFile.check_attributes_conformity() == False

        self.failedSaveJsonLogFile.lock()
        assert self.failedSaveJsonLogFile.update({"targetLogIsValid": False}) == False
        assert self.failedSaveJsonLogFile.from_dict(data) == False