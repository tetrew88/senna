"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileUnregistered import *

class Test_jsonFileUnregistered_u(unittest.TestCase):
    """
        testing class of the JsonFileUnregistered

            attribute:
                jsonFileUnregistered: class to test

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
        self.jsonFileUnregistered = JsonFileUnregistered(
            id=1,
            storageName="memory_registry",
            storageAction="unregister",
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
            eventType="jsonFileStorageEvent",
            event="json file unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileUnregistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileUnregistered",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnregisteredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileUnregistered, JsonFileUnregistered)
        assert isinstance(self.jsonFileUnregistered, FileStorageEvent)
        assert isinstance(self.jsonFileUnregistered, ClassStorageEvent)
        assert isinstance(self.jsonFileUnregistered, JsonFileEvent)
        assert isinstance(self.jsonFileUnregistered, ClassEvent)
        assert isinstance(self.jsonFileUnregistered, Event)
        assert isinstance(self.jsonFileUnregistered, MainClass)
        assert isinstance(self.jsonFileUnregistered, Exception)

        assert self.jsonFileUnregistered.id == 1
        assert self.jsonFileUnregistered.storageName == "memory_registry"
        assert self.jsonFileUnregistered.storageAction == "unregister"
        assert self.jsonFileUnregistered.targetFilePath == "data/report.json"
        assert self.jsonFileUnregistered.targetFileName == "report.json"
        assert self.jsonFileUnregistered.targetFileSize == 100
        assert self.jsonFileUnregistered.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileUnregistered.targetId == 42
        assert self.jsonFileUnregistered.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileUnregistered.eventType == "jsonFileStorageEvent"
        assert self.jsonFileUnregistered.event == "json file unregistered"
        assert self.jsonFileUnregistered.classType == "JsonFileUnregistered"
        assert self.jsonFileUnregistered.className == "JsonFileUnregistered"
        assert self.jsonFileUnregistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileUnregistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "unregister"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileStorageEvent"
        assert defaultEvt.event == "json file unregistered"
        assert defaultEvt.classType == "JsonFileUnregistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileUnregistered):
            raise defaultEvt
        with self.assertRaises(FileStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(JsonFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonFileUnregistered(storageName=123)
        with self.assertRaises(TypeError):
            JsonFileUnregistered(storageAction=123)
        with self.assertRaises(TypeError):
            JsonFileUnregistered(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileUnregistered.to_dict()
        createdEvent = JsonFileUnregistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileUnregistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileUnregistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileUnregistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileUnregistered.to_json()
        createdEvent = JsonFileUnregistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileUnregistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileUnregistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileUnregistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileUnregistered.to_bytes()
        createdEvent = JsonFileUnregistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileUnregistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileUnregistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileUnregistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileUnregistered.set_target_from_file, self.jsonFileUnregistered.set_target_from_instance):
            self.jsonFileUnregistered.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileUnregistered.targetId == 55
            assert self.jsonFileUnregistered.targetClassUuid == sourceFile.uuid
            assert self.jsonFileUnregistered.targetClassName == "CustomFile"
            assert self.jsonFileUnregistered.targetClassId == 12
            assert self.jsonFileUnregistered.targetClassCode == 0x120
            assert self.jsonFileUnregistered.targetFilePath == sourceFile.filePath
            assert self.jsonFileUnregistered.targetFileName == sourceFile.fileName
            assert self.jsonFileUnregistered.targetFileSize == sourceFile.fileSize
            assert self.jsonFileUnregistered.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileUnregistered.targetId == 55
            assert self.jsonFileUnregistered.targetFileSize == sourceFile.fileSize

        self.jsonFileUnregistered.lock()
        assert self.jsonFileUnregistered.set_target_from_file(sourceFile) == False
        assert self.jsonFileUnregistered.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileUnregistered.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileUnregistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileUnregistered.update({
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
        assert self.jsonFileUnregistered.targetFilePath == "data/updated.json"
        assert self.jsonFileUnregistered.targetFileName == "updated.json"
        assert self.jsonFileUnregistered.targetFileSize == 88
        assert self.jsonFileUnregistered.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileUnregistered.targetId == 43
        assert self.jsonFileUnregistered.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileUnregistered(
            storageName="_identity",
            storageAction="unregister_identity",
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
            eventType="fileStorageEvent_identity",
            event="json file unregistered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUnregistered_identity",
            description="instance of json file unregistered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnregistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file unregistered event_identity",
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
                JsonFileUnregistered.__init_from_dict__(instance.to_dict()),
                JsonFileUnregistered.__init_from_json__(instance.to_json()),
                JsonFileUnregistered.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileUnregistered, FileEvent)
        assert isinstance(self.jsonFileUnregistered, FileStorageEvent)
        assert isinstance(self.jsonFileUnregistered, FileUnregistered)
        assert isinstance(self.jsonFileUnregistered, JsonFileEvent)
        assert isinstance(self.jsonFileUnregistered, JsonFileStorageEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileUnregistered.set_target_from_file, self.jsonFileUnregistered.set_target_from_instance):
            self.jsonFileUnregistered.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileUnregistered.targetClassUuid == sourceFile.uuid
            assert self.jsonFileUnregistered.targetFilePath == sourceFile.filePath
            assert self.jsonFileUnregistered.targetJsonIsValid == True
            assert self.jsonFileUnregistered.targetJsonRootType == "object"
            assert self.jsonFileUnregistered.targetJsonLength == 2

            checksum = self.jsonFileUnregistered.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileUnregistered.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileUnregistered()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileUnregistered(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileUnregistered(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileUnregistered(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileUnregistered, attrName, newValue)
            assert getattr(self.jsonFileUnregistered, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileUnregistered, attrName, badValue)

            assert getattr(self.jsonFileUnregistered, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileUnregistered, attrName)
            assert getattr(self.jsonFileUnregistered, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileUnregistered, f"_{attrName}", badValue)
            assert getattr(self.jsonFileUnregistered, f"check_{attrName}_conformity")() == False
            assert self.jsonFileUnregistered.check_attributes_conformity() == False
            assert self.jsonFileUnregistered.to_dict() == {}
            assert str(self.jsonFileUnregistered) == "class not conform"

            setattr(self.jsonFileUnregistered, f"_{attrName}", goodValue)
            assert self.jsonFileUnregistered.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileUnregistered.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileUnregistered.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileUnregistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileUnregistered
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileUnregistered.to_dict()
        checksum = self.jsonFileUnregistered.checksum

        assert self.jsonFileUnregistered.update("not_a_dict") == False
        assert self.jsonFileUnregistered.update({"unknownKey": 1}) == False
        assert self.jsonFileUnregistered.from_dict("not_a_dict") == False
        assert self.jsonFileUnregistered.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileUnregistered.checksum == checksum

        with mock.patch.object(FileUnregistered, "to_dict", return_value=False):
            assert self.jsonFileUnregistered.to_dict() == {}
        with mock.patch.object(FileUnregistered, "from_dict", return_value=False):
            assert self.jsonFileUnregistered.from_dict(data) == False
        with mock.patch.object(FileUnregistered, "check_attributes_conformity", return_value=False):
            assert self.jsonFileUnregistered.check_attributes_conformity() == False

        self.jsonFileUnregistered.lock()
        assert self.jsonFileUnregistered.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileUnregistered.from_dict(data) == False
