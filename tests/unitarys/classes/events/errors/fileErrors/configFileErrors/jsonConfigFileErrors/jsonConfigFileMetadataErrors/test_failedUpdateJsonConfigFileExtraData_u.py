"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileExtraData import *

class Test_failedUpdateJsonConfigFileExtraData_u(unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFileExtraData

            attribute:
                failedUpdateJsonConfigFileExtraData: class to test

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
        self.failedUpdateJsonConfigFileExtraData = FailedUpdateJsonConfigFileExtraData(
            id=1,
            metadataField="extraData",
            modifiedKeys=["zone", "sensorMode"],
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonConfigFileMetadataError",
            event="failed update json config file extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="FailedUpdateJsonConfigFileExtraData",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FailedUpdateJsonConfigFileExtraData",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["failedUpdateFileExtraDataTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, FailedUpdateJsonConfigFileExtraData)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, FileMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, ClassMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, ClassMetadataEvent)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, ClassError)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, JsonConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, JsonConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, ClassEvent)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, Error)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, Event)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, MainClass)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, Exception)

        assert self.failedUpdateJsonConfigFileExtraData.id == 1
        assert self.failedUpdateJsonConfigFileExtraData.metadataField == "extraData"
        assert self.failedUpdateJsonConfigFileExtraData.modifiedKeys == ["zone", "sensorMode"]
        assert self.failedUpdateJsonConfigFileExtraData.targetId == 42
        assert self.failedUpdateJsonConfigFileExtraData.eventType == "jsonConfigFileMetadataError"
        assert self.failedUpdateJsonConfigFileExtraData.event == "failed update json config file extra data"
        assert self.failedUpdateJsonConfigFileExtraData.eventCode == 500
        assert self.failedUpdateJsonConfigFileExtraData.classType == "FailedUpdateJsonConfigFileExtraData"
        assert self.failedUpdateJsonConfigFileExtraData.className == "FailedUpdateJsonConfigFileExtraData"
        assert self.failedUpdateJsonConfigFileExtraData.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultErr = FailedUpdateJsonConfigFileExtraData(readOnly=False)
        assert defaultErr.id == 0
        assert defaultErr.metadataField == "extraData"
        assert defaultErr.modifiedKeys == []
        assert defaultErr.targetId == 0
        assert defaultErr.eventType == "jsonConfigFileMetadataError"
        assert defaultErr.event == "failed update json config file extra data"
        assert defaultErr.eventCode == 500
        assert defaultErr.eventLevel == 2
        assert defaultErr.classType == "FailedUpdateJsonConfigFileExtraData"
        assert defaultErr.isConform == True

        with self.assertRaises(FailedUpdateJsonConfigFileExtraData):
            raise defaultErr
        with self.assertRaises(FileMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataError):
            raise defaultErr
        with self.assertRaises(ClassMetadataEvent):
            raise defaultErr
        with self.assertRaises(ClassError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileError):
            raise defaultErr
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultErr
        with self.assertRaises(ClassEvent):
            raise defaultErr
        with self.assertRaises(Error):
            raise defaultErr
        with self.assertRaises(Event):
            raise defaultErr

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileExtraData(metadataField=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileExtraData(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileExtraData(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.failedUpdateJsonConfigFileExtraData.to_dict()
        createdError = FailedUpdateJsonConfigFileExtraData.__init_from_dict__(validDict)

        assert isinstance(createdError, FailedUpdateJsonConfigFileExtraData)
        assert isinstance(createdError, FileMetadataError)
        assert isinstance(createdError, JsonConfigFileError)
        assert isinstance(createdError, Error)
        assert createdError.id == validDict["id"]
        assert createdError.metadataField == "extraData"
        assert createdError.modifiedKeys == ["zone", "sensorMode"]
        assert createdError.eventType == "jsonConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileExtraData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFileExtraData.__init_from_dict__({"metadataField": "extraData"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.failedUpdateJsonConfigFileExtraData.to_json()
        createdError = FailedUpdateJsonConfigFileExtraData.__init_from_json__(validJson)

        assert isinstance(createdError, FailedUpdateJsonConfigFileExtraData)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "extraData"
        assert createdError.eventType == "jsonConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileExtraData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFileExtraData.__init_from_json__(json.dumps({"metadataField": "extraData"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.failedUpdateJsonConfigFileExtraData.to_bytes()
        createdError = FailedUpdateJsonConfigFileExtraData.__init_from_bytes__(validBytes)

        assert isinstance(createdError, FailedUpdateJsonConfigFileExtraData)
        assert isinstance(createdError, FileMetadataError)
        assert createdError.metadataField == "extraData"
        assert createdError.eventType == "jsonConfigFileMetadataError"
        assert createdError.isConform == True

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileExtraData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateJsonConfigFileExtraData.__init_from_bytes__(json.dumps({"metadataField": "extraData"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.failedUpdateJsonConfigFileExtraData.set_target_from_file, self.failedUpdateJsonConfigFileExtraData.set_target_from_instance):
            self.failedUpdateJsonConfigFileExtraData.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFileExtraData.targetId == 55
            assert self.failedUpdateJsonConfigFileExtraData.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFileExtraData.targetClassName == "CustomFile"
            assert self.failedUpdateJsonConfigFileExtraData.targetClassId == 12
            assert self.failedUpdateJsonConfigFileExtraData.targetClassCode == 0x120
            assert self.failedUpdateJsonConfigFileExtraData.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFileExtraData.targetFileName == sourceFile.fileName
            assert self.failedUpdateJsonConfigFileExtraData.targetFileSize == sourceFile.fileSize
            assert self.failedUpdateJsonConfigFileExtraData.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.failedUpdateJsonConfigFileExtraData.targetId == 55
            assert self.failedUpdateJsonConfigFileExtraData.targetFileSize == sourceFile.fileSize

        self.failedUpdateJsonConfigFileExtraData.lock()
        assert self.failedUpdateJsonConfigFileExtraData.set_target_from_file(sourceFile) == False
        assert self.failedUpdateJsonConfigFileExtraData.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.failedUpdateJsonConfigFileExtraData.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = FailedUpdateJsonConfigFileExtraData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.failedUpdateJsonConfigFileExtraData.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.failedUpdateJsonConfigFileExtraData.targetFilePath == "data/updated.json"
        assert self.failedUpdateJsonConfigFileExtraData.targetFileName == "updated.json"
        assert self.failedUpdateJsonConfigFileExtraData.targetFileSize == 88
        assert self.failedUpdateJsonConfigFileExtraData.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.failedUpdateJsonConfigFileExtraData.targetId == 43
        assert self.failedUpdateJsonConfigFileExtraData.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return FailedUpdateJsonConfigFileExtraData(
            metadataField="extraData_identity",
            modifiedKeys=['description', 'tags'],
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            eventType="fileMetadataError_identity",
            event="failed update json config file extra data_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FailedUpdateFileExtraData_identity",
            description="instance of failed update json config file extra data error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FailedUpdateFileExtraData_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a failed update json config file extra data error_identity",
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
                FailedUpdateJsonConfigFileExtraData.__init_from_dict__(instance.to_dict()),
                FailedUpdateJsonConfigFileExtraData.__init_from_json__(instance.to_json()),
                FailedUpdateJsonConfigFileExtraData.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, FileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, FileError)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, FileMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, FailedUpdateFileExtraData)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, JsonFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, JsonFileError)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, JsonFileMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, FailedUpdateJsonFileExtraData)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, ConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, ConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, ConfigFileMetadataError)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, FailedUpdateConfigFileExtraData)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, JsonConfigFileEvent)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, JsonConfigFileError)
        assert isinstance(self.failedUpdateJsonConfigFileExtraData, JsonConfigFileMetadataError)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.failedUpdateJsonConfigFileExtraData.set_target_from_file, self.failedUpdateJsonConfigFileExtraData.set_target_from_instance):
            self.failedUpdateJsonConfigFileExtraData.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFileExtraData.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFileExtraData.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFileExtraData.targetJsonIsValid == True
            assert self.failedUpdateJsonConfigFileExtraData.targetJsonRootType == "object"
            assert self.failedUpdateJsonConfigFileExtraData.targetJsonLength == 2

            checksum = self.failedUpdateJsonConfigFileExtraData.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonConfigFileExtraData.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = FailedUpdateJsonConfigFileExtraData()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileExtraData(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileExtraData(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileExtraData(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.failedUpdateJsonConfigFileExtraData, attrName, newValue)
            assert getattr(self.failedUpdateJsonConfigFileExtraData, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonConfigFileExtraData, attrName, badValue)

            assert getattr(self.failedUpdateJsonConfigFileExtraData, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.failedUpdateJsonConfigFileExtraData, attrName)
            assert getattr(self.failedUpdateJsonConfigFileExtraData, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonConfigFileExtraData, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonConfigFileExtraData, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonConfigFileExtraData.check_attributes_conformity() == False
            assert self.failedUpdateJsonConfigFileExtraData.to_dict() == {}
            assert str(self.failedUpdateJsonConfigFileExtraData) == "class not conform"

            setattr(self.failedUpdateJsonConfigFileExtraData, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonConfigFileExtraData.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.failedUpdateJsonConfigFileExtraData.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.failedUpdateJsonConfigFileExtraData.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = FailedUpdateJsonConfigFileExtraData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonConfigFileExtraData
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

        for setTarget in (self.failedUpdateJsonConfigFileExtraData.set_target_from_file, self.failedUpdateJsonConfigFileExtraData.set_target_from_instance):
            self.failedUpdateJsonConfigFileExtraData.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.failedUpdateJsonConfigFileExtraData.targetClassUuid == sourceFile.uuid
            assert self.failedUpdateJsonConfigFileExtraData.targetFilePath == sourceFile.filePath
            assert self.failedUpdateJsonConfigFileExtraData.targetConfigIsValid == True
            assert self.failedUpdateJsonConfigFileExtraData.targetConfigFormat == "json"
            assert self.failedUpdateJsonConfigFileExtraData.targetConfigIsComplete == True

            checksum = self.failedUpdateJsonConfigFileExtraData.checksum
            assert setTarget(basicFile) == False
            assert self.failedUpdateJsonConfigFileExtraData.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = FailedUpdateJsonConfigFileExtraData()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileExtraData(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileExtraData(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            FailedUpdateJsonConfigFileExtraData(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.failedUpdateJsonConfigFileExtraData, attrName, newValue)
            assert getattr(self.failedUpdateJsonConfigFileExtraData, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateJsonConfigFileExtraData, attrName, badValue)

            assert getattr(self.failedUpdateJsonConfigFileExtraData, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.failedUpdateJsonConfigFileExtraData, attrName)
            assert getattr(self.failedUpdateJsonConfigFileExtraData, f"check_{attrName}_conformity")() == True

            setattr(self.failedUpdateJsonConfigFileExtraData, f"_{attrName}", badValue)
            assert getattr(self.failedUpdateJsonConfigFileExtraData, f"check_{attrName}_conformity")() == False
            assert self.failedUpdateJsonConfigFileExtraData.check_attributes_conformity() == False
            assert self.failedUpdateJsonConfigFileExtraData.to_dict() == {}
            assert str(self.failedUpdateJsonConfigFileExtraData) == "class not conform"

            setattr(self.failedUpdateJsonConfigFileExtraData, f"_{attrName}", goodValue)
            assert self.failedUpdateJsonConfigFileExtraData.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.failedUpdateJsonConfigFileExtraData.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.failedUpdateJsonConfigFileExtraData.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = FailedUpdateJsonConfigFileExtraData(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.failedUpdateJsonConfigFileExtraData
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.failedUpdateJsonConfigFileExtraData.to_dict()
        checksum = self.failedUpdateJsonConfigFileExtraData.checksum

        assert self.failedUpdateJsonConfigFileExtraData.update("not_a_dict") == False
        assert self.failedUpdateJsonConfigFileExtraData.update({"unknownKey": 1}) == False
        assert self.failedUpdateJsonConfigFileExtraData.from_dict("not_a_dict") == False
        assert self.failedUpdateJsonConfigFileExtraData.from_dict({"targetConfigIsValid": False}) == False
        assert self.failedUpdateJsonConfigFileExtraData.checksum == checksum

        with mock.patch.object(FailedUpdateJsonFileExtraData, "to_dict", return_value=False):
            assert self.failedUpdateJsonConfigFileExtraData.to_dict() == {}
        with mock.patch.object(FailedUpdateJsonFileExtraData, "from_dict", return_value=False):
            assert self.failedUpdateJsonConfigFileExtraData.from_dict(data) == False
        with mock.patch.object(FailedUpdateJsonFileExtraData, "check_attributes_conformity", return_value=False):
            assert self.failedUpdateJsonConfigFileExtraData.check_attributes_conformity() == False

        self.failedUpdateJsonConfigFileExtraData.lock()
        assert self.failedUpdateJsonConfigFileExtraData.update({"targetConfigIsValid": False}) == False
        assert self.failedUpdateJsonConfigFileExtraData.from_dict(data) == False