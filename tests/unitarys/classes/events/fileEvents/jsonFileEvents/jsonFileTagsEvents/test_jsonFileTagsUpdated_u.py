"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagsUpdated import *

class Test_jsonFileTagsUpdated_u(unittest.TestCase):
    """
        testing class of the JsonFileTagsUpdated

            attribute:
                jsonFileTagsUpdated: class to test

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
        self.jsonFileTagsUpdated = JsonFileTagsUpdated(
            id=1,
            tagAction="updated",
            targetTag="production",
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
            eventType="jsonFileTagsEvent",
            event="json file tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileTagsUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileTagsUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagsUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileTagsUpdated, JsonFileTagsUpdated)
        assert isinstance(self.jsonFileTagsUpdated, FileTagsEvent)
        assert isinstance(self.jsonFileTagsUpdated, ClassTagsEvent)
        assert isinstance(self.jsonFileTagsUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileTagsUpdated, ClassEvent)
        assert isinstance(self.jsonFileTagsUpdated, Event)
        assert isinstance(self.jsonFileTagsUpdated, MainClass)
        assert isinstance(self.jsonFileTagsUpdated, Exception)

        assert self.jsonFileTagsUpdated.id == 1
        assert self.jsonFileTagsUpdated.tagAction == "updated"
        assert self.jsonFileTagsUpdated.targetTag == "production"
        assert self.jsonFileTagsUpdated.targetFilePath == "data/report.json"
        assert self.jsonFileTagsUpdated.targetFileName == "report.json"
        assert self.jsonFileTagsUpdated.targetFileSize == 100
        assert self.jsonFileTagsUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileTagsUpdated.targetId == 42
        assert self.jsonFileTagsUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileTagsUpdated.eventType == "jsonFileTagsEvent"
        assert self.jsonFileTagsUpdated.event == "json file tags updated"
        assert self.jsonFileTagsUpdated.classType == "JsonFileTagsUpdated"
        assert self.jsonFileTagsUpdated.className == "JsonFileTagsUpdated"
        assert self.jsonFileTagsUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileTagsUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.tagAction == "updated"
        assert defaultEvt.targetTag == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileTagsEvent"
        assert defaultEvt.event == "json file tags updated"
        assert defaultEvt.classType == "JsonFileTagsUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileTagsUpdated):
            raise defaultEvt
        with self.assertRaises(FileTagsEvent):
            raise defaultEvt
        with self.assertRaises(ClassTagsEvent):
            raise defaultEvt
        with self.assertRaises(JsonFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonFileTagsUpdated(tagAction=123)
        with self.assertRaises(TypeError):
            JsonFileTagsUpdated(targetTag=123)
        with self.assertRaises(TypeError):
            JsonFileTagsUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileTagsUpdated.to_dict()
        createdEvent = JsonFileTagsUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileTagsUpdated)
        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagsUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileTagsUpdated.__init_from_dict__({"tagAction": "updated"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileTagsUpdated.to_json()
        createdEvent = JsonFileTagsUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileTagsUpdated)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagsUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileTagsUpdated.__init_from_json__(json.dumps({"tagAction": "updated"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileTagsUpdated.to_bytes()
        createdEvent = JsonFileTagsUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileTagsUpdated)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTagsUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileTagsUpdated.__init_from_bytes__(json.dumps({"tagAction": "updated"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileTagsUpdated.set_target_from_file, self.jsonFileTagsUpdated.set_target_from_instance):
            self.jsonFileTagsUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTagsUpdated.targetId == 55
            assert self.jsonFileTagsUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTagsUpdated.targetClassName == "CustomFile"
            assert self.jsonFileTagsUpdated.targetClassId == 12
            assert self.jsonFileTagsUpdated.targetClassCode == 0x120
            assert self.jsonFileTagsUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileTagsUpdated.targetFileName == sourceFile.fileName
            assert self.jsonFileTagsUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonFileTagsUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileTagsUpdated.targetId == 55
            assert self.jsonFileTagsUpdated.targetFileSize == sourceFile.fileSize

        self.jsonFileTagsUpdated.lock()
        assert self.jsonFileTagsUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonFileTagsUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileTagsUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileTagsUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileTagsUpdated.update({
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
        assert self.jsonFileTagsUpdated.targetFilePath == "data/updated.json"
        assert self.jsonFileTagsUpdated.targetFileName == "updated.json"
        assert self.jsonFileTagsUpdated.targetFileSize == 88
        assert self.jsonFileTagsUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileTagsUpdated.targetId == 43
        assert self.jsonFileTagsUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileTagsUpdated(
            targetTag="_identity",
            tagAction="updated_identity",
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
            event="json file tags updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsUpdated_identity",
            description="instance of json file tags updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file tags updated event_identity",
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
                JsonFileTagsUpdated.__init_from_dict__(instance.to_dict()),
                JsonFileTagsUpdated.__init_from_json__(instance.to_json()),
                JsonFileTagsUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileTagsUpdated, FileEvent)
        assert isinstance(self.jsonFileTagsUpdated, FileTagsEvent)
        assert isinstance(self.jsonFileTagsUpdated, FileTagsUpdated)
        assert isinstance(self.jsonFileTagsUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileTagsUpdated, JsonFileTagsEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileTagsUpdated.set_target_from_file, self.jsonFileTagsUpdated.set_target_from_instance):
            self.jsonFileTagsUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTagsUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTagsUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileTagsUpdated.targetJsonIsValid == True
            assert self.jsonFileTagsUpdated.targetJsonRootType == "object"
            assert self.jsonFileTagsUpdated.targetJsonLength == 2

            checksum = self.jsonFileTagsUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileTagsUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileTagsUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileTagsUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileTagsUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileTagsUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileTagsUpdated, attrName, newValue)
            assert getattr(self.jsonFileTagsUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileTagsUpdated, attrName, badValue)

            assert getattr(self.jsonFileTagsUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileTagsUpdated, attrName)
            assert getattr(self.jsonFileTagsUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileTagsUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonFileTagsUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonFileTagsUpdated.check_attributes_conformity() == False
            assert self.jsonFileTagsUpdated.to_dict() == {}
            assert str(self.jsonFileTagsUpdated) == "class not conform"

            setattr(self.jsonFileTagsUpdated, f"_{attrName}", goodValue)
            assert self.jsonFileTagsUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileTagsUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileTagsUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileTagsUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileTagsUpdated
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileTagsUpdated.to_dict()
        checksum = self.jsonFileTagsUpdated.checksum

        assert self.jsonFileTagsUpdated.update("not_a_dict") == False
        assert self.jsonFileTagsUpdated.update({"unknownKey": 1}) == False
        assert self.jsonFileTagsUpdated.from_dict("not_a_dict") == False
        assert self.jsonFileTagsUpdated.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileTagsUpdated.checksum == checksum

        with mock.patch.object(FileTagsUpdated, "to_dict", return_value=False):
            assert self.jsonFileTagsUpdated.to_dict() == {}
        with mock.patch.object(FileTagsUpdated, "from_dict", return_value=False):
            assert self.jsonFileTagsUpdated.from_dict(data) == False
        with mock.patch.object(FileTagsUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonFileTagsUpdated.check_attributes_conformity() == False

        self.jsonFileTagsUpdated.lock()
        assert self.jsonFileTagsUpdated.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileTagsUpdated.from_dict(data) == False
