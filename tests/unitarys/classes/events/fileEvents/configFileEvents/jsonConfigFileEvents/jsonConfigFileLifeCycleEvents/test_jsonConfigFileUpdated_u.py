"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileUpdated import *

class Test_jsonConfigFileUpdated_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileUpdated

            attribute:
                jsonConfigFileUpdated: class to test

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
        self.jsonConfigFileUpdated = JsonConfigFileUpdated(
            id=1,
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
            eventType="jsonConfigFileLifeCycleEvent",
            event="json config file updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileUpdated, JsonConfigFileUpdated)
        assert isinstance(self.jsonConfigFileUpdated, FileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileUpdated, ClassLifeCycleEvent)
        assert isinstance(self.jsonConfigFileUpdated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileUpdated, ClassEvent)
        assert isinstance(self.jsonConfigFileUpdated, Event)
        assert isinstance(self.jsonConfigFileUpdated, MainClass)
        assert isinstance(self.jsonConfigFileUpdated, Exception)

        assert self.jsonConfigFileUpdated.id == 1
        assert self.jsonConfigFileUpdated.targetFilePath == "data/report.json"
        assert self.jsonConfigFileUpdated.targetFileName == "report.json"
        assert self.jsonConfigFileUpdated.targetFileSize == 100
        assert self.jsonConfigFileUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileUpdated.targetId == 42
        assert self.jsonConfigFileUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileUpdated.targetClassName == "TestTargetFile"
        assert self.jsonConfigFileUpdated.targetClassId == 10
        assert self.jsonConfigFileUpdated.targetClassCode == 0x100
        assert self.jsonConfigFileUpdated.eventType == "jsonConfigFileLifeCycleEvent"
        assert self.jsonConfigFileUpdated.event == "json config file updated"
        assert self.jsonConfigFileUpdated.classType == "JsonConfigFileUpdated"
        assert self.jsonConfigFileUpdated.className == "JsonConfigFileUpdated"
        assert self.jsonConfigFileUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileUpdated = JsonConfigFileUpdated(readOnly=False)
        assert defaultFileUpdated.id == 0
        assert defaultFileUpdated.targetId == 0
        assert defaultFileUpdated.targetClassUuid == ""
        assert defaultFileUpdated.eventType == "jsonConfigFileLifeCycleEvent"
        assert defaultFileUpdated.event == "json config file updated"
        assert defaultFileUpdated.classType == "JsonConfigFileUpdated"
        assert defaultFileUpdated.className == "JsonConfigFileUpdated"
        assert defaultFileUpdated.isConform == True

        with self.assertRaises(JsonConfigFileUpdated):
            raise defaultFileUpdated
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileUpdated
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultFileUpdated
        with self.assertRaises(ClassEvent):
            raise defaultFileUpdated
        with self.assertRaises(Event):
            raise defaultFileUpdated

        with self.assertRaises(TypeError):
            JsonConfigFileUpdated(id="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileUpdated(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileUpdated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileUpdated.to_dict()
        createdEvent = JsonConfigFileUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "jsonConfigFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileUpdated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileUpdated.to_json()
        createdEvent = JsonConfigFileUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonConfigFileUpdated.id
        assert createdEvent.targetId == self.jsonConfigFileUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileUpdated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileUpdated.to_bytes()
        createdEvent = JsonConfigFileUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonConfigFileUpdated.id
        assert createdEvent.targetId == self.jsonConfigFileUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileUpdated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileUpdated.set_target_from_file, self.jsonConfigFileUpdated.set_target_from_instance):
            self.jsonConfigFileUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileUpdated.targetId == 55
            assert self.jsonConfigFileUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileUpdated.targetClassName == "CustomFile"
            assert self.jsonConfigFileUpdated.targetClassId == 12
            assert self.jsonConfigFileUpdated.targetClassCode == 0x120
            assert self.jsonConfigFileUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileUpdated.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileUpdated.targetId == 55
            assert self.jsonConfigFileUpdated.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileUpdated.lock()
        assert self.jsonConfigFileUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileUpdated.update({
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
        assert self.jsonConfigFileUpdated.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileUpdated.targetFileName == "updated.json"
        assert self.jsonConfigFileUpdated.targetFileSize == 88
        assert self.jsonConfigFileUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileUpdated.targetId == 43
        assert self.jsonConfigFileUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileUpdated(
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
            eventType="fileLifeCycleEvent_identity",
            event="json config file updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUpdated_identity",
            description="instance of json config file updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file updated event_identity",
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
                JsonConfigFileUpdated.__init_from_dict__(instance.to_dict()),
                JsonConfigFileUpdated.__init_from_json__(instance.to_json()),
                JsonConfigFileUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileUpdated, FileEvent)
        assert isinstance(self.jsonConfigFileUpdated, FileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileUpdated, FileUpdated)
        assert isinstance(self.jsonConfigFileUpdated, JsonFileEvent)
        assert isinstance(self.jsonConfigFileUpdated, JsonFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileUpdated, JsonFileUpdated)
        assert isinstance(self.jsonConfigFileUpdated, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileUpdated, ConfigFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileUpdated, ConfigFileUpdated)
        assert isinstance(self.jsonConfigFileUpdated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileUpdated, JsonConfigFileLifeCycleEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileUpdated.set_target_from_file, self.jsonConfigFileUpdated.set_target_from_instance):
            self.jsonConfigFileUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileUpdated.targetJsonIsValid == True
            assert self.jsonConfigFileUpdated.targetJsonRootType == "object"
            assert self.jsonConfigFileUpdated.targetJsonLength == 2

            checksum = self.jsonConfigFileUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileUpdated, attrName, newValue)
            assert getattr(self.jsonConfigFileUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileUpdated, attrName, badValue)

            assert getattr(self.jsonConfigFileUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileUpdated, attrName)
            assert getattr(self.jsonConfigFileUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileUpdated.check_attributes_conformity() == False
            assert self.jsonConfigFileUpdated.to_dict() == {}
            assert str(self.jsonConfigFileUpdated) == "class not conform"

            setattr(self.jsonConfigFileUpdated, f"_{attrName}", goodValue)
            assert self.jsonConfigFileUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileUpdated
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

        for setTarget in (self.jsonConfigFileUpdated.set_target_from_file, self.jsonConfigFileUpdated.set_target_from_instance):
            self.jsonConfigFileUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileUpdated.targetConfigIsValid == True
            assert self.jsonConfigFileUpdated.targetConfigFormat == "json"
            assert self.jsonConfigFileUpdated.targetConfigIsComplete == True

            checksum = self.jsonConfigFileUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileUpdated, attrName, newValue)
            assert getattr(self.jsonConfigFileUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileUpdated, attrName, badValue)

            assert getattr(self.jsonConfigFileUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileUpdated, attrName)
            assert getattr(self.jsonConfigFileUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileUpdated.check_attributes_conformity() == False
            assert self.jsonConfigFileUpdated.to_dict() == {}
            assert str(self.jsonConfigFileUpdated) == "class not conform"

            setattr(self.jsonConfigFileUpdated, f"_{attrName}", goodValue)
            assert self.jsonConfigFileUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileUpdated.to_dict()
        checksum = self.jsonConfigFileUpdated.checksum

        assert self.jsonConfigFileUpdated.update("not_a_dict") == False
        assert self.jsonConfigFileUpdated.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileUpdated.from_dict("not_a_dict") == False
        assert self.jsonConfigFileUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileUpdated.checksum == checksum

        with mock.patch.object(JsonFileUpdated, "to_dict", return_value=False):
            assert self.jsonConfigFileUpdated.to_dict() == {}
        with mock.patch.object(JsonFileUpdated, "from_dict", return_value=False):
            assert self.jsonConfigFileUpdated.from_dict(data) == False
        with mock.patch.object(JsonFileUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileUpdated.check_attributes_conformity() == False

        self.jsonConfigFileUpdated.lock()
        assert self.jsonConfigFileUpdated.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileUpdated.from_dict(data) == False