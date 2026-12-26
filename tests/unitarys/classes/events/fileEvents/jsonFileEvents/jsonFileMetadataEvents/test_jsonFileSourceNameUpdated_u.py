"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileSourceNameUpdated import *

class Test_jsonFileSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the JsonFileSourceNameUpdated

            attribute:
                jsonFileSourceNameUpdated: class to test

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
        self.jsonFileSourceNameUpdated = JsonFileSourceNameUpdated(
            id=1,
            metadataField="sourceName",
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
            event="json file source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileSourceNameUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileSourceNameUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSourceNameUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileSourceNameUpdated, JsonFileSourceNameUpdated)
        assert isinstance(self.jsonFileSourceNameUpdated, FileMetadataEvent)
        assert isinstance(self.jsonFileSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.jsonFileSourceNameUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileSourceNameUpdated, ClassEvent)
        assert isinstance(self.jsonFileSourceNameUpdated, Event)
        assert isinstance(self.jsonFileSourceNameUpdated, MainClass)
        assert isinstance(self.jsonFileSourceNameUpdated, Exception)

        assert self.jsonFileSourceNameUpdated.id == 1
        assert self.jsonFileSourceNameUpdated.metadataField == "sourceName"
        assert self.jsonFileSourceNameUpdated.modifiedKeys == []
        assert self.jsonFileSourceNameUpdated.targetFilePath == "data/report.json"
        assert self.jsonFileSourceNameUpdated.targetFileName == "report.json"
        assert self.jsonFileSourceNameUpdated.targetFileSize == 100
        assert self.jsonFileSourceNameUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileSourceNameUpdated.targetId == 42
        assert self.jsonFileSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileSourceNameUpdated.eventType == "jsonFileMetadataEvent"
        assert self.jsonFileSourceNameUpdated.event == "json file source name updated"
        assert self.jsonFileSourceNameUpdated.classType == "JsonFileSourceNameUpdated"
        assert self.jsonFileSourceNameUpdated.className == "JsonFileSourceNameUpdated"
        assert self.jsonFileSourceNameUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileSourceNameUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "sourceName"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileMetadataEvent"
        assert defaultEvt.event == "json file source name updated"
        assert defaultEvt.classType == "JsonFileSourceNameUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileSourceNameUpdated):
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
            JsonFileSourceNameUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            JsonFileSourceNameUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonFileSourceNameUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileSourceNameUpdated.to_dict()
        createdEvent = JsonFileSourceNameUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileSourceNameUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileSourceNameUpdated.__init_from_dict__({"metadataField": "sourceName"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileSourceNameUpdated.to_json()
        createdEvent = JsonFileSourceNameUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileSourceNameUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileSourceNameUpdated.__init_from_json__(json.dumps({"metadataField": "sourceName"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileSourceNameUpdated.to_bytes()
        createdEvent = JsonFileSourceNameUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileSourceNameUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileSourceNameUpdated.__init_from_bytes__(json.dumps({"metadataField": "sourceName"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileSourceNameUpdated.set_target_from_file, self.jsonFileSourceNameUpdated.set_target_from_instance):
            self.jsonFileSourceNameUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileSourceNameUpdated.targetId == 55
            assert self.jsonFileSourceNameUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileSourceNameUpdated.targetClassName == "CustomFile"
            assert self.jsonFileSourceNameUpdated.targetClassId == 12
            assert self.jsonFileSourceNameUpdated.targetClassCode == 0x120
            assert self.jsonFileSourceNameUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileSourceNameUpdated.targetFileName == sourceFile.fileName
            assert self.jsonFileSourceNameUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonFileSourceNameUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileSourceNameUpdated.targetId == 55
            assert self.jsonFileSourceNameUpdated.targetFileSize == sourceFile.fileSize

        self.jsonFileSourceNameUpdated.lock()
        assert self.jsonFileSourceNameUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonFileSourceNameUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileSourceNameUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileSourceNameUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileSourceNameUpdated.update({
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
        assert self.jsonFileSourceNameUpdated.targetFilePath == "data/updated.json"
        assert self.jsonFileSourceNameUpdated.targetFileName == "updated.json"
        assert self.jsonFileSourceNameUpdated.targetFileSize == 88
        assert self.jsonFileSourceNameUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileSourceNameUpdated.targetId == 43
        assert self.jsonFileSourceNameUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileSourceNameUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="sourceName_identity",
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
            event="json file source name updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSourceNameUpdated_identity",
            description="instance of json file source name updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSourceNameUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file source name updated event_identity",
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
                JsonFileSourceNameUpdated.__init_from_dict__(instance.to_dict()),
                JsonFileSourceNameUpdated.__init_from_json__(instance.to_json()),
                JsonFileSourceNameUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileSourceNameUpdated, FileEvent)
        assert isinstance(self.jsonFileSourceNameUpdated, FileMetadataEvent)
        assert isinstance(self.jsonFileSourceNameUpdated, FileSourceNameUpdated)
        assert isinstance(self.jsonFileSourceNameUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileSourceNameUpdated, JsonFileMetadataEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileSourceNameUpdated.set_target_from_file, self.jsonFileSourceNameUpdated.set_target_from_instance):
            self.jsonFileSourceNameUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileSourceNameUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileSourceNameUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileSourceNameUpdated.targetJsonIsValid == True
            assert self.jsonFileSourceNameUpdated.targetJsonRootType == "object"
            assert self.jsonFileSourceNameUpdated.targetJsonLength == 2

            checksum = self.jsonFileSourceNameUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileSourceNameUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileSourceNameUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileSourceNameUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileSourceNameUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileSourceNameUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileSourceNameUpdated, attrName, newValue)
            assert getattr(self.jsonFileSourceNameUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileSourceNameUpdated, attrName, badValue)

            assert getattr(self.jsonFileSourceNameUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileSourceNameUpdated, attrName)
            assert getattr(self.jsonFileSourceNameUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileSourceNameUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonFileSourceNameUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonFileSourceNameUpdated.check_attributes_conformity() == False
            assert self.jsonFileSourceNameUpdated.to_dict() == {}
            assert str(self.jsonFileSourceNameUpdated) == "class not conform"

            setattr(self.jsonFileSourceNameUpdated, f"_{attrName}", goodValue)
            assert self.jsonFileSourceNameUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileSourceNameUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileSourceNameUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileSourceNameUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileSourceNameUpdated
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileSourceNameUpdated.to_dict()
        checksum = self.jsonFileSourceNameUpdated.checksum

        assert self.jsonFileSourceNameUpdated.update("not_a_dict") == False
        assert self.jsonFileSourceNameUpdated.update({"unknownKey": 1}) == False
        assert self.jsonFileSourceNameUpdated.from_dict("not_a_dict") == False
        assert self.jsonFileSourceNameUpdated.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileSourceNameUpdated.checksum == checksum

        with mock.patch.object(FileSourceNameUpdated, "to_dict", return_value=False):
            assert self.jsonFileSourceNameUpdated.to_dict() == {}
        with mock.patch.object(FileSourceNameUpdated, "from_dict", return_value=False):
            assert self.jsonFileSourceNameUpdated.from_dict(data) == False
        with mock.patch.object(FileSourceNameUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonFileSourceNameUpdated.check_attributes_conformity() == False

        self.jsonFileSourceNameUpdated.lock()
        assert self.jsonFileSourceNameUpdated.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileSourceNameUpdated.from_dict(data) == False
