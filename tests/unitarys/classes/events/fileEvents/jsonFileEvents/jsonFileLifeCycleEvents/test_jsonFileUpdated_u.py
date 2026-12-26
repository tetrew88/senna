"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileUpdated import *

class Test_jsonFileUpdated_u(unittest.TestCase):
    """
        testing class of the JsonFileUpdated

            attribute:
                jsonFileUpdated: class to test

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
        self.jsonFileUpdated = JsonFileUpdated(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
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
            eventType="jsonFileLifeCycleEvent",
            event="json file updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileUpdated",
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
        assert isinstance(self.jsonFileUpdated, JsonFileUpdated)
        assert isinstance(self.jsonFileUpdated, FileLifeCycleEvent)
        assert isinstance(self.jsonFileUpdated, ClassLifeCycleEvent)
        assert isinstance(self.jsonFileUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileUpdated, ClassEvent)
        assert isinstance(self.jsonFileUpdated, Event)
        assert isinstance(self.jsonFileUpdated, MainClass)
        assert isinstance(self.jsonFileUpdated, Exception)

        assert self.jsonFileUpdated.id == 1
        assert self.jsonFileUpdated.targetFilePath == "data/report.json"
        assert self.jsonFileUpdated.targetFileName == "report.json"
        assert self.jsonFileUpdated.targetFileSize == 100
        assert self.jsonFileUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileUpdated.targetId == 42
        assert self.jsonFileUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileUpdated.targetClassName == "TestTargetFile"
        assert self.jsonFileUpdated.targetClassId == 10
        assert self.jsonFileUpdated.targetClassCode == 0x100
        assert self.jsonFileUpdated.eventType == "jsonFileLifeCycleEvent"
        assert self.jsonFileUpdated.event == "json file updated"
        assert self.jsonFileUpdated.classType == "JsonFileUpdated"
        assert self.jsonFileUpdated.className == "JsonFileUpdated"
        assert self.jsonFileUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileUpdated = JsonFileUpdated(readOnly=False)
        assert defaultFileUpdated.id == 0
        assert defaultFileUpdated.targetId == 0
        assert defaultFileUpdated.targetClassUuid == ""
        assert defaultFileUpdated.eventType == "jsonFileLifeCycleEvent"
        assert defaultFileUpdated.event == "json file updated"
        assert defaultFileUpdated.classType == "JsonFileUpdated"
        assert defaultFileUpdated.className == "JsonFileUpdated"
        assert defaultFileUpdated.isConform == True

        with self.assertRaises(JsonFileUpdated):
            raise defaultFileUpdated
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileUpdated
        with self.assertRaises(JsonFileEvent):
            raise defaultFileUpdated
        with self.assertRaises(ClassEvent):
            raise defaultFileUpdated
        with self.assertRaises(Event):
            raise defaultFileUpdated

        with self.assertRaises(TypeError):
            JsonFileUpdated(id="bad_int")
        with self.assertRaises(TypeError):
            JsonFileUpdated(targetId="bad_int")
        with self.assertRaises(TypeError):
            JsonFileUpdated(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileUpdated.to_dict()
        createdEvent = JsonFileUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "jsonFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileUpdated.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileUpdated.to_json()
        createdEvent = JsonFileUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonFileUpdated.id
        assert createdEvent.targetId == self.jsonFileUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileUpdated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileUpdated.to_bytes()
        createdEvent = JsonFileUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.jsonFileUpdated.id
        assert createdEvent.targetId == self.jsonFileUpdated.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileUpdated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonFileUpdated.set_target_from_file, self.jsonFileUpdated.set_target_from_instance):
            self.jsonFileUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileUpdated.targetId == 55
            assert self.jsonFileUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileUpdated.targetClassName == "CustomFile"
            assert self.jsonFileUpdated.targetClassId == 12
            assert self.jsonFileUpdated.targetClassCode == 0x120
            assert self.jsonFileUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileUpdated.targetFileName == sourceFile.fileName
            assert self.jsonFileUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonFileUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileUpdated.targetId == 55
            assert self.jsonFileUpdated.targetFileSize == sourceFile.fileSize

        self.jsonFileUpdated.lock()
        assert self.jsonFileUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonFileUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileUpdated.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonFileUpdated.targetFilePath == "data/updated.json"
        assert self.jsonFileUpdated.targetFileName == "updated.json"
        assert self.jsonFileUpdated.targetFileSize == 88
        assert self.jsonFileUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileUpdated.targetId == 43
        assert self.jsonFileUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileUpdated(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json file updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUpdated_identity",
            description="instance of json file updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file updated event_identity",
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
                JsonFileUpdated.__init_from_dict__(instance.to_dict()),
                JsonFileUpdated.__init_from_json__(instance.to_json()),
                JsonFileUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileUpdated, FileEvent)
        assert isinstance(self.jsonFileUpdated, FileLifeCycleEvent)
        assert isinstance(self.jsonFileUpdated, FileUpdated)
        assert isinstance(self.jsonFileUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileUpdated, JsonFileLifeCycleEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileUpdated.set_target_from_file, self.jsonFileUpdated.set_target_from_instance):
            self.jsonFileUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileUpdated.targetJsonIsValid == True
            assert self.jsonFileUpdated.targetJsonRootType == "object"
            assert self.jsonFileUpdated.targetJsonLength == 2

            checksum = self.jsonFileUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileUpdated, attrName, newValue)
            assert getattr(self.jsonFileUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileUpdated, attrName, badValue)

            assert getattr(self.jsonFileUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileUpdated, attrName)
            assert getattr(self.jsonFileUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonFileUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonFileUpdated.check_attributes_conformity() == False
            assert self.jsonFileUpdated.to_dict() == {}
            assert str(self.jsonFileUpdated) == "class not conform"

            setattr(self.jsonFileUpdated, f"_{attrName}", goodValue)
            assert self.jsonFileUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileUpdated
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileUpdated.to_dict()
        checksum = self.jsonFileUpdated.checksum

        assert self.jsonFileUpdated.update("not_a_dict") == False
        assert self.jsonFileUpdated.update({"unknownKey": 1}) == False
        assert self.jsonFileUpdated.from_dict("not_a_dict") == False
        assert self.jsonFileUpdated.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileUpdated.checksum == checksum

        with mock.patch.object(FileUpdated, "to_dict", return_value=False):
            assert self.jsonFileUpdated.to_dict() == {}
        with mock.patch.object(FileUpdated, "from_dict", return_value=False):
            assert self.jsonFileUpdated.from_dict(data) == False
        with mock.patch.object(FileUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonFileUpdated.check_attributes_conformity() == False

        self.jsonFileUpdated.lock()
        assert self.jsonFileUpdated.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileUpdated.from_dict(data) == False
