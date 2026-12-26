"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileWriteEvents.jsonConfigFileWriteEvent import *

class Test_jsonConfigFileWriteEvent_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileWriteEvent

            attribute:
                jsonConfigFileWriteEvent: class to test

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
        self.jsonConfigFileWriteEvent = JsonConfigFileWriteEvent(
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
            eventType="jsonConfigFileWriteEvent",
            event="json config file write event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileWriteEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileWriteEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWriteEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileWriteEvent, JsonConfigFileWriteEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, FileOperationEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, ClassEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, Event)
        assert isinstance(self.jsonConfigFileWriteEvent, MainClass)
        assert isinstance(self.jsonConfigFileWriteEvent, Exception)

        assert self.jsonConfigFileWriteEvent.id == 1
        assert self.jsonConfigFileWriteEvent.targetFilePath == "data/report.json"
        assert self.jsonConfigFileWriteEvent.fileAction == "write"
        assert self.jsonConfigFileWriteEvent.targetFileSize == 100
        assert self.jsonConfigFileWriteEvent.targetFileName == "report.json"
        assert self.jsonConfigFileWriteEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileWriteEvent.targetId == 42
        assert self.jsonConfigFileWriteEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileWriteEvent.eventType == "jsonConfigFileWriteEvent"
        assert self.jsonConfigFileWriteEvent.event == "json config file write event"
        assert self.jsonConfigFileWriteEvent.classType == "JsonConfigFileWriteEvent"
        assert self.jsonConfigFileWriteEvent.className == "JsonConfigFileWriteEvent"
        assert self.jsonConfigFileWriteEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileWriteEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileWriteEvent"
        assert defaultEvt.event == "json config file write event"
        assert defaultEvt.classType == "JsonConfigFileWriteEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileWriteEvent):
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
            JsonConfigFileWriteEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileWriteEvent(fileAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileWriteEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileWriteEvent.to_dict()
        createdEvent = JsonConfigFileWriteEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "write"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileWriteEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileWriteEvent.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileWriteEvent.to_json()
        createdEvent = JsonConfigFileWriteEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileWriteEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileWriteEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileWriteEvent.to_bytes()
        createdEvent = JsonConfigFileWriteEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileWriteEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileWriteEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileWriteEvent.set_target_from_file, self.jsonConfigFileWriteEvent.set_target_from_instance):
            self.jsonConfigFileWriteEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileWriteEvent.targetId == 55
            assert self.jsonConfigFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileWriteEvent.targetClassName == "CustomFile"
            assert self.jsonConfigFileWriteEvent.targetClassId == 12
            assert self.jsonConfigFileWriteEvent.targetClassCode == 0x120
            assert self.jsonConfigFileWriteEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileWriteEvent.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileWriteEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonConfigFileWriteEvent.lock()
        assert self.jsonConfigFileWriteEvent.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileWriteEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileWriteEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileWriteEvent.update({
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
        assert self.jsonConfigFileWriteEvent.targetFileSize == 88
        assert self.jsonConfigFileWriteEvent.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileWriteEvent.targetFileName == "updated.json"
        assert self.jsonConfigFileWriteEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileWriteEvent.targetId == 43
        assert self.jsonConfigFileWriteEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileWriteEvent(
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
            eventType="fileWriteEvent_identity",
            event="json config file write event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileWriteEvent_identity",
            description="instance of json config file write event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWriteEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file write event_identity",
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
                JsonConfigFileWriteEvent.__init_from_dict__(instance.to_dict()),
                JsonConfigFileWriteEvent.__init_from_json__(instance.to_json()),
                JsonConfigFileWriteEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileWriteEvent, FileEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, FileOperationEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, FileWriteEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, JsonFileEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, JsonFileOperationEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, JsonFileWriteEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, ConfigFileOperationEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, ConfigFileWriteEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileWriteEvent, JsonConfigFileOperationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileWriteEvent.set_target_from_file, self.jsonConfigFileWriteEvent.set_target_from_instance):
            self.jsonConfigFileWriteEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileWriteEvent.targetJsonIsValid == True
            assert self.jsonConfigFileWriteEvent.targetJsonRootType == "object"
            assert self.jsonConfigFileWriteEvent.targetJsonLength == 2

            checksum = self.jsonConfigFileWriteEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileWriteEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileWriteEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileWriteEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileWriteEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileWriteEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileWriteEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileWriteEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileWriteEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileWriteEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileWriteEvent, attrName)
            assert getattr(self.jsonConfigFileWriteEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileWriteEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileWriteEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileWriteEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileWriteEvent.to_dict() == {}
            assert str(self.jsonConfigFileWriteEvent) == "class not conform"

            setattr(self.jsonConfigFileWriteEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileWriteEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileWriteEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileWriteEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileWriteEvent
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

        for setTarget in (self.jsonConfigFileWriteEvent.set_target_from_file, self.jsonConfigFileWriteEvent.set_target_from_instance):
            self.jsonConfigFileWriteEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileWriteEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileWriteEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileWriteEvent.targetConfigIsValid == True
            assert self.jsonConfigFileWriteEvent.targetConfigFormat == "json"
            assert self.jsonConfigFileWriteEvent.targetConfigIsComplete == True

            checksum = self.jsonConfigFileWriteEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileWriteEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileWriteEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileWriteEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileWriteEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileWriteEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileWriteEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileWriteEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileWriteEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileWriteEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileWriteEvent, attrName)
            assert getattr(self.jsonConfigFileWriteEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileWriteEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileWriteEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileWriteEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileWriteEvent.to_dict() == {}
            assert str(self.jsonConfigFileWriteEvent) == "class not conform"

            setattr(self.jsonConfigFileWriteEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileWriteEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileWriteEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileWriteEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileWriteEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileWriteEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileWriteEvent.to_dict()
        checksum = self.jsonConfigFileWriteEvent.checksum

        assert self.jsonConfigFileWriteEvent.update("not_a_dict") == False
        assert self.jsonConfigFileWriteEvent.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileWriteEvent.from_dict("not_a_dict") == False
        assert self.jsonConfigFileWriteEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileWriteEvent.checksum == checksum

        with mock.patch.object(JsonFileWriteEvent, "to_dict", return_value=False):
            assert self.jsonConfigFileWriteEvent.to_dict() == {}
        with mock.patch.object(JsonFileWriteEvent, "from_dict", return_value=False):
            assert self.jsonConfigFileWriteEvent.from_dict(data) == False
        with mock.patch.object(JsonFileWriteEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileWriteEvent.check_attributes_conformity() == False

        self.jsonConfigFileWriteEvent.lock()
        assert self.jsonConfigFileWriteEvent.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileWriteEvent.from_dict(data) == False