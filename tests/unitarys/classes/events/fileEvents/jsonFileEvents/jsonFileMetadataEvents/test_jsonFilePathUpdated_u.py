"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFilePathUpdated import *

class Test_jsonFilePathUpdated_u(unittest.TestCase):
    """
        testing class of the JsonFilePathUpdated

            attribute:
                jsonFilePathUpdated: class to test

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
        self.jsonFilePathUpdated = JsonFilePathUpdated(
            id=1,
            metadataField="filePath",
            modifiedKeys=["filePath"],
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
            eventType="jsonFileMetadataEvent",
            event="json file path updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFilePathUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFilePathUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["filePathUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFilePathUpdated, JsonFilePathUpdated)
        assert isinstance(self.jsonFilePathUpdated, FileMetadataEvent)
        assert isinstance(self.jsonFilePathUpdated, ClassMetadataEvent)
        assert isinstance(self.jsonFilePathUpdated, JsonFileEvent)
        assert isinstance(self.jsonFilePathUpdated, ClassEvent)
        assert isinstance(self.jsonFilePathUpdated, Event)
        assert isinstance(self.jsonFilePathUpdated, MainClass)
        assert isinstance(self.jsonFilePathUpdated, Exception)

        assert self.jsonFilePathUpdated.id == 1
        assert self.jsonFilePathUpdated.metadataField == "filePath"
        assert self.jsonFilePathUpdated.modifiedKeys == ["filePath"]
        assert self.jsonFilePathUpdated.targetFilePath == "data/report.json"
        assert self.jsonFilePathUpdated.targetFileName == "report.json"
        assert self.jsonFilePathUpdated.targetFileSize == 100
        assert self.jsonFilePathUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFilePathUpdated.targetId == 42
        assert self.jsonFilePathUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFilePathUpdated.targetClassName == "TestTargetFile"
        assert self.jsonFilePathUpdated.targetClassId == 10
        assert self.jsonFilePathUpdated.targetClassCode == 0x100
        assert self.jsonFilePathUpdated.eventType == "jsonFileMetadataEvent"
        assert self.jsonFilePathUpdated.event == "json file path updated"
        assert self.jsonFilePathUpdated.classType == "JsonFilePathUpdated"
        assert self.jsonFilePathUpdated.className == "JsonFilePathUpdated"
        assert self.jsonFilePathUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFilePathUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "filePath"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "jsonFileMetadataEvent"
        assert defaultEvt.event == "json file path updated"
        assert defaultEvt.classType == "JsonFilePathUpdated"
        assert defaultEvt.className == "JsonFilePathUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFilePathUpdated):
            raise defaultEvt
        with self.assertRaises(FileMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(JsonFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonFilePathUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            JsonFilePathUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonFilePathUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFilePathUpdated.to_dict()
        createdEvent = JsonFilePathUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFilePathUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "jsonFileMetadataEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFilePathUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFilePathUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFilePathUpdated.to_json()
        createdEvent = JsonFilePathUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFilePathUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.jsonFilePathUpdated.id
        assert createdEvent.metadataField == self.jsonFilePathUpdated.metadataField
        assert createdEvent.modifiedKeys == self.jsonFilePathUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFilePathUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFilePathUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFilePathUpdated.to_bytes()
        createdEvent = JsonFilePathUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFilePathUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.jsonFilePathUpdated.id
        assert createdEvent.metadataField == self.jsonFilePathUpdated.metadataField
        assert createdEvent.modifiedKeys == self.jsonFilePathUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFilePathUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFilePathUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFilePathUpdated.set_target_from_file, self.jsonFilePathUpdated.set_target_from_instance):
            self.jsonFilePathUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFilePathUpdated.targetId == 55
            assert self.jsonFilePathUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFilePathUpdated.targetClassName == "CustomFile"
            assert self.jsonFilePathUpdated.targetClassId == 12
            assert self.jsonFilePathUpdated.targetClassCode == 0x120
            assert self.jsonFilePathUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFilePathUpdated.targetFileName == sourceFile.fileName
            assert self.jsonFilePathUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonFilePathUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFilePathUpdated.targetId == 55
            assert self.jsonFilePathUpdated.targetFileSize == sourceFile.fileSize

        self.jsonFilePathUpdated.lock()
        assert self.jsonFilePathUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonFilePathUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFilePathUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFilePathUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFilePathUpdated.update({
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
        assert self.jsonFilePathUpdated.targetFilePath == "data/updated.json"
        assert self.jsonFilePathUpdated.targetFileName == "updated.json"
        assert self.jsonFilePathUpdated.targetFileSize == 88
        assert self.jsonFilePathUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFilePathUpdated.targetId == 43
        assert self.jsonFilePathUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFilePathUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="filePath_identity",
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
            eventType="fileMetadataEvent_identity",
            event="json file path updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FilePathUpdated_identity",
            description="instance of json file path updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePathUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file path updated event_identity",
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
                JsonFilePathUpdated.__init_from_dict__(instance.to_dict()),
                JsonFilePathUpdated.__init_from_json__(instance.to_json()),
                JsonFilePathUpdated.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonFilePathUpdated, FileEvent)
        assert isinstance(self.jsonFilePathUpdated, FileMetadataEvent)
        assert isinstance(self.jsonFilePathUpdated, FilePathUpdated)
        assert isinstance(self.jsonFilePathUpdated, JsonFileEvent)
        assert isinstance(self.jsonFilePathUpdated, JsonFileMetadataEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFilePathUpdated.set_target_from_file, self.jsonFilePathUpdated.set_target_from_instance):
            self.jsonFilePathUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFilePathUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFilePathUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFilePathUpdated.targetJsonIsValid == True
            assert self.jsonFilePathUpdated.targetJsonRootType == "object"
            assert self.jsonFilePathUpdated.targetJsonLength == 2

            checksum = self.jsonFilePathUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFilePathUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFilePathUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFilePathUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFilePathUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFilePathUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFilePathUpdated, attrName, newValue)
            assert getattr(self.jsonFilePathUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFilePathUpdated, attrName, badValue)

            assert getattr(self.jsonFilePathUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFilePathUpdated, attrName)
            assert getattr(self.jsonFilePathUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFilePathUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonFilePathUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonFilePathUpdated.check_attributes_conformity() == False
            assert self.jsonFilePathUpdated.to_dict() == {}
            assert str(self.jsonFilePathUpdated) == "class not conform"

            setattr(self.jsonFilePathUpdated, f"_{attrName}", goodValue)
            assert self.jsonFilePathUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFilePathUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFilePathUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFilePathUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFilePathUpdated
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFilePathUpdated.to_dict()
        checksum = self.jsonFilePathUpdated.checksum

        assert self.jsonFilePathUpdated.update("not_a_dict") == False
        assert self.jsonFilePathUpdated.update({"unknownKey": 1}) == False
        assert self.jsonFilePathUpdated.from_dict("not_a_dict") == False
        assert self.jsonFilePathUpdated.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFilePathUpdated.checksum == checksum

        with mock.patch.object(FilePathUpdated, "to_dict", return_value=False):
            assert self.jsonFilePathUpdated.to_dict() == {}
        with mock.patch.object(FilePathUpdated, "from_dict", return_value=False):
            assert self.jsonFilePathUpdated.from_dict(data) == False
        with mock.patch.object(FilePathUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonFilePathUpdated.check_attributes_conformity() == False

        self.jsonFilePathUpdated.lock()
        assert self.jsonFilePathUpdated.update({"targetJsonIsValid": False}) == False
        assert self.jsonFilePathUpdated.from_dict(data) == False
