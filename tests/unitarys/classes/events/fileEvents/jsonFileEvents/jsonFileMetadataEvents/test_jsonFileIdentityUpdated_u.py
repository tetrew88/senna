"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileIdentityUpdated import *

class Test_jsonFileIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the JsonFileIdentityUpdated

            attribute:
                jsonFileIdentityUpdated: class to test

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
        self.jsonFileIdentityUpdated = JsonFileIdentityUpdated(
            id=1,
            metadataField="identity",
            modifiedKeys=["className", "classCode"],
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
            event="json file identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileIdentityUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileIdentityUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileIdentityUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileIdentityUpdated, JsonFileIdentityUpdated)
        assert isinstance(self.jsonFileIdentityUpdated, FileMetadataEvent)
        assert isinstance(self.jsonFileIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.jsonFileIdentityUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileIdentityUpdated, ClassEvent)
        assert isinstance(self.jsonFileIdentityUpdated, Event)
        assert isinstance(self.jsonFileIdentityUpdated, MainClass)
        assert isinstance(self.jsonFileIdentityUpdated, Exception)

        assert self.jsonFileIdentityUpdated.id == 1
        assert self.jsonFileIdentityUpdated.metadataField == "identity"
        assert self.jsonFileIdentityUpdated.modifiedKeys == ["className", "classCode"]
        assert self.jsonFileIdentityUpdated.targetFilePath == "data/report.json"
        assert self.jsonFileIdentityUpdated.targetFileName == "report.json"
        assert self.jsonFileIdentityUpdated.targetFileSize == 100
        assert self.jsonFileIdentityUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileIdentityUpdated.targetId == 42
        assert self.jsonFileIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileIdentityUpdated.eventType == "jsonFileMetadataEvent"
        assert self.jsonFileIdentityUpdated.event == "json file identity updated"
        assert self.jsonFileIdentityUpdated.classType == "JsonFileIdentityUpdated"
        assert self.jsonFileIdentityUpdated.className == "JsonFileIdentityUpdated"
        assert self.jsonFileIdentityUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileIdentityUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "identity"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileMetadataEvent"
        assert defaultEvt.event == "json file identity updated"
        assert defaultEvt.classType == "JsonFileIdentityUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileIdentityUpdated):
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
            JsonFileIdentityUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            JsonFileIdentityUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            JsonFileIdentityUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileIdentityUpdated.to_dict()
        createdEvent = JsonFileIdentityUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileIdentityUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileIdentityUpdated.__init_from_dict__({"metadataField": "identity"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileIdentityUpdated.to_json()
        createdEvent = JsonFileIdentityUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileIdentityUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileIdentityUpdated.__init_from_json__(json.dumps({"metadataField": "identity"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileIdentityUpdated.to_bytes()
        createdEvent = JsonFileIdentityUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileIdentityUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileIdentityUpdated.__init_from_bytes__(json.dumps({"metadataField": "identity"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileIdentityUpdated.set_target_from_file, self.jsonFileIdentityUpdated.set_target_from_instance):
            self.jsonFileIdentityUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileIdentityUpdated.targetId == 55
            assert self.jsonFileIdentityUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileIdentityUpdated.targetClassName == "CustomFile"
            assert self.jsonFileIdentityUpdated.targetClassId == 12
            assert self.jsonFileIdentityUpdated.targetClassCode == 0x120
            assert self.jsonFileIdentityUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileIdentityUpdated.targetFileName == sourceFile.fileName
            assert self.jsonFileIdentityUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonFileIdentityUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileIdentityUpdated.targetId == 55
            assert self.jsonFileIdentityUpdated.targetFileSize == sourceFile.fileSize

        self.jsonFileIdentityUpdated.lock()
        assert self.jsonFileIdentityUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonFileIdentityUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileIdentityUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileIdentityUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileIdentityUpdated.update({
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
        assert self.jsonFileIdentityUpdated.targetFilePath == "data/updated.json"
        assert self.jsonFileIdentityUpdated.targetFileName == "updated.json"
        assert self.jsonFileIdentityUpdated.targetFileSize == 88
        assert self.jsonFileIdentityUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileIdentityUpdated.targetId == 43
        assert self.jsonFileIdentityUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileIdentityUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="identity_identity",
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
            event="json file identity updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileIdentityUpdated_identity",
            description="instance of json file identity updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileIdentityUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file identity updated event_identity",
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
                JsonFileIdentityUpdated.__init_from_dict__(instance.to_dict()),
                JsonFileIdentityUpdated.__init_from_json__(instance.to_json()),
                JsonFileIdentityUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileIdentityUpdated, FileEvent)
        assert isinstance(self.jsonFileIdentityUpdated, FileMetadataEvent)
        assert isinstance(self.jsonFileIdentityUpdated, FileIdentityUpdated)
        assert isinstance(self.jsonFileIdentityUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileIdentityUpdated, JsonFileMetadataEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileIdentityUpdated.set_target_from_file, self.jsonFileIdentityUpdated.set_target_from_instance):
            self.jsonFileIdentityUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileIdentityUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileIdentityUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileIdentityUpdated.targetJsonIsValid == True
            assert self.jsonFileIdentityUpdated.targetJsonRootType == "object"
            assert self.jsonFileIdentityUpdated.targetJsonLength == 2

            checksum = self.jsonFileIdentityUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileIdentityUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileIdentityUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileIdentityUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileIdentityUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileIdentityUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileIdentityUpdated, attrName, newValue)
            assert getattr(self.jsonFileIdentityUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileIdentityUpdated, attrName, badValue)

            assert getattr(self.jsonFileIdentityUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileIdentityUpdated, attrName)
            assert getattr(self.jsonFileIdentityUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileIdentityUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonFileIdentityUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonFileIdentityUpdated.check_attributes_conformity() == False
            assert self.jsonFileIdentityUpdated.to_dict() == {}
            assert str(self.jsonFileIdentityUpdated) == "class not conform"

            setattr(self.jsonFileIdentityUpdated, f"_{attrName}", goodValue)
            assert self.jsonFileIdentityUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileIdentityUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileIdentityUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileIdentityUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileIdentityUpdated
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileIdentityUpdated.to_dict()
        checksum = self.jsonFileIdentityUpdated.checksum

        assert self.jsonFileIdentityUpdated.update("not_a_dict") == False
        assert self.jsonFileIdentityUpdated.update({"unknownKey": 1}) == False
        assert self.jsonFileIdentityUpdated.from_dict("not_a_dict") == False
        assert self.jsonFileIdentityUpdated.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileIdentityUpdated.checksum == checksum

        with mock.patch.object(FileIdentityUpdated, "to_dict", return_value=False):
            assert self.jsonFileIdentityUpdated.to_dict() == {}
        with mock.patch.object(FileIdentityUpdated, "from_dict", return_value=False):
            assert self.jsonFileIdentityUpdated.from_dict(data) == False
        with mock.patch.object(FileIdentityUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonFileIdentityUpdated.check_attributes_conformity() == False

        self.jsonFileIdentityUpdated.lock()
        assert self.jsonFileIdentityUpdated.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileIdentityUpdated.from_dict(data) == False
