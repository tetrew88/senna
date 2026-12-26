"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.invalidJsonConfigFileData import *

class Test_invalidJsonConfigFileData_u(unittest.TestCase):
    """
        testing class of the InvalidJsonConfigFileData

            attribute:
                invalidJsonConfigFileData: class to test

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
        self.invalidJsonConfigFileData = InvalidJsonConfigFileData(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.json",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonConfigFileWriteError",
            event="invalid json config file data",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=422,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="InvalidJsonConfigFileData",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="InvalidJsonConfigFileData",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedWriteFileTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.invalidJsonConfigFileData, InvalidJsonConfigFileData)
        assert isinstance(self.invalidJsonConfigFileData, JsonConfigFileWriteError)
        assert isinstance(self.invalidJsonConfigFileData, FileWriteEvent)
        assert isinstance(self.invalidJsonConfigFileData, FileOperationError)
        assert isinstance(self.invalidJsonConfigFileData, FileOperationEvent)
        assert isinstance(self.invalidJsonConfigFileData, JsonConfigFileError)
        assert isinstance(self.invalidJsonConfigFileData, JsonConfigFileEvent)
        assert isinstance(self.invalidJsonConfigFileData, ClassError)
        assert isinstance(self.invalidJsonConfigFileData, ClassEvent)
        assert isinstance(self.invalidJsonConfigFileData, Error)
        assert isinstance(self.invalidJsonConfigFileData, Event)
        assert isinstance(self.invalidJsonConfigFileData, MainClass)
        assert isinstance(self.invalidJsonConfigFileData, Exception)

        assert self.invalidJsonConfigFileData.id == 1
        assert self.invalidJsonConfigFileData.targetFilePath == "data/report.json"
        assert self.invalidJsonConfigFileData.fileAction == "write"
        assert self.invalidJsonConfigFileData.targetId == 42
        assert self.invalidJsonConfigFileData.eventType == "jsonConfigFileWriteError"
        assert self.invalidJsonConfigFileData.event == "invalid json config file data"
        assert self.invalidJsonConfigFileData.eventCode == 422
        assert self.invalidJsonConfigFileData.classType == "InvalidJsonConfigFileData"
        assert self.invalidJsonConfigFileData.className == "InvalidJsonConfigFileData"
        assert self.invalidJsonConfigFileData.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = InvalidJsonConfigFileData(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.targetFilePath == ""
        assert defaultErr.fileAction == "write"
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileWriteError"
        assert defaultErr.event == "invalid json config file data"
        assert defaultErr.eventCode == 422
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "InvalidJsonConfigFileData"
        assert defaultErr.isConform == True

        with self.assertRaises(InvalidJsonConfigFileData):
            raise defaultErr
        with self.assertRaises(JsonConfigFileWriteError):
            raise defaultErr
        with self.assertRaises(FileWriteEvent):
            raise defaultErr
        with self.assertRaises(FileOperationError):
            raise defaultErr
        with self.assertRaises(FileOperationEvent):
            raise defaultErr
        with self.assertRaises(JsonConfigFileError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            InvalidJsonConfigFileData(targetFilePath=123)
        with self.assertRaises(TypeError):
            InvalidJsonConfigFileData(fileAction=123)
        with self.assertRaises(TypeError):
            InvalidJsonConfigFileData(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.invalidJsonConfigFileData.to_dict()
        createdError = InvalidJsonConfigFileData.__init_from_dict__(validDict)

        assert isinstance(createdError, InvalidJsonConfigFileData)
        assert isinstance(createdError, JsonConfigFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.id == validDict["id"]
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.fileAction == "write"
        assert createdError.eventType == "jsonConfigFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonConfigFileData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidJsonConfigFileData.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.invalidJsonConfigFileData.to_json()
        createdError = InvalidJsonConfigFileData.__init_from_json__(validJson)

        assert isinstance(createdError, InvalidJsonConfigFileData)
        assert isinstance(createdError, JsonConfigFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonConfigFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonConfigFileData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidJsonConfigFileData.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.invalidJsonConfigFileData.to_bytes()
        createdError = InvalidJsonConfigFileData.__init_from_bytes__(validBytes)

        assert isinstance(createdError, InvalidJsonConfigFileData)
        assert isinstance(createdError, JsonConfigFileWriteError)
        assert isinstance(createdError, FileWriteEvent)
        assert isinstance(createdError, FileOperationError)
        assert isinstance(createdError, FileOperationEvent)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, JsonConfigFileEvent)
        assert isinstance(createdError, ClassError)
        assert isinstance(createdError, ClassEvent)
        assert isinstance(createdError, Error)
        assert isinstance(createdError, Event)
        assert createdError.targetFilePath == "data/report.json"
        assert createdError.eventType == "jsonConfigFileWriteError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            InvalidJsonConfigFileData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidJsonConfigFileData.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.invalidJsonConfigFileData.set_target_from_file, self.invalidJsonConfigFileData.set_target_from_instance):
            self.invalidJsonConfigFileData.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonConfigFileData.targetId == 55
            assert self.invalidJsonConfigFileData.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonConfigFileData.targetClassName == "CustomFile"
            assert self.invalidJsonConfigFileData.targetClassId == 12
            assert self.invalidJsonConfigFileData.targetClassCode == 0x120
            assert self.invalidJsonConfigFileData.targetFileSize == sourceFile.fileSize
            assert self.invalidJsonConfigFileData.targetFilePath == sourceFile.filePath
            assert self.invalidJsonConfigFileData.targetFileName == sourceFile.fileName
            assert self.invalidJsonConfigFileData.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.invalidJsonConfigFileData.lock()
        assert self.invalidJsonConfigFileData.set_target_from_file(sourceFile) == False
        assert self.invalidJsonConfigFileData.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.invalidJsonConfigFileData.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = InvalidJsonConfigFileData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.invalidJsonConfigFileData.update({
            "targetFileSize": 88,
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.invalidJsonConfigFileData.targetFileSize == 88
        assert self.invalidJsonConfigFileData.targetFilePath == "data/updated.json"
        assert self.invalidJsonConfigFileData.targetFileName == "updated.json"
        assert self.invalidJsonConfigFileData.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.invalidJsonConfigFileData.targetId == 43
        assert self.invalidJsonConfigFileData.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return InvalidJsonConfigFileData(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteError_identity",
            event="failed write file_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedWriteFile_identity",
            description="instance of invalid json config file data error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedWriteFile_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a invalid json config file data error_identity",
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
                InvalidJsonConfigFileData.__init_from_dict__(instance.to_dict()),
                InvalidJsonConfigFileData.__init_from_json__(instance.to_json()),
                InvalidJsonConfigFileData.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.invalidJsonConfigFileData, FileEvent)
        assert isinstance(self.invalidJsonConfigFileData, FileError)
        assert isinstance(self.invalidJsonConfigFileData, FileOperationEvent)
        assert isinstance(self.invalidJsonConfigFileData, FileOperationError)
        assert isinstance(self.invalidJsonConfigFileData, FileWriteEvent)
        assert isinstance(self.invalidJsonConfigFileData, FileWriteError)
        assert isinstance(self.invalidJsonConfigFileData, JsonFileEvent)
        assert isinstance(self.invalidJsonConfigFileData, JsonFileError)
        assert isinstance(self.invalidJsonConfigFileData, JsonFileOperationError)
        assert isinstance(self.invalidJsonConfigFileData, JsonFileWriteError)
        assert isinstance(self.invalidJsonConfigFileData, InvalidJsonFileData)
        assert isinstance(self.invalidJsonConfigFileData, ConfigFileEvent)
        assert isinstance(self.invalidJsonConfigFileData, ConfigFileError)
        assert isinstance(self.invalidJsonConfigFileData, ConfigFileOperationError)
        assert isinstance(self.invalidJsonConfigFileData, ConfigFileWriteError)
        assert isinstance(self.invalidJsonConfigFileData, InvalidConfigFileData)
        assert isinstance(self.invalidJsonConfigFileData, JsonConfigFileEvent)
        assert isinstance(self.invalidJsonConfigFileData, JsonConfigFileError)
        assert isinstance(self.invalidJsonConfigFileData, JsonConfigFileOperationError)
        assert isinstance(self.invalidJsonConfigFileData, JsonConfigFileWriteError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.invalidJsonConfigFileData.set_target_from_file, self.invalidJsonConfigFileData.set_target_from_instance):
            self.invalidJsonConfigFileData.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonConfigFileData.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonConfigFileData.targetFilePath == sourceFile.filePath
            assert self.invalidJsonConfigFileData.targetJsonIsValid == True
            assert self.invalidJsonConfigFileData.targetJsonRootType == "object"
            assert self.invalidJsonConfigFileData.targetJsonLength == 2

            checksum = self.invalidJsonConfigFileData.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonConfigFileData.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = InvalidJsonConfigFileData()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            InvalidJsonConfigFileData(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonConfigFileData(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            InvalidJsonConfigFileData(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.invalidJsonConfigFileData, attrName, newValue)
            assert getattr(self.invalidJsonConfigFileData, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonConfigFileData, attrName, badValue)

            assert getattr(self.invalidJsonConfigFileData, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.invalidJsonConfigFileData, attrName)
            assert getattr(self.invalidJsonConfigFileData, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonConfigFileData, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonConfigFileData, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonConfigFileData.check_attributes_conformity() == False
            assert self.invalidJsonConfigFileData.to_dict() == {}
            assert str(self.invalidJsonConfigFileData) == "class not conform"

            setattr(self.invalidJsonConfigFileData, f"_{attrName}", goodValue)
            assert self.invalidJsonConfigFileData.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.invalidJsonConfigFileData.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.invalidJsonConfigFileData.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = InvalidJsonConfigFileData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonConfigFileData
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.invalidJsonConfigFileData.set_target_from_file, self.invalidJsonConfigFileData.set_target_from_instance):
            self.invalidJsonConfigFileData.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.invalidJsonConfigFileData.targetClassUuid == sourceFile.uuid
            assert self.invalidJsonConfigFileData.targetFilePath == sourceFile.filePath
            assert self.invalidJsonConfigFileData.targetConfigIsValid == True
            assert self.invalidJsonConfigFileData.targetConfigFormat == "json"
            assert self.invalidJsonConfigFileData.targetConfigIsComplete == True

            checksum = self.invalidJsonConfigFileData.checksum
            assert setTarget(basicFile) == False
            assert self.invalidJsonConfigFileData.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = InvalidJsonConfigFileData()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            InvalidJsonConfigFileData(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            InvalidJsonConfigFileData(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            InvalidJsonConfigFileData(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.invalidJsonConfigFileData, attrName, newValue)
            assert getattr(self.invalidJsonConfigFileData, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidJsonConfigFileData, attrName, badValue)

            assert getattr(self.invalidJsonConfigFileData, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.invalidJsonConfigFileData, attrName)
            assert getattr(self.invalidJsonConfigFileData, f"check_{attrName}_conformity")() == True

            setattr(self.invalidJsonConfigFileData, f"_{attrName}", badValue)
            assert getattr(self.invalidJsonConfigFileData, f"check_{attrName}_conformity")() == False
            assert self.invalidJsonConfigFileData.check_attributes_conformity() == False
            assert self.invalidJsonConfigFileData.to_dict() == {}
            assert str(self.invalidJsonConfigFileData) == "class not conform"

            setattr(self.invalidJsonConfigFileData, f"_{attrName}", goodValue)
            assert self.invalidJsonConfigFileData.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.invalidJsonConfigFileData.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.invalidJsonConfigFileData.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = InvalidJsonConfigFileData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.invalidJsonConfigFileData
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.invalidJsonConfigFileData.to_dict()
        checksum = self.invalidJsonConfigFileData.checksum

        assert self.invalidJsonConfigFileData.update("not_a_dict") == False
        assert self.invalidJsonConfigFileData.update({"unknownKey": 1}) == False
        assert self.invalidJsonConfigFileData.from_dict("not_a_dict") == False
        assert self.invalidJsonConfigFileData.from_dict({"targetConfigIsValid": False}) == False
        assert self.invalidJsonConfigFileData.checksum == checksum

        with mock.patch.object(InvalidJsonFileData, "to_dict", return_value=False):
            assert self.invalidJsonConfigFileData.to_dict() == {}
        with mock.patch.object(InvalidJsonFileData, "from_dict", return_value=False):
            assert self.invalidJsonConfigFileData.from_dict(data) == False
        with mock.patch.object(InvalidJsonFileData, "check_attributes_conformity", return_value=False):
            assert self.invalidJsonConfigFileData.check_attributes_conformity() == False

        self.invalidJsonConfigFileData.lock()
        assert self.invalidJsonConfigFileData.update({"targetConfigIsValid": False}) == False
        assert self.invalidJsonConfigFileData.from_dict(data) == False