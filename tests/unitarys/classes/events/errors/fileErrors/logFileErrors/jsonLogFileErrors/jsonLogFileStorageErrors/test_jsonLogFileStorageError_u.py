"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStorageErrors.jsonLogFileStorageError import *

class Test_jsonLogFileStorageError_u(unittest.TestCase):
    """
        testing class of the JsonLogFileStorageError

            attribute:
                jsonLogFileStorageError: class to test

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
                    creation
                    conformity
                    __str__
                    refusals
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonLogFileStorageError = JsonLogFileStorageError(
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
            event="json log file storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="JsonLogFileStorageError",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileStorageError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStorageErrorTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileStorageError, JsonLogFileStorageError)
        assert isinstance(self.jsonLogFileStorageError, ClassStorageError)
        assert isinstance(self.jsonLogFileStorageError, ClassStorageEvent)
        assert isinstance(self.jsonLogFileStorageError, ClassError)
        assert isinstance(self.jsonLogFileStorageError, JsonLogFileError)
        assert isinstance(self.jsonLogFileStorageError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileStorageError, ClassEvent)
        assert isinstance(self.jsonLogFileStorageError, Error)
        assert isinstance(self.jsonLogFileStorageError, Event)
        assert isinstance(self.jsonLogFileStorageError, MainClass)
        assert isinstance(self.jsonLogFileStorageError, Exception)

        assert self.jsonLogFileStorageError.id == 1
        assert self.jsonLogFileStorageError.storageName == "local_sqlite"
        assert self.jsonLogFileStorageError.storageAction == "save"
        assert self.jsonLogFileStorageError.targetId == 42
        assert self.jsonLogFileStorageError.eventType == "jsonLogFileStorageError"
        assert self.jsonLogFileStorageError.event == "json log file storage error"
        assert self.jsonLogFileStorageError.eventCode == 500
        assert self.jsonLogFileStorageError.classType == "JsonLogFileStorageError"
        assert self.jsonLogFileStorageError.className == "JsonLogFileStorageError"
        assert self.jsonLogFileStorageError.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = JsonLogFileStorageError(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.storageName == ""
        assert defaultErr.storageAction == ""
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonLogFileStorageError"
        assert defaultErr.event == "json log file storage error"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "JsonLogFileStorageError"
        assert defaultErr.isConform == True

        with self.assertRaises(JsonLogFileStorageError):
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
            JsonLogFileStorageError(storageName=123)
        with self.assertRaises(TypeError):
            JsonLogFileStorageError(storageAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileStorageError(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileStorageError.to_dict()
        createdError = JsonLogFileStorageError.__init_from_dict__(validDict)

        assert isinstance(createdError, JsonLogFileStorageError)
        assert isinstance(createdError, ClassStorageError)
        assert isinstance(createdError, ClassStorageEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, JsonLogFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.storageName == "local_sqlite"
        assert createdError.storageAction == "save"
        assert createdError.eventType == "jsonLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileStorageError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileStorageError.__init_from_dict__({"storageName": "local_sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileStorageError.to_json()
        createdError = JsonLogFileStorageError.__init_from_json__(validJson)

        assert isinstance(createdError, JsonLogFileStorageError)
        assert isinstance(createdError, JsonLogFileError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "jsonLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileStorageError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileStorageError.__init_from_json__(json.dumps({"storageName": "local_sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileStorageError.to_bytes()
        createdError = JsonLogFileStorageError.__init_from_bytes__(validBytes)

        assert isinstance(createdError, JsonLogFileStorageError)
        assert isinstance(createdError, JsonLogFileError)
        assert createdError.storageName == "local_sqlite"
        assert createdError.eventType == "jsonLogFileStorageError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileStorageError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileStorageError.__init_from_bytes__(json.dumps({"storageName": "local_sqlite"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileStorageError.set_target_from_file, self.jsonLogFileStorageError.set_target_from_instance):
            self.jsonLogFileStorageError.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileStorageError.targetId == 55
            assert self.jsonLogFileStorageError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileStorageError.targetClassName == "CustomFile"
            assert self.jsonLogFileStorageError.targetClassId == 12
            assert self.jsonLogFileStorageError.targetClassCode == 0x120
            assert self.jsonLogFileStorageError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileStorageError.targetFileName == sourceFile.fileName
            assert self.jsonLogFileStorageError.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileStorageError.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileStorageError.targetId == 55
            assert self.jsonLogFileStorageError.targetFileSize == sourceFile.fileSize

        self.jsonLogFileStorageError.lock()
        assert self.jsonLogFileStorageError.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileStorageError.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileStorageError.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileStorageError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileStorageError.update({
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
        assert self.jsonLogFileStorageError.targetFilePath == "data/updated.log"
        assert self.jsonLogFileStorageError.targetFileName == "updated.log"
        assert self.jsonLogFileStorageError.targetFileSize == 88
        assert self.jsonLogFileStorageError.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileStorageError.targetId == 43
        assert self.jsonLogFileStorageError.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonLogFileStorageError(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileStorageError(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileStorageError(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileStorageError(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonLogFileStorageError, attrName, new=badValue):
                assert self.jsonLogFileStorageError.check_attributes_conformity() == False
                assert self.jsonLogFileStorageError.to_dict() == {}
                assert str(self.jsonLogFileStorageError) == "class not conform"

        with patch.object(ClassStorageError, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileStorageError.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonLogFileStorageError)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    def test_target_file_refusals(self):
        data = self.jsonLogFileStorageError.to_dict()
        checksum = self.jsonLogFileStorageError.checksum

        assert self.jsonLogFileStorageError.update(False) == False
        assert self.jsonLogFileStorageError.update({"unknownOnly": 123}) == False
        assert self.jsonLogFileStorageError.from_dict(False) == False
        assert self.jsonLogFileStorageError.from_dict({"bad": "dict"}) == False

        with patch.object(JsonFileStorageError, 'from_dict', return_value=False):
            assert self.jsonLogFileStorageError.from_dict(data) == False

        with patch.object(JsonFileStorageError, 'to_dict', return_value=False):
            assert self.jsonLogFileStorageError.to_dict() == {}

        assert self.jsonLogFileStorageError.checksum == checksum

        self.jsonLogFileStorageError.lock()
        checksum = self.jsonLogFileStorageError.checksum
        assert self.jsonLogFileStorageError.update({"targetFileSize": 999}) == False
        assert self.jsonLogFileStorageError.from_dict(data) == False
        assert self.jsonLogFileStorageError.checksum == checksum


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileStorageError(
            storageName="_identity",
            storageAction="_identity",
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
            event="json log file storage error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileStorageError_identity",
            description="instance of json log file storage error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStorageError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all json log file storage error of the core_identity",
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
                JsonLogFileStorageError.__init_from_dict__(instance.to_dict()),
                JsonLogFileStorageError.__init_from_json__(instance.to_json()),
                JsonLogFileStorageError.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileStorageError, FileEvent)
        assert isinstance(self.jsonLogFileStorageError, FileError)
        assert isinstance(self.jsonLogFileStorageError, FileStorageError)
        assert isinstance(self.jsonLogFileStorageError, JsonFileEvent)
        assert isinstance(self.jsonLogFileStorageError, JsonFileError)
        assert isinstance(self.jsonLogFileStorageError, JsonFileStorageError)
        assert isinstance(self.jsonLogFileStorageError, LogFileEvent)
        assert isinstance(self.jsonLogFileStorageError, LogFileError)
        assert isinstance(self.jsonLogFileStorageError, LogFileStorageError)
        assert isinstance(self.jsonLogFileStorageError, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileStorageError, JsonLogFileError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileStorageError.set_target_from_file, self.jsonLogFileStorageError.set_target_from_instance):
            self.jsonLogFileStorageError.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileStorageError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileStorageError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileStorageError.targetJsonIsValid == True
            assert self.jsonLogFileStorageError.targetJsonRootType == "lines"
            assert self.jsonLogFileStorageError.targetJsonLength == 2

            checksum = self.jsonLogFileStorageError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileStorageError.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileStorageError()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileStorageError(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileStorageError(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileStorageError(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileStorageError, attrName, newValue)
            assert getattr(self.jsonLogFileStorageError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileStorageError, attrName, badValue)

            assert getattr(self.jsonLogFileStorageError, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileStorageError, attrName)
            assert getattr(self.jsonLogFileStorageError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileStorageError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileStorageError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileStorageError.check_attributes_conformity() == False
            assert self.jsonLogFileStorageError.to_dict() == {}
            assert str(self.jsonLogFileStorageError) == "class not conform"

            setattr(self.jsonLogFileStorageError, f"_{attrName}", goodValue)
            assert self.jsonLogFileStorageError.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileStorageError.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileStorageError.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileStorageError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileStorageError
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

        for setTarget in (self.jsonLogFileStorageError.set_target_from_file, self.jsonLogFileStorageError.set_target_from_instance):
            self.jsonLogFileStorageError.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileStorageError.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileStorageError.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileStorageError.targetLogIsValid == True
            assert self.jsonLogFileStorageError.targetLogEntryCount == 2
            assert self.jsonLogFileStorageError.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileStorageError.targetLogIsValid == False
            assert self.jsonLogFileStorageError.targetLogEntryCount == 2
            assert self.jsonLogFileStorageError.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileStorageError.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileStorageError.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileStorageError()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileStorageError(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileStorageError(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileStorageError(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileStorageError, attrName, newValue)
            assert getattr(self.jsonLogFileStorageError, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileStorageError, attrName, badValue)

            assert getattr(self.jsonLogFileStorageError, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileStorageError, attrName)
            assert getattr(self.jsonLogFileStorageError, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileStorageError, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileStorageError, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileStorageError.check_attributes_conformity() == False
            assert self.jsonLogFileStorageError.to_dict() == {}
            assert str(self.jsonLogFileStorageError) == "class not conform"

            setattr(self.jsonLogFileStorageError, f"_{attrName}", goodValue)
            assert self.jsonLogFileStorageError.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileStorageError.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileStorageError.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileStorageError(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileStorageError
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileStorageError.to_dict()
        checksum = self.jsonLogFileStorageError.checksum

        assert self.jsonLogFileStorageError.update("not_a_dict") == False
        assert self.jsonLogFileStorageError.update({"unknownKey": 1}) == False
        assert self.jsonLogFileStorageError.from_dict("not_a_dict") == False
        assert self.jsonLogFileStorageError.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileStorageError.checksum == checksum

        with mock.patch.object(JsonFileStorageError, "to_dict", return_value=False):
            assert self.jsonLogFileStorageError.to_dict() == {}
        with mock.patch.object(JsonFileStorageError, "from_dict", return_value=False):
            assert self.jsonLogFileStorageError.from_dict(data) == False
        with mock.patch.object(JsonFileStorageError, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileStorageError.check_attributes_conformity() == False

        self.jsonLogFileStorageError.lock()
        assert self.jsonLogFileStorageError.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileStorageError.from_dict(data) == False