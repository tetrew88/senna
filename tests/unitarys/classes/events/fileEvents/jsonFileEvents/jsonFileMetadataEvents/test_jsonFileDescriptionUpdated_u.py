"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileDescriptionUpdated import *

class Test_jsonFileDescriptionUpdated_u(unittest.TestCase):
    """
        testing class of the JsonFileDescriptionUpdated

            attribute:
                jsonFileDescriptionUpdated: class to test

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
        self.jsonFileDescriptionUpdated = JsonFileDescriptionUpdated(
            id=1,
            metadataField="description",
            modifiedKeys=[],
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
            event="json file description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileDescriptionUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileDescriptionUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDescriptionUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileDescriptionUpdated, JsonFileDescriptionUpdated)
        assert isinstance(self.jsonFileDescriptionUpdated, FileMetadataEvent)
        assert isinstance(self.jsonFileDescriptionUpdated, ClassMetadataEvent)
        assert isinstance(self.jsonFileDescriptionUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileDescriptionUpdated, ClassEvent)
        assert isinstance(self.jsonFileDescriptionUpdated, Event)
        assert isinstance(self.jsonFileDescriptionUpdated, MainClass)
        assert isinstance(self.jsonFileDescriptionUpdated, Exception)

        assert self.jsonFileDescriptionUpdated.id == 1
        assert self.jsonFileDescriptionUpdated.metadataField == "description"
        assert self.jsonFileDescriptionUpdated.modifiedKeys == []
        assert self.jsonFileDescriptionUpdated.targetFilePath == "data/report.json"
        assert self.jsonFileDescriptionUpdated.targetFileName == "report.json"
        assert self.jsonFileDescriptionUpdated.targetFileSize == 100
        assert self.jsonFileDescriptionUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileDescriptionUpdated.targetId == 42
        assert self.jsonFileDescriptionUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileDescriptionUpdated.eventType == "jsonFileMetadataEvent"
        assert self.jsonFileDescriptionUpdated.event == "json file description updated"
        assert self.jsonFileDescriptionUpdated.classType == "JsonFileDescriptionUpdated"
        assert self.jsonFileDescriptionUpdated.className == "JsonFileDescriptionUpdated"
        assert self.jsonFileDescriptionUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileDescriptionUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "description"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileMetadataEvent"
        assert defaultEvt.event == "json file description updated"
        assert defaultEvt.classType == "JsonFileDescriptionUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileDescriptionUpdated):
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
            JsonFileDescriptionUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            JsonFileDescriptionUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonFileDescriptionUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileDescriptionUpdated.to_dict()
        createdEvent = JsonFileDescriptionUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "description"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDescriptionUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileDescriptionUpdated.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileDescriptionUpdated.to_json()
        createdEvent = JsonFileDescriptionUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDescriptionUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileDescriptionUpdated.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileDescriptionUpdated.to_bytes()
        createdEvent = JsonFileDescriptionUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileDescriptionUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDescriptionUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileDescriptionUpdated.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileDescriptionUpdated.set_target_from_file, self.jsonFileDescriptionUpdated.set_target_from_instance):
            self.jsonFileDescriptionUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileDescriptionUpdated.targetId == 55
            assert self.jsonFileDescriptionUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileDescriptionUpdated.targetClassName == "CustomFile"
            assert self.jsonFileDescriptionUpdated.targetClassId == 12
            assert self.jsonFileDescriptionUpdated.targetClassCode == 0x120
            assert self.jsonFileDescriptionUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileDescriptionUpdated.targetFileName == sourceFile.fileName
            assert self.jsonFileDescriptionUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonFileDescriptionUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileDescriptionUpdated.targetId == 55
            assert self.jsonFileDescriptionUpdated.targetFileSize == sourceFile.fileSize

        self.jsonFileDescriptionUpdated.lock()
        assert self.jsonFileDescriptionUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonFileDescriptionUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileDescriptionUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileDescriptionUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileDescriptionUpdated.update({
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
        assert self.jsonFileDescriptionUpdated.targetFilePath == "data/updated.json"
        assert self.jsonFileDescriptionUpdated.targetFileName == "updated.json"
        assert self.jsonFileDescriptionUpdated.targetFileSize == 88
        assert self.jsonFileDescriptionUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileDescriptionUpdated.targetId == 43
        assert self.jsonFileDescriptionUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileDescriptionUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="description_identity",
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
            event="json file description updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDescriptionUpdated_identity",
            description="instance of json file description updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDescriptionUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file description updated event_identity",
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
                JsonFileDescriptionUpdated.__init_from_dict__(instance.to_dict()),
                JsonFileDescriptionUpdated.__init_from_json__(instance.to_json()),
                JsonFileDescriptionUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileDescriptionUpdated, FileEvent)
        assert isinstance(self.jsonFileDescriptionUpdated, FileMetadataEvent)
        assert isinstance(self.jsonFileDescriptionUpdated, FileDescriptionUpdated)
        assert isinstance(self.jsonFileDescriptionUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileDescriptionUpdated, JsonFileMetadataEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileDescriptionUpdated.set_target_from_file, self.jsonFileDescriptionUpdated.set_target_from_instance):
            self.jsonFileDescriptionUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileDescriptionUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileDescriptionUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileDescriptionUpdated.targetJsonIsValid == True
            assert self.jsonFileDescriptionUpdated.targetJsonRootType == "object"
            assert self.jsonFileDescriptionUpdated.targetJsonLength == 2

            checksum = self.jsonFileDescriptionUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileDescriptionUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileDescriptionUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileDescriptionUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileDescriptionUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileDescriptionUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileDescriptionUpdated, attrName, newValue)
            assert getattr(self.jsonFileDescriptionUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileDescriptionUpdated, attrName, badValue)

            assert getattr(self.jsonFileDescriptionUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileDescriptionUpdated, attrName)
            assert getattr(self.jsonFileDescriptionUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileDescriptionUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonFileDescriptionUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonFileDescriptionUpdated.check_attributes_conformity() == False
            assert self.jsonFileDescriptionUpdated.to_dict() == {}
            assert str(self.jsonFileDescriptionUpdated) == "class not conform"

            setattr(self.jsonFileDescriptionUpdated, f"_{attrName}", goodValue)
            assert self.jsonFileDescriptionUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileDescriptionUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileDescriptionUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileDescriptionUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileDescriptionUpdated
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileDescriptionUpdated.to_dict()
        checksum = self.jsonFileDescriptionUpdated.checksum

        assert self.jsonFileDescriptionUpdated.update("not_a_dict") == False
        assert self.jsonFileDescriptionUpdated.update({"unknownKey": 1}) == False
        assert self.jsonFileDescriptionUpdated.from_dict("not_a_dict") == False
        assert self.jsonFileDescriptionUpdated.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileDescriptionUpdated.checksum == checksum

        with mock.patch.object(FileDescriptionUpdated, "to_dict", return_value=False):
            assert self.jsonFileDescriptionUpdated.to_dict() == {}
        with mock.patch.object(FileDescriptionUpdated, "from_dict", return_value=False):
            assert self.jsonFileDescriptionUpdated.from_dict(data) == False
        with mock.patch.object(FileDescriptionUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonFileDescriptionUpdated.check_attributes_conformity() == False

        self.jsonFileDescriptionUpdated.lock()
        assert self.jsonFileDescriptionUpdated.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileDescriptionUpdated.from_dict(data) == False
