"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileMoved import *

class Test_jsonConfigFileMoved_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileMoved

            attribute:
                jsonConfigFileMoved: class to test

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
        self.jsonConfigFileMoved = JsonConfigFileMoved(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            fileAction="move",
            destinationPath="data/archive/report.json",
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
            event="json config file moved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileMoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileMoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileMoved, JsonConfigFileMoved)
        assert isinstance(self.jsonConfigFileMoved, FileManipulationEvent)
        assert isinstance(self.jsonConfigFileMoved, FileOperationEvent)
        assert isinstance(self.jsonConfigFileMoved, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileMoved, ClassEvent)
        assert isinstance(self.jsonConfigFileMoved, Event)
        assert isinstance(self.jsonConfigFileMoved, MainClass)
        assert isinstance(self.jsonConfigFileMoved, Exception)

        assert self.jsonConfigFileMoved.id == 1
        assert self.jsonConfigFileMoved.targetFilePath == "data/report.json"
        assert self.jsonConfigFileMoved.fileAction == "move"
        assert self.jsonConfigFileMoved.destinationPath == "data/archive/report.json"
        assert self.jsonConfigFileMoved.targetFileSize == 100
        assert self.jsonConfigFileMoved.targetFileName == "report.json"
        assert self.jsonConfigFileMoved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileMoved.targetId == 42
        assert self.jsonConfigFileMoved.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileMoved.eventType == "jsonConfigFileManipulationEvent"
        assert self.jsonConfigFileMoved.event == "json config file moved"
        assert self.jsonConfigFileMoved.classType == "JsonConfigFileMoved"
        assert self.jsonConfigFileMoved.className == "JsonConfigFileMoved"
        assert self.jsonConfigFileMoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileMoved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "move"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileManipulationEvent"
        assert defaultEvt.event == "json config file moved"
        assert defaultEvt.classType == "JsonConfigFileMoved"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileMoved):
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
            JsonConfigFileMoved(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileMoved(fileAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileMoved(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileMoved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileMoved.to_dict()
        createdEvent = JsonConfigFileMoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileMoved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileMoved.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileMoved.to_json()
        createdEvent = JsonConfigFileMoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileMoved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileMoved.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileMoved.to_bytes()
        createdEvent = JsonConfigFileMoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileMoved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileMoved.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileMoved.set_target_from_file, self.jsonConfigFileMoved.set_target_from_instance):
            self.jsonConfigFileMoved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileMoved.targetId == 55
            assert self.jsonConfigFileMoved.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileMoved.targetClassName == "CustomFile"
            assert self.jsonConfigFileMoved.targetClassId == 12
            assert self.jsonConfigFileMoved.targetClassCode == 0x120
            assert self.jsonConfigFileMoved.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileMoved.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileMoved.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileMoved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonConfigFileMoved.lock()
        assert self.jsonConfigFileMoved.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileMoved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileMoved.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileMoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileMoved.update({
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
        assert self.jsonConfigFileMoved.targetFileSize == 88
        assert self.jsonConfigFileMoved.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileMoved.targetFileName == "updated.json"
        assert self.jsonConfigFileMoved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileMoved.targetId == 43
        assert self.jsonConfigFileMoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileMoved(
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
            event="json config file moved_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMoved_identity",
            description="instance of json config file moved event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file moved event_identity",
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
                JsonConfigFileMoved.__init_from_dict__(instance.to_dict()),
                JsonConfigFileMoved.__init_from_json__(instance.to_json()),
                JsonConfigFileMoved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileMoved, FileEvent)
        assert isinstance(self.jsonConfigFileMoved, FileOperationEvent)
        assert isinstance(self.jsonConfigFileMoved, FileManipulationEvent)
        assert isinstance(self.jsonConfigFileMoved, FileMoved)
        assert isinstance(self.jsonConfigFileMoved, JsonFileEvent)
        assert isinstance(self.jsonConfigFileMoved, JsonFileOperationEvent)
        assert isinstance(self.jsonConfigFileMoved, JsonFileManipulationEvent)
        assert isinstance(self.jsonConfigFileMoved, JsonFileMoved)
        assert isinstance(self.jsonConfigFileMoved, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileMoved, ConfigFileOperationEvent)
        assert isinstance(self.jsonConfigFileMoved, ConfigFileManipulationEvent)
        assert isinstance(self.jsonConfigFileMoved, ConfigFileMoved)
        assert isinstance(self.jsonConfigFileMoved, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileMoved, JsonConfigFileOperationEvent)
        assert isinstance(self.jsonConfigFileMoved, JsonConfigFileManipulationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileMoved.set_target_from_file, self.jsonConfigFileMoved.set_target_from_instance):
            self.jsonConfigFileMoved.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileMoved.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileMoved.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileMoved.targetJsonIsValid == True
            assert self.jsonConfigFileMoved.targetJsonRootType == "object"
            assert self.jsonConfigFileMoved.targetJsonLength == 2

            checksum = self.jsonConfigFileMoved.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileMoved.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileMoved()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileMoved(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileMoved(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileMoved(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileMoved, attrName, newValue)
            assert getattr(self.jsonConfigFileMoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileMoved, attrName, badValue)

            assert getattr(self.jsonConfigFileMoved, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileMoved, attrName)
            assert getattr(self.jsonConfigFileMoved, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileMoved, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileMoved, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileMoved.check_attributes_conformity() == False
            assert self.jsonConfigFileMoved.to_dict() == {}
            assert str(self.jsonConfigFileMoved) == "class not conform"

            setattr(self.jsonConfigFileMoved, f"_{attrName}", goodValue)
            assert self.jsonConfigFileMoved.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileMoved.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileMoved.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileMoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileMoved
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

        for setTarget in (self.jsonConfigFileMoved.set_target_from_file, self.jsonConfigFileMoved.set_target_from_instance):
            self.jsonConfigFileMoved.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileMoved.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileMoved.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileMoved.targetConfigIsValid == True
            assert self.jsonConfigFileMoved.targetConfigFormat == "json"
            assert self.jsonConfigFileMoved.targetConfigIsComplete == True

            checksum = self.jsonConfigFileMoved.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileMoved.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileMoved()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileMoved(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileMoved(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileMoved(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileMoved, attrName, newValue)
            assert getattr(self.jsonConfigFileMoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileMoved, attrName, badValue)

            assert getattr(self.jsonConfigFileMoved, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileMoved, attrName)
            assert getattr(self.jsonConfigFileMoved, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileMoved, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileMoved, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileMoved.check_attributes_conformity() == False
            assert self.jsonConfigFileMoved.to_dict() == {}
            assert str(self.jsonConfigFileMoved) == "class not conform"

            setattr(self.jsonConfigFileMoved, f"_{attrName}", goodValue)
            assert self.jsonConfigFileMoved.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileMoved.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileMoved.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileMoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileMoved
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileMoved.to_dict()
        checksum = self.jsonConfigFileMoved.checksum

        assert self.jsonConfigFileMoved.update("not_a_dict") == False
        assert self.jsonConfigFileMoved.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileMoved.from_dict("not_a_dict") == False
        assert self.jsonConfigFileMoved.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileMoved.checksum == checksum

        with mock.patch.object(JsonFileMoved, "to_dict", return_value=False):
            assert self.jsonConfigFileMoved.to_dict() == {}
        with mock.patch.object(JsonFileMoved, "from_dict", return_value=False):
            assert self.jsonConfigFileMoved.from_dict(data) == False
        with mock.patch.object(JsonFileMoved, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileMoved.check_attributes_conformity() == False

        self.jsonConfigFileMoved.lock()
        assert self.jsonConfigFileMoved.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileMoved.from_dict(data) == False