"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagAdded import *

class Test_jsonFileTagAdded_u(unittest.TestCase):
    """
        testing class of the JsonFileTagAdded

            attribute:
                jsonFileTagAdded: class to test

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
        self.jsonFileTagAdded = JsonFileTagAdded(
            id=1,
            targetTag="production_ready",
            tagAction="added",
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
            eventType="jsonFileTagAdded",
            event="json file tag added",
            subEvent="tagAdded",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileTagAdded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileTagAdded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagAddedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileTagAdded, JsonFileTagAdded)
        assert isinstance(self.jsonFileTagAdded, FileTagsEvent)
        assert isinstance(self.jsonFileTagAdded, ClassTagsEvent)
        assert isinstance(self.jsonFileTagAdded, JsonFileEvent)
        assert isinstance(self.jsonFileTagAdded, ClassEvent)
        assert isinstance(self.jsonFileTagAdded, Event)
        assert isinstance(self.jsonFileTagAdded, MainClass)
        assert isinstance(self.jsonFileTagAdded, Exception)

        assert self.jsonFileTagAdded.id == 1
        assert self.jsonFileTagAdded.targetTag == "production_ready"
        assert self.jsonFileTagAdded.tagAction == "added"
        assert self.jsonFileTagAdded.targetFilePath == "data/report.json"
        assert self.jsonFileTagAdded.targetFileName == "report.json"
        assert self.jsonFileTagAdded.targetFileSize == 100
        assert self.jsonFileTagAdded.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileTagAdded.targetId == 42
        assert self.jsonFileTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileTagAdded.targetClassName == "TestTargetFile"
        assert self.jsonFileTagAdded.targetClassId == 10
        assert self.jsonFileTagAdded.targetClassCode == 0x100
        assert self.jsonFileTagAdded.eventType == "jsonFileTagAdded"
        assert self.jsonFileTagAdded.event == "json file tag added"
        assert self.jsonFileTagAdded.classType == "JsonFileTagAdded"
        assert self.jsonFileTagAdded.className == "JsonFileTagAdded"
        assert self.jsonFileTagAdded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagAdded = JsonFileTagAdded(readOnly=False)
        assert defaultFileTagAdded.id == 0
        assert defaultFileTagAdded.targetTag == ""
        assert defaultFileTagAdded.tagAction == "added"
        assert defaultFileTagAdded.targetId == 0
        assert defaultFileTagAdded.targetClassUuid == ""
        assert defaultFileTagAdded.eventType == "jsonFileTagsEvent"
        assert defaultFileTagAdded.event == "json file tag added"
        assert defaultFileTagAdded.classType == "JsonFileTagAdded"
        assert defaultFileTagAdded.className == "JsonFileTagAdded"
        assert defaultFileTagAdded.isConform == True

        with self.assertRaises(JsonFileTagAdded):
            raise defaultFileTagAdded

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagAdded

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagAdded
        with self.assertRaises(JsonFileEvent):
            raise defaultFileTagAdded
        with self.assertRaises(ClassEvent):
            raise defaultFileTagAdded

        with self.assertRaises(Event):
            raise defaultFileTagAdded

        with self.assertRaises(TypeError):
            JsonFileTagAdded(targetTag=123)
        with self.assertRaises(TypeError):
            JsonFileTagAdded(tagAction=123)
        with self.assertRaises(TypeError):
            JsonFileTagAdded(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileTagAdded.to_dict()
        createdEvent = JsonFileTagAdded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileTagAdded)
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
        assert createdEvent.eventType == "jsonFileTagAdded"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagAdded.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            JsonFileTagAdded.__init_from_dict__({"targetTag": "production_ready"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileTagAdded.to_json()
        createdEvent = JsonFileTagAdded.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileTagAdded)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.jsonFileTagAdded.id
        assert createdEvent.targetTag == self.jsonFileTagAdded.targetTag
        assert createdEvent.tagAction == self.jsonFileTagAdded.tagAction
        assert createdEvent.targetId == self.jsonFileTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagAdded.__init_from_json__(False)

        with self.assertRaises(KeyError):
            JsonFileTagAdded.__init_from_json__(json.dumps({"targetTag": "production_ready"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileTagAdded.to_bytes()
        createdEvent = JsonFileTagAdded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileTagAdded)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.jsonFileTagAdded.id
        assert createdEvent.targetTag == self.jsonFileTagAdded.targetTag
        assert createdEvent.tagAction == self.jsonFileTagAdded.tagAction
        assert createdEvent.targetId == self.jsonFileTagAdded.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagAdded.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            JsonFileTagAdded.__init_from_bytes__(json.dumps({"targetTag": "production_ready"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileTagAdded.set_target_from_file, self.jsonFileTagAdded.set_target_from_instance):
            self.jsonFileTagAdded.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTagAdded.targetId == 55
            assert self.jsonFileTagAdded.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTagAdded.targetClassName == "CustomFile"
            assert self.jsonFileTagAdded.targetClassId == 12
            assert self.jsonFileTagAdded.targetClassCode == 0x120
            assert self.jsonFileTagAdded.targetFilePath == sourceFile.filePath
            assert self.jsonFileTagAdded.targetFileName == sourceFile.fileName
            assert self.jsonFileTagAdded.targetFileSize == sourceFile.fileSize
            assert self.jsonFileTagAdded.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileTagAdded.targetId == 55
            assert self.jsonFileTagAdded.targetFileSize == sourceFile.fileSize

        self.jsonFileTagAdded.lock()
        assert self.jsonFileTagAdded.set_target_from_file(sourceFile) == False
        assert self.jsonFileTagAdded.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileTagAdded.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileTagAdded.update({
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
        assert self.jsonFileTagAdded.targetFilePath == "data/updated.json"
        assert self.jsonFileTagAdded.targetFileName == "updated.json"
        assert self.jsonFileTagAdded.targetFileSize == 88
        assert self.jsonFileTagAdded.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileTagAdded.targetId == 43
        assert self.jsonFileTagAdded.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileTagAdded(
            targetTag="_identity",
            tagAction="added_identity",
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
            event="json file tag added_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagAdded_identity",
            description="instance of json file tag added event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagAdded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file tag added event_identity",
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
                JsonFileTagAdded.__init_from_dict__(instance.to_dict()),
                JsonFileTagAdded.__init_from_json__(instance.to_json()),
                JsonFileTagAdded.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileTagAdded, FileEvent)
        assert isinstance(self.jsonFileTagAdded, FileTagsEvent)
        assert isinstance(self.jsonFileTagAdded, FileTagAdded)
        assert isinstance(self.jsonFileTagAdded, JsonFileEvent)
        assert isinstance(self.jsonFileTagAdded, JsonFileTagsEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileTagAdded.set_target_from_file, self.jsonFileTagAdded.set_target_from_instance):
            self.jsonFileTagAdded.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTagAdded.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTagAdded.targetFilePath == sourceFile.filePath
            assert self.jsonFileTagAdded.targetJsonIsValid == True
            assert self.jsonFileTagAdded.targetJsonRootType == "object"
            assert self.jsonFileTagAdded.targetJsonLength == 2

            checksum = self.jsonFileTagAdded.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileTagAdded.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileTagAdded()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileTagAdded(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileTagAdded(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileTagAdded(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileTagAdded, attrName, newValue)
            assert getattr(self.jsonFileTagAdded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileTagAdded, attrName, badValue)

            assert getattr(self.jsonFileTagAdded, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileTagAdded, attrName)
            assert getattr(self.jsonFileTagAdded, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileTagAdded, f"_{attrName}", badValue)
            assert getattr(self.jsonFileTagAdded, f"check_{attrName}_conformity")() == False
            assert self.jsonFileTagAdded.check_attributes_conformity() == False
            assert self.jsonFileTagAdded.to_dict() == {}
            assert str(self.jsonFileTagAdded) == "class not conform"

            setattr(self.jsonFileTagAdded, f"_{attrName}", goodValue)
            assert self.jsonFileTagAdded.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileTagAdded.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileTagAdded.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileTagAdded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileTagAdded
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileTagAdded.to_dict()
        checksum = self.jsonFileTagAdded.checksum

        assert self.jsonFileTagAdded.update("not_a_dict") == False
        assert self.jsonFileTagAdded.update({"unknownKey": 1}) == False
        assert self.jsonFileTagAdded.from_dict("not_a_dict") == False
        assert self.jsonFileTagAdded.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileTagAdded.checksum == checksum

        with mock.patch.object(FileTagAdded, "to_dict", return_value=False):
            assert self.jsonFileTagAdded.to_dict() == {}
        with mock.patch.object(FileTagAdded, "from_dict", return_value=False):
            assert self.jsonFileTagAdded.from_dict(data) == False
        with mock.patch.object(FileTagAdded, "check_attributes_conformity", return_value=False):
            assert self.jsonFileTagAdded.check_attributes_conformity() == False

        self.jsonFileTagAdded.lock()
        assert self.jsonFileTagAdded.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileTagAdded.from_dict(data) == False
