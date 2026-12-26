"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileLifeCycleEvent import *

class Test_jsonConfigFileLifeCycleEvent_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileLifeCycleEvent

            attribute:
                jsonConfigFileLifeCycleEvent: class to test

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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonConfigFileLifeCycleEvent = JsonConfigFileLifeCycleEvent(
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
            event="json config file life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileLifeCycleEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileLifeCycleEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLifeCycleEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileLifeCycleEvent, JsonConfigFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileLifeCycleEvent, ClassLifeCycleEvent)
        assert isinstance(self.jsonConfigFileLifeCycleEvent, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileLifeCycleEvent, ClassEvent)
        assert isinstance(self.jsonConfigFileLifeCycleEvent, Event)
        assert isinstance(self.jsonConfigFileLifeCycleEvent, MainClass)
        assert isinstance(self.jsonConfigFileLifeCycleEvent, Exception)

        assert self.jsonConfigFileLifeCycleEvent.id == 1
        assert self.jsonConfigFileLifeCycleEvent.targetFilePath == "data/report.json"
        assert self.jsonConfigFileLifeCycleEvent.targetFileName == "report.json"
        assert self.jsonConfigFileLifeCycleEvent.targetFileSize == 100
        assert self.jsonConfigFileLifeCycleEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileLifeCycleEvent.targetId == 42
        assert self.jsonConfigFileLifeCycleEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileLifeCycleEvent.targetClassName == "TestTargetFile"
        assert self.jsonConfigFileLifeCycleEvent.targetClassId == 10
        assert self.jsonConfigFileLifeCycleEvent.targetClassCode == 0x100
        assert self.jsonConfigFileLifeCycleEvent.eventType == "jsonConfigFileLifeCycleEvent"
        assert self.jsonConfigFileLifeCycleEvent.event == "json config file life cycle event"
        assert self.jsonConfigFileLifeCycleEvent.classType == "JsonConfigFileLifeCycleEvent"
        assert self.jsonConfigFileLifeCycleEvent.className == "JsonConfigFileLifeCycleEvent"
        assert self.jsonConfigFileLifeCycleEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonConfigFileLifeCycleEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.targetClassUuid == ""
        assert defaultEvent.eventType == "jsonConfigFileLifeCycleEvent"
        assert defaultEvent.event == "json config file life cycle event"
        assert defaultEvent.classType == "JsonConfigFileLifeCycleEvent"
        assert defaultEvent.className == "JsonConfigFileLifeCycleEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonConfigFileLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent(id="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileLifeCycleEvent.to_dict()
        createdEvent = JsonConfigFileLifeCycleEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileLifeCycleEvent)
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
            JsonConfigFileLifeCycleEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileLifeCycleEvent.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileLifeCycleEvent.to_json()
        createdEvent = JsonConfigFileLifeCycleEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.jsonConfigFileLifeCycleEvent.id
        assert createdEvent.targetId == self.jsonConfigFileLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileLifeCycleEvent.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileLifeCycleEvent.to_bytes()
        createdEvent = JsonConfigFileLifeCycleEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.jsonConfigFileLifeCycleEvent.id
        assert createdEvent.targetId == self.jsonConfigFileLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileLifeCycleEvent.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileLifeCycleEvent.set_target_from_file, self.jsonConfigFileLifeCycleEvent.set_target_from_instance):
            self.jsonConfigFileLifeCycleEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileLifeCycleEvent.targetId == 55
            assert self.jsonConfigFileLifeCycleEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileLifeCycleEvent.targetClassName == "CustomFile"
            assert self.jsonConfigFileLifeCycleEvent.targetClassId == 12
            assert self.jsonConfigFileLifeCycleEvent.targetClassCode == 0x120
            assert self.jsonConfigFileLifeCycleEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileLifeCycleEvent.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileLifeCycleEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileLifeCycleEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileLifeCycleEvent.targetId == 55
            assert self.jsonConfigFileLifeCycleEvent.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileLifeCycleEvent.lock()
        assert self.jsonConfigFileLifeCycleEvent.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileLifeCycleEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileLifeCycleEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileLifeCycleEvent.update({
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
        assert self.jsonConfigFileLifeCycleEvent.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileLifeCycleEvent.targetFileName == "updated.json"
        assert self.jsonConfigFileLifeCycleEvent.targetFileSize == 88
        assert self.jsonConfigFileLifeCycleEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileLifeCycleEvent.targetId == 43
        assert self.jsonConfigFileLifeCycleEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonConfigFileLifeCycleEvent, attrName, new=badValue):
                assert self.jsonConfigFileLifeCycleEvent.check_attributes_conformity() == False
                assert self.jsonConfigFileLifeCycleEvent.to_dict() == {}
                assert str(self.jsonConfigFileLifeCycleEvent) == "class not conform"

        with patch.object(ClassLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileLifeCycleEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonConfigFileLifeCycleEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileLifeCycleEvent(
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
            event="json config file life cycle event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLifeCycleEvent_identity",
            description="instance of json config file life cycle event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLifeCycleEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file life cycle event_identity",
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
                JsonConfigFileLifeCycleEvent.__init_from_dict__(instance.to_dict()),
                JsonConfigFileLifeCycleEvent.__init_from_json__(instance.to_json()),
                JsonConfigFileLifeCycleEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileLifeCycleEvent, FileEvent)
        assert isinstance(self.jsonConfigFileLifeCycleEvent, FileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileLifeCycleEvent, JsonFileEvent)
        assert isinstance(self.jsonConfigFileLifeCycleEvent, JsonFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileLifeCycleEvent, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileLifeCycleEvent, ConfigFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileLifeCycleEvent, JsonConfigFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileLifeCycleEvent.set_target_from_file, self.jsonConfigFileLifeCycleEvent.set_target_from_instance):
            self.jsonConfigFileLifeCycleEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileLifeCycleEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileLifeCycleEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileLifeCycleEvent.targetJsonIsValid == True
            assert self.jsonConfigFileLifeCycleEvent.targetJsonRootType == "object"
            assert self.jsonConfigFileLifeCycleEvent.targetJsonLength == 2

            checksum = self.jsonConfigFileLifeCycleEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileLifeCycleEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileLifeCycleEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileLifeCycleEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileLifeCycleEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileLifeCycleEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileLifeCycleEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileLifeCycleEvent, attrName)
            assert getattr(self.jsonConfigFileLifeCycleEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileLifeCycleEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileLifeCycleEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileLifeCycleEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileLifeCycleEvent.to_dict() == {}
            assert str(self.jsonConfigFileLifeCycleEvent) == "class not conform"

            setattr(self.jsonConfigFileLifeCycleEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileLifeCycleEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileLifeCycleEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileLifeCycleEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileLifeCycleEvent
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

        for setTarget in (self.jsonConfigFileLifeCycleEvent.set_target_from_file, self.jsonConfigFileLifeCycleEvent.set_target_from_instance):
            self.jsonConfigFileLifeCycleEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileLifeCycleEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileLifeCycleEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileLifeCycleEvent.targetConfigIsValid == True
            assert self.jsonConfigFileLifeCycleEvent.targetConfigFormat == "json"
            assert self.jsonConfigFileLifeCycleEvent.targetConfigIsComplete == True

            checksum = self.jsonConfigFileLifeCycleEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileLifeCycleEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileLifeCycleEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileLifeCycleEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileLifeCycleEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileLifeCycleEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileLifeCycleEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileLifeCycleEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileLifeCycleEvent, attrName)
            assert getattr(self.jsonConfigFileLifeCycleEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileLifeCycleEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileLifeCycleEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileLifeCycleEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileLifeCycleEvent.to_dict() == {}
            assert str(self.jsonConfigFileLifeCycleEvent) == "class not conform"

            setattr(self.jsonConfigFileLifeCycleEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileLifeCycleEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileLifeCycleEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileLifeCycleEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileLifeCycleEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileLifeCycleEvent.to_dict()
        checksum = self.jsonConfigFileLifeCycleEvent.checksum

        assert self.jsonConfigFileLifeCycleEvent.update("not_a_dict") == False
        assert self.jsonConfigFileLifeCycleEvent.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileLifeCycleEvent.from_dict("not_a_dict") == False
        assert self.jsonConfigFileLifeCycleEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileLifeCycleEvent.checksum == checksum

        with mock.patch.object(JsonFileLifeCycleEvent, "to_dict", return_value=False):
            assert self.jsonConfigFileLifeCycleEvent.to_dict() == {}
        with mock.patch.object(JsonFileLifeCycleEvent, "from_dict", return_value=False):
            assert self.jsonConfigFileLifeCycleEvent.from_dict(data) == False
        with mock.patch.object(JsonFileLifeCycleEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileLifeCycleEvent.check_attributes_conformity() == False

        self.jsonConfigFileLifeCycleEvent.lock()
        assert self.jsonConfigFileLifeCycleEvent.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileLifeCycleEvent.from_dict(data) == False