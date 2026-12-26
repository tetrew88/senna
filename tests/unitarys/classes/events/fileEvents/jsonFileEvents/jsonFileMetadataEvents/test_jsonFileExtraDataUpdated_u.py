"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileExtraDataUpdated import *

class Test_jsonFileExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the JsonFileExtraDataUpdated

            attribute:
                jsonFileExtraDataUpdated: class to test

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
        self.jsonFileExtraDataUpdated = JsonFileExtraDataUpdated(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            event="json file extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileExtraDataUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileExtraDataUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileExtraDataUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileExtraDataUpdated, JsonFileExtraDataUpdated)
        assert isinstance(self.jsonFileExtraDataUpdated, FileMetadataEvent)
        assert isinstance(self.jsonFileExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.jsonFileExtraDataUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileExtraDataUpdated, ClassEvent)
        assert isinstance(self.jsonFileExtraDataUpdated, Event)
        assert isinstance(self.jsonFileExtraDataUpdated, MainClass)
        assert isinstance(self.jsonFileExtraDataUpdated, Exception)

        assert self.jsonFileExtraDataUpdated.id == 1
        assert self.jsonFileExtraDataUpdated.metadataField == "extraData"
        assert self.jsonFileExtraDataUpdated.modifiedKeys == ["timeout", "retries"]
        assert self.jsonFileExtraDataUpdated.targetFilePath == "data/report.json"
        assert self.jsonFileExtraDataUpdated.targetFileName == "report.json"
        assert self.jsonFileExtraDataUpdated.targetFileSize == 100
        assert self.jsonFileExtraDataUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileExtraDataUpdated.targetId == 42
        assert self.jsonFileExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileExtraDataUpdated.targetClassName == "TestTargetFile"
        assert self.jsonFileExtraDataUpdated.targetClassId == 10
        assert self.jsonFileExtraDataUpdated.targetClassCode == 0x100
        assert self.jsonFileExtraDataUpdated.eventType == "jsonFileMetadataEvent"
        assert self.jsonFileExtraDataUpdated.event == "json file extra data updated"
        assert self.jsonFileExtraDataUpdated.classType == "JsonFileExtraDataUpdated"
        assert self.jsonFileExtraDataUpdated.className == "JsonFileExtraDataUpdated"
        assert self.jsonFileExtraDataUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileExtraDataUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "extraData"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "jsonFileMetadataEvent"
        assert defaultEvt.event == "json file extra data updated"
        assert defaultEvt.classType == "JsonFileExtraDataUpdated"
        assert defaultEvt.className == "JsonFileExtraDataUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileExtraDataUpdated):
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
            JsonFileExtraDataUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            JsonFileExtraDataUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonFileExtraDataUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileExtraDataUpdated.to_dict()
        createdEvent = JsonFileExtraDataUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileExtraDataUpdated)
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
            JsonFileExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileExtraDataUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileExtraDataUpdated.to_json()
        createdEvent = JsonFileExtraDataUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.jsonFileExtraDataUpdated.id
        assert createdEvent.metadataField == self.jsonFileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.jsonFileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileExtraDataUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileExtraDataUpdated.to_bytes()
        createdEvent = JsonFileExtraDataUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.jsonFileExtraDataUpdated.id
        assert createdEvent.metadataField == self.jsonFileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.jsonFileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileExtraDataUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileExtraDataUpdated.set_target_from_file, self.jsonFileExtraDataUpdated.set_target_from_instance):
            self.jsonFileExtraDataUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileExtraDataUpdated.targetId == 55
            assert self.jsonFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileExtraDataUpdated.targetClassName == "CustomFile"
            assert self.jsonFileExtraDataUpdated.targetClassId == 12
            assert self.jsonFileExtraDataUpdated.targetClassCode == 0x120
            assert self.jsonFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileExtraDataUpdated.targetFileName == sourceFile.fileName
            assert self.jsonFileExtraDataUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonFileExtraDataUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileExtraDataUpdated.targetId == 55
            assert self.jsonFileExtraDataUpdated.targetFileSize == sourceFile.fileSize

        self.jsonFileExtraDataUpdated.lock()
        assert self.jsonFileExtraDataUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonFileExtraDataUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileExtraDataUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileExtraDataUpdated.update({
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
        assert self.jsonFileExtraDataUpdated.targetFilePath == "data/updated.json"
        assert self.jsonFileExtraDataUpdated.targetFileName == "updated.json"
        assert self.jsonFileExtraDataUpdated.targetFileSize == 88
        assert self.jsonFileExtraDataUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileExtraDataUpdated.targetId == 43
        assert self.jsonFileExtraDataUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileExtraDataUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="extraData_identity",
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
            event="json file extra data updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileExtraDataUpdated_identity",
            description="instance of json file extra data updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileExtraDataUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file extra data updated event_identity",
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
                JsonFileExtraDataUpdated.__init_from_dict__(instance.to_dict()),
                JsonFileExtraDataUpdated.__init_from_json__(instance.to_json()),
                JsonFileExtraDataUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileExtraDataUpdated, FileEvent)
        assert isinstance(self.jsonFileExtraDataUpdated, FileMetadataEvent)
        assert isinstance(self.jsonFileExtraDataUpdated, FileExtraDataUpdated)
        assert isinstance(self.jsonFileExtraDataUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileExtraDataUpdated, JsonFileMetadataEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileExtraDataUpdated.set_target_from_file, self.jsonFileExtraDataUpdated.set_target_from_instance):
            self.jsonFileExtraDataUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileExtraDataUpdated.targetJsonIsValid == True
            assert self.jsonFileExtraDataUpdated.targetJsonRootType == "object"
            assert self.jsonFileExtraDataUpdated.targetJsonLength == 2

            checksum = self.jsonFileExtraDataUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileExtraDataUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileExtraDataUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileExtraDataUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileExtraDataUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileExtraDataUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileExtraDataUpdated, attrName, newValue)
            assert getattr(self.jsonFileExtraDataUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileExtraDataUpdated, attrName, badValue)

            assert getattr(self.jsonFileExtraDataUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileExtraDataUpdated, attrName)
            assert getattr(self.jsonFileExtraDataUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileExtraDataUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonFileExtraDataUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonFileExtraDataUpdated.check_attributes_conformity() == False
            assert self.jsonFileExtraDataUpdated.to_dict() == {}
            assert str(self.jsonFileExtraDataUpdated) == "class not conform"

            setattr(self.jsonFileExtraDataUpdated, f"_{attrName}", goodValue)
            assert self.jsonFileExtraDataUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileExtraDataUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileExtraDataUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileExtraDataUpdated
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileExtraDataUpdated.to_dict()
        checksum = self.jsonFileExtraDataUpdated.checksum

        assert self.jsonFileExtraDataUpdated.update("not_a_dict") == False
        assert self.jsonFileExtraDataUpdated.update({"unknownKey": 1}) == False
        assert self.jsonFileExtraDataUpdated.from_dict("not_a_dict") == False
        assert self.jsonFileExtraDataUpdated.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileExtraDataUpdated.checksum == checksum

        with mock.patch.object(FileExtraDataUpdated, "to_dict", return_value=False):
            assert self.jsonFileExtraDataUpdated.to_dict() == {}
        with mock.patch.object(FileExtraDataUpdated, "from_dict", return_value=False):
            assert self.jsonFileExtraDataUpdated.from_dict(data) == False
        with mock.patch.object(FileExtraDataUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonFileExtraDataUpdated.check_attributes_conformity() == False

        self.jsonFileExtraDataUpdated.lock()
        assert self.jsonFileExtraDataUpdated.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileExtraDataUpdated.from_dict(data) == False
