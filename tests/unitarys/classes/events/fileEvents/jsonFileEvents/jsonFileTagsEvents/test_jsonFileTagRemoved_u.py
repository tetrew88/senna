"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagRemoved import *

class Test_jsonFileTagRemoved_u(unittest.TestCase):
    """
        testing class of the JsonFileTagRemoved

            attribute:
                jsonFileTagRemoved: class to test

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
        self.jsonFileTagRemoved = JsonFileTagRemoved(
            id=1,
            targetTag="deprecated_tag",
            tagAction="removed",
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
            eventType="jsonFileTagRemoved",
            event="json file tag removed",
            subEvent="tagRemoved",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileTagRemoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagRemovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileTagRemoved, JsonFileTagRemoved)
        assert isinstance(self.jsonFileTagRemoved, FileTagsEvent)
        assert isinstance(self.jsonFileTagRemoved, ClassTagsEvent)
        assert isinstance(self.jsonFileTagRemoved, JsonFileEvent)
        assert isinstance(self.jsonFileTagRemoved, ClassEvent)
        assert isinstance(self.jsonFileTagRemoved, Event)
        assert isinstance(self.jsonFileTagRemoved, MainClass)
        assert isinstance(self.jsonFileTagRemoved, Exception)

        assert self.jsonFileTagRemoved.id == 1
        assert self.jsonFileTagRemoved.targetTag == "deprecated_tag"
        assert self.jsonFileTagRemoved.tagAction == "removed"
        assert self.jsonFileTagRemoved.targetFilePath == "data/report.json"
        assert self.jsonFileTagRemoved.targetFileName == "report.json"
        assert self.jsonFileTagRemoved.targetFileSize == 100
        assert self.jsonFileTagRemoved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileTagRemoved.targetId == 42
        assert self.jsonFileTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileTagRemoved.targetClassName == "TestTargetFile"
        assert self.jsonFileTagRemoved.targetClassId == 10
        assert self.jsonFileTagRemoved.targetClassCode == 0x100
        assert self.jsonFileTagRemoved.eventType == "jsonFileTagRemoved"
        assert self.jsonFileTagRemoved.event == "json file tag removed"
        assert self.jsonFileTagRemoved.classType == "JsonFileTagRemoved"
        assert self.jsonFileTagRemoved.className == "JsonFileTagRemoved"
        assert self.jsonFileTagRemoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagRemoved = JsonFileTagRemoved(readOnly=False)
        assert defaultFileTagRemoved.id == 0
        assert defaultFileTagRemoved.targetTag == ""
        assert defaultFileTagRemoved.tagAction == "removed"
        assert defaultFileTagRemoved.targetId == 0
        assert defaultFileTagRemoved.targetClassUuid == ""
        assert defaultFileTagRemoved.eventType == "jsonFileTagsEvent"
        assert defaultFileTagRemoved.event == "json file tag removed"
        assert defaultFileTagRemoved.classType == "JsonFileTagRemoved"
        assert defaultFileTagRemoved.className == "JsonFileTagRemoved"
        assert defaultFileTagRemoved.isConform == True

        with self.assertRaises(JsonFileTagRemoved):
            raise defaultFileTagRemoved

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(JsonFileEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(Event):
            raise defaultFileTagRemoved

        with self.assertRaises(TypeError):
            JsonFileTagRemoved(targetTag=123)
        with self.assertRaises(TypeError):
            JsonFileTagRemoved(tagAction=123)
        with self.assertRaises(TypeError):
            JsonFileTagRemoved(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileTagRemoved.to_dict()
        createdEvent = JsonFileTagRemoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "jsonFileTagRemoved"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagRemoved.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            JsonFileTagRemoved.__init_from_dict__({"targetTag": "deprecated_tag"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileTagRemoved.to_json()
        createdEvent = JsonFileTagRemoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.jsonFileTagRemoved.id
        assert createdEvent.targetTag == self.jsonFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.jsonFileTagRemoved.tagAction
        assert createdEvent.targetId == self.jsonFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagRemoved.__init_from_json__(False)

        with self.assertRaises(KeyError):
            JsonFileTagRemoved.__init_from_json__(json.dumps({"targetTag": "deprecated_tag"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileTagRemoved.to_bytes()
        createdEvent = JsonFileTagRemoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.jsonFileTagRemoved.id
        assert createdEvent.targetTag == self.jsonFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.jsonFileTagRemoved.tagAction
        assert createdEvent.targetId == self.jsonFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagRemoved.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            JsonFileTagRemoved.__init_from_bytes__(json.dumps({"targetTag": "deprecated_tag"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileTagRemoved.set_target_from_file, self.jsonFileTagRemoved.set_target_from_instance):
            self.jsonFileTagRemoved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTagRemoved.targetId == 55
            assert self.jsonFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTagRemoved.targetClassName == "CustomFile"
            assert self.jsonFileTagRemoved.targetClassId == 12
            assert self.jsonFileTagRemoved.targetClassCode == 0x120
            assert self.jsonFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.jsonFileTagRemoved.targetFileName == sourceFile.fileName
            assert self.jsonFileTagRemoved.targetFileSize == sourceFile.fileSize
            assert self.jsonFileTagRemoved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileTagRemoved.targetId == 55
            assert self.jsonFileTagRemoved.targetFileSize == sourceFile.fileSize

        self.jsonFileTagRemoved.lock()
        assert self.jsonFileTagRemoved.set_target_from_file(sourceFile) == False
        assert self.jsonFileTagRemoved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileTagRemoved.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileTagRemoved.update({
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
        assert self.jsonFileTagRemoved.targetFilePath == "data/updated.json"
        assert self.jsonFileTagRemoved.targetFileName == "updated.json"
        assert self.jsonFileTagRemoved.targetFileSize == 88
        assert self.jsonFileTagRemoved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileTagRemoved.targetId == 43
        assert self.jsonFileTagRemoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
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
            eventType="fileTagsEvent_identity",
            event="json file tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagRemoved_identity",
            description="instance of json file tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file tag removed event_identity",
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
                JsonFileTagRemoved.__init_from_dict__(instance.to_dict()),
                JsonFileTagRemoved.__init_from_json__(instance.to_json()),
                JsonFileTagRemoved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileTagRemoved, FileEvent)
        assert isinstance(self.jsonFileTagRemoved, FileTagsEvent)
        assert isinstance(self.jsonFileTagRemoved, FileTagRemoved)
        assert isinstance(self.jsonFileTagRemoved, JsonFileEvent)
        assert isinstance(self.jsonFileTagRemoved, JsonFileTagsEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileTagRemoved.set_target_from_file, self.jsonFileTagRemoved.set_target_from_instance):
            self.jsonFileTagRemoved.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.jsonFileTagRemoved.targetJsonIsValid == True
            assert self.jsonFileTagRemoved.targetJsonRootType == "object"
            assert self.jsonFileTagRemoved.targetJsonLength == 2

            checksum = self.jsonFileTagRemoved.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileTagRemoved.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileTagRemoved()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileTagRemoved(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileTagRemoved(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileTagRemoved(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileTagRemoved, attrName, newValue)
            assert getattr(self.jsonFileTagRemoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileTagRemoved, attrName, badValue)

            assert getattr(self.jsonFileTagRemoved, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileTagRemoved, attrName)
            assert getattr(self.jsonFileTagRemoved, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileTagRemoved, f"_{attrName}", badValue)
            assert getattr(self.jsonFileTagRemoved, f"check_{attrName}_conformity")() == False
            assert self.jsonFileTagRemoved.check_attributes_conformity() == False
            assert self.jsonFileTagRemoved.to_dict() == {}
            assert str(self.jsonFileTagRemoved) == "class not conform"

            setattr(self.jsonFileTagRemoved, f"_{attrName}", goodValue)
            assert self.jsonFileTagRemoved.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileTagRemoved.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileTagRemoved.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileTagRemoved
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileTagRemoved.to_dict()
        checksum = self.jsonFileTagRemoved.checksum

        assert self.jsonFileTagRemoved.update("not_a_dict") == False
        assert self.jsonFileTagRemoved.update({"unknownKey": 1}) == False
        assert self.jsonFileTagRemoved.from_dict("not_a_dict") == False
        assert self.jsonFileTagRemoved.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileTagRemoved.checksum == checksum

        with mock.patch.object(FileTagRemoved, "to_dict", return_value=False):
            assert self.jsonFileTagRemoved.to_dict() == {}
        with mock.patch.object(FileTagRemoved, "from_dict", return_value=False):
            assert self.jsonFileTagRemoved.from_dict(data) == False
        with mock.patch.object(FileTagRemoved, "check_attributes_conformity", return_value=False):
            assert self.jsonFileTagRemoved.check_attributes_conformity() == False

        self.jsonFileTagRemoved.lock()
        assert self.jsonFileTagRemoved.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileTagRemoved.from_dict(data) == False
