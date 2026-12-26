"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileDeleted import *

class Test_jsonConfigFileDeleted_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileDeleted

            attribute:
                jsonConfigFileDeleted: class to test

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
        self.jsonConfigFileDeleted = JsonConfigFileDeleted(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            fileAction="delete",
            destinationPath="",
            targetFileSize=100,
            targetFileName="report.json",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonConfigFileManipulationEvent",
            event="json config file deleted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileDeleted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileDeleted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDeletedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileDeleted, JsonConfigFileDeleted)
        assert isinstance(self.jsonConfigFileDeleted, FileManipulationEvent)
        assert isinstance(self.jsonConfigFileDeleted, FileOperationEvent)
        assert isinstance(self.jsonConfigFileDeleted, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileDeleted, ClassEvent)
        assert isinstance(self.jsonConfigFileDeleted, Event)
        assert isinstance(self.jsonConfigFileDeleted, MainClass)
        assert isinstance(self.jsonConfigFileDeleted, Exception)

        assert self.jsonConfigFileDeleted.id == 1
        assert self.jsonConfigFileDeleted.targetFilePath == "data/report.json"
        assert self.jsonConfigFileDeleted.fileAction == "delete"
        assert self.jsonConfigFileDeleted.destinationPath == ""
        assert self.jsonConfigFileDeleted.targetFileSize == 100
        assert self.jsonConfigFileDeleted.targetFileName == "report.json"
        assert self.jsonConfigFileDeleted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileDeleted.targetId == 42
        assert self.jsonConfigFileDeleted.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileDeleted.eventType == "jsonConfigFileManipulationEvent"
        assert self.jsonConfigFileDeleted.event == "json config file deleted"
        assert self.jsonConfigFileDeleted.classType == "JsonConfigFileDeleted"
        assert self.jsonConfigFileDeleted.className == "JsonConfigFileDeleted"
        assert self.jsonConfigFileDeleted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileDeleted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "delete"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileManipulationEvent"
        assert defaultEvt.event == "json config file deleted"
        assert defaultEvt.classType == "JsonConfigFileDeleted"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileDeleted):
            raise defaultEvt
        with self.assertRaises(FileManipulationEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonConfigFileDeleted(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileDeleted(fileAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileDeleted(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileDeleted(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileDeleted.to_dict()
        createdEvent = JsonConfigFileDeleted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileDeleted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileDeleted.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileDeleted.to_json()
        createdEvent = JsonConfigFileDeleted.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileDeleted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileDeleted.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileDeleted.to_bytes()
        createdEvent = JsonConfigFileDeleted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileDeleted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileDeleted.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileDeleted.set_target_from_file, self.jsonConfigFileDeleted.set_target_from_instance):
            self.jsonConfigFileDeleted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileDeleted.targetId == 55
            assert self.jsonConfigFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileDeleted.targetClassName == "CustomFile"
            assert self.jsonConfigFileDeleted.targetClassId == 12
            assert self.jsonConfigFileDeleted.targetClassCode == 0x120
            assert self.jsonConfigFileDeleted.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileDeleted.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileDeleted.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileDeleted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonConfigFileDeleted.lock()
        assert self.jsonConfigFileDeleted.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileDeleted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileDeleted.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileDeleted.update({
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
        assert self.jsonConfigFileDeleted.targetFileSize == 88
        assert self.jsonConfigFileDeleted.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileDeleted.targetFileName == "updated.json"
        assert self.jsonConfigFileDeleted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileDeleted.targetId == 43
        assert self.jsonConfigFileDeleted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileDeleted(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationEvent_identity",
            event="json config file deleted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeleted_identity",
            description="instance of json config file deleted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeleted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file deleted event_identity",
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
                JsonConfigFileDeleted.__init_from_dict__(instance.to_dict()),
                JsonConfigFileDeleted.__init_from_json__(instance.to_json()),
                JsonConfigFileDeleted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileDeleted, FileEvent)
        assert isinstance(self.jsonConfigFileDeleted, FileOperationEvent)
        assert isinstance(self.jsonConfigFileDeleted, FileManipulationEvent)
        assert isinstance(self.jsonConfigFileDeleted, FileDeleted)
        assert isinstance(self.jsonConfigFileDeleted, JsonFileEvent)
        assert isinstance(self.jsonConfigFileDeleted, JsonFileOperationEvent)
        assert isinstance(self.jsonConfigFileDeleted, JsonFileManipulationEvent)
        assert isinstance(self.jsonConfigFileDeleted, JsonFileDeleted)
        assert isinstance(self.jsonConfigFileDeleted, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileDeleted, ConfigFileOperationEvent)
        assert isinstance(self.jsonConfigFileDeleted, ConfigFileManipulationEvent)
        assert isinstance(self.jsonConfigFileDeleted, ConfigFileDeleted)
        assert isinstance(self.jsonConfigFileDeleted, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileDeleted, JsonConfigFileOperationEvent)
        assert isinstance(self.jsonConfigFileDeleted, JsonConfigFileManipulationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileDeleted.set_target_from_file, self.jsonConfigFileDeleted.set_target_from_instance):
            self.jsonConfigFileDeleted.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileDeleted.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileDeleted.targetJsonIsValid == True
            assert self.jsonConfigFileDeleted.targetJsonRootType == "object"
            assert self.jsonConfigFileDeleted.targetJsonLength == 2

            checksum = self.jsonConfigFileDeleted.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileDeleted.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileDeleted()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileDeleted(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileDeleted(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileDeleted(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileDeleted, attrName, newValue)
            assert getattr(self.jsonConfigFileDeleted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileDeleted, attrName, badValue)

            assert getattr(self.jsonConfigFileDeleted, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileDeleted, attrName)
            assert getattr(self.jsonConfigFileDeleted, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileDeleted, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileDeleted, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileDeleted.check_attributes_conformity() == False
            assert self.jsonConfigFileDeleted.to_dict() == {}
            assert str(self.jsonConfigFileDeleted) == "class not conform"

            setattr(self.jsonConfigFileDeleted, f"_{attrName}", goodValue)
            assert self.jsonConfigFileDeleted.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileDeleted.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileDeleted.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileDeleted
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

        for setTarget in (self.jsonConfigFileDeleted.set_target_from_file, self.jsonConfigFileDeleted.set_target_from_instance):
            self.jsonConfigFileDeleted.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileDeleted.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileDeleted.targetConfigIsValid == True
            assert self.jsonConfigFileDeleted.targetConfigFormat == "json"
            assert self.jsonConfigFileDeleted.targetConfigIsComplete == True

            checksum = self.jsonConfigFileDeleted.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileDeleted.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileDeleted()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileDeleted(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileDeleted(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileDeleted(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileDeleted, attrName, newValue)
            assert getattr(self.jsonConfigFileDeleted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileDeleted, attrName, badValue)

            assert getattr(self.jsonConfigFileDeleted, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileDeleted, attrName)
            assert getattr(self.jsonConfigFileDeleted, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileDeleted, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileDeleted, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileDeleted.check_attributes_conformity() == False
            assert self.jsonConfigFileDeleted.to_dict() == {}
            assert str(self.jsonConfigFileDeleted) == "class not conform"

            setattr(self.jsonConfigFileDeleted, f"_{attrName}", goodValue)
            assert self.jsonConfigFileDeleted.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileDeleted.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileDeleted.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileDeleted
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileDeleted.to_dict()
        checksum = self.jsonConfigFileDeleted.checksum

        assert self.jsonConfigFileDeleted.update("not_a_dict") == False
        assert self.jsonConfigFileDeleted.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileDeleted.from_dict("not_a_dict") == False
        assert self.jsonConfigFileDeleted.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileDeleted.checksum == checksum

        with mock.patch.object(JsonFileDeleted, "to_dict", return_value=False):
            assert self.jsonConfigFileDeleted.to_dict() == {}
        with mock.patch.object(JsonFileDeleted, "from_dict", return_value=False):
            assert self.jsonConfigFileDeleted.from_dict(data) == False
        with mock.patch.object(JsonFileDeleted, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileDeleted.check_attributes_conformity() == False

        self.jsonConfigFileDeleted.lock()
        assert self.jsonConfigFileDeleted.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileDeleted.from_dict(data) == False