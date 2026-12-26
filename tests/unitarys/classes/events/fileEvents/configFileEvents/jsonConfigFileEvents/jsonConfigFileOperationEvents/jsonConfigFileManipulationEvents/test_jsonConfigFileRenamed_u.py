"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileRenamed import *

class Test_jsonConfigFileRenamed_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileRenamed

            attribute:
                jsonConfigFileRenamed: class to test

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
        self.jsonConfigFileRenamed = JsonConfigFileRenamed(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            fileAction="rename",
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
            event="json config file renamed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileRenamed",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileRenamed",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileRenamedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileRenamed, JsonConfigFileRenamed)
        assert isinstance(self.jsonConfigFileRenamed, FileManipulationEvent)
        assert isinstance(self.jsonConfigFileRenamed, FileOperationEvent)
        assert isinstance(self.jsonConfigFileRenamed, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileRenamed, ClassEvent)
        assert isinstance(self.jsonConfigFileRenamed, Event)
        assert isinstance(self.jsonConfigFileRenamed, MainClass)
        assert isinstance(self.jsonConfigFileRenamed, Exception)

        assert self.jsonConfigFileRenamed.id == 1
        assert self.jsonConfigFileRenamed.targetFilePath == "data/report.json"
        assert self.jsonConfigFileRenamed.fileAction == "rename"
        assert self.jsonConfigFileRenamed.destinationPath == "data/archive/report.json"
        assert self.jsonConfigFileRenamed.targetFileSize == 100
        assert self.jsonConfigFileRenamed.targetFileName == "report.json"
        assert self.jsonConfigFileRenamed.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileRenamed.targetId == 42
        assert self.jsonConfigFileRenamed.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileRenamed.eventType == "jsonConfigFileManipulationEvent"
        assert self.jsonConfigFileRenamed.event == "json config file renamed"
        assert self.jsonConfigFileRenamed.classType == "JsonConfigFileRenamed"
        assert self.jsonConfigFileRenamed.className == "JsonConfigFileRenamed"
        assert self.jsonConfigFileRenamed.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileRenamed(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "rename"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileManipulationEvent"
        assert defaultEvt.event == "json config file renamed"
        assert defaultEvt.classType == "JsonConfigFileRenamed"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileRenamed):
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
            JsonConfigFileRenamed(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileRenamed(fileAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileRenamed(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileRenamed(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileRenamed.to_dict()
        createdEvent = JsonConfigFileRenamed.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileRenamed)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "rename"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileRenamed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileRenamed.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileRenamed.to_json()
        createdEvent = JsonConfigFileRenamed.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileRenamed)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "rename"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileRenamed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileRenamed.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileRenamed.to_bytes()
        createdEvent = JsonConfigFileRenamed.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileRenamed)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "rename"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileRenamed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileRenamed.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileRenamed.set_target_from_file, self.jsonConfigFileRenamed.set_target_from_instance):
            self.jsonConfigFileRenamed.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileRenamed.targetId == 55
            assert self.jsonConfigFileRenamed.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileRenamed.targetClassName == "CustomFile"
            assert self.jsonConfigFileRenamed.targetClassId == 12
            assert self.jsonConfigFileRenamed.targetClassCode == 0x120
            assert self.jsonConfigFileRenamed.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileRenamed.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileRenamed.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileRenamed.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonConfigFileRenamed.lock()
        assert self.jsonConfigFileRenamed.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileRenamed.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileRenamed.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileRenamed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileRenamed.update({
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
        assert self.jsonConfigFileRenamed.targetFileSize == 88
        assert self.jsonConfigFileRenamed.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileRenamed.targetFileName == "updated.json"
        assert self.jsonConfigFileRenamed.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileRenamed.targetId == 43
        assert self.jsonConfigFileRenamed.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileRenamed(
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
            event="json config file renamed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRenamed_identity",
            description="instance of json config file renamed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRenamed_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file renamed event_identity",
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
                JsonConfigFileRenamed.__init_from_dict__(instance.to_dict()),
                JsonConfigFileRenamed.__init_from_json__(instance.to_json()),
                JsonConfigFileRenamed.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileRenamed, FileEvent)
        assert isinstance(self.jsonConfigFileRenamed, FileOperationEvent)
        assert isinstance(self.jsonConfigFileRenamed, FileManipulationEvent)
        assert isinstance(self.jsonConfigFileRenamed, FileRenamed)
        assert isinstance(self.jsonConfigFileRenamed, JsonFileEvent)
        assert isinstance(self.jsonConfigFileRenamed, JsonFileOperationEvent)
        assert isinstance(self.jsonConfigFileRenamed, JsonFileManipulationEvent)
        assert isinstance(self.jsonConfigFileRenamed, JsonFileRenamed)
        assert isinstance(self.jsonConfigFileRenamed, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileRenamed, ConfigFileOperationEvent)
        assert isinstance(self.jsonConfigFileRenamed, ConfigFileManipulationEvent)
        assert isinstance(self.jsonConfigFileRenamed, ConfigFileRenamed)
        assert isinstance(self.jsonConfigFileRenamed, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileRenamed, JsonConfigFileOperationEvent)
        assert isinstance(self.jsonConfigFileRenamed, JsonConfigFileManipulationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileRenamed.set_target_from_file, self.jsonConfigFileRenamed.set_target_from_instance):
            self.jsonConfigFileRenamed.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileRenamed.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileRenamed.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileRenamed.targetJsonIsValid == True
            assert self.jsonConfigFileRenamed.targetJsonRootType == "object"
            assert self.jsonConfigFileRenamed.targetJsonLength == 2

            checksum = self.jsonConfigFileRenamed.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileRenamed.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileRenamed()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileRenamed(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileRenamed(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileRenamed(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileRenamed, attrName, newValue)
            assert getattr(self.jsonConfigFileRenamed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileRenamed, attrName, badValue)

            assert getattr(self.jsonConfigFileRenamed, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileRenamed, attrName)
            assert getattr(self.jsonConfigFileRenamed, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileRenamed, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileRenamed, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileRenamed.check_attributes_conformity() == False
            assert self.jsonConfigFileRenamed.to_dict() == {}
            assert str(self.jsonConfigFileRenamed) == "class not conform"

            setattr(self.jsonConfigFileRenamed, f"_{attrName}", goodValue)
            assert self.jsonConfigFileRenamed.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileRenamed.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileRenamed.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileRenamed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileRenamed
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

        for setTarget in (self.jsonConfigFileRenamed.set_target_from_file, self.jsonConfigFileRenamed.set_target_from_instance):
            self.jsonConfigFileRenamed.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileRenamed.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileRenamed.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileRenamed.targetConfigIsValid == True
            assert self.jsonConfigFileRenamed.targetConfigFormat == "json"
            assert self.jsonConfigFileRenamed.targetConfigIsComplete == True

            checksum = self.jsonConfigFileRenamed.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileRenamed.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileRenamed()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileRenamed(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileRenamed(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileRenamed(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileRenamed, attrName, newValue)
            assert getattr(self.jsonConfigFileRenamed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileRenamed, attrName, badValue)

            assert getattr(self.jsonConfigFileRenamed, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileRenamed, attrName)
            assert getattr(self.jsonConfigFileRenamed, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileRenamed, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileRenamed, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileRenamed.check_attributes_conformity() == False
            assert self.jsonConfigFileRenamed.to_dict() == {}
            assert str(self.jsonConfigFileRenamed) == "class not conform"

            setattr(self.jsonConfigFileRenamed, f"_{attrName}", goodValue)
            assert self.jsonConfigFileRenamed.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileRenamed.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileRenamed.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileRenamed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileRenamed
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileRenamed.to_dict()
        checksum = self.jsonConfigFileRenamed.checksum

        assert self.jsonConfigFileRenamed.update("not_a_dict") == False
        assert self.jsonConfigFileRenamed.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileRenamed.from_dict("not_a_dict") == False
        assert self.jsonConfigFileRenamed.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileRenamed.checksum == checksum

        with mock.patch.object(JsonFileRenamed, "to_dict", return_value=False):
            assert self.jsonConfigFileRenamed.to_dict() == {}
        with mock.patch.object(JsonFileRenamed, "from_dict", return_value=False):
            assert self.jsonConfigFileRenamed.from_dict(data) == False
        with mock.patch.object(JsonFileRenamed, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileRenamed.check_attributes_conformity() == False

        self.jsonConfigFileRenamed.lock()
        assert self.jsonConfigFileRenamed.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileRenamed.from_dict(data) == False