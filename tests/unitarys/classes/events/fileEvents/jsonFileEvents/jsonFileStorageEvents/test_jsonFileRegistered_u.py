"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileRegistered import *

class Test_jsonFileRegistered_u(unittest.TestCase):
    """
        testing class of the JsonFileRegistered

            attribute:
                jsonFileRegistered: class to test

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
        self.jsonFileRegistered = JsonFileRegistered(
            id=1,
            storageName="memory_registry",
            storageAction="register",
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
            event="json file registered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileRegistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileRegistered",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileRegisteredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileRegistered, JsonFileRegistered)
        assert isinstance(self.jsonFileRegistered, FileStorageEvent)
        assert isinstance(self.jsonFileRegistered, ClassStorageEvent)
        assert isinstance(self.jsonFileRegistered, JsonFileEvent)
        assert isinstance(self.jsonFileRegistered, ClassEvent)
        assert isinstance(self.jsonFileRegistered, Event)
        assert isinstance(self.jsonFileRegistered, MainClass)
        assert isinstance(self.jsonFileRegistered, Exception)

        assert self.jsonFileRegistered.id == 1
        assert self.jsonFileRegistered.storageName == "memory_registry"
        assert self.jsonFileRegistered.storageAction == "register"
        assert self.jsonFileRegistered.targetFilePath == "data/report.json"
        assert self.jsonFileRegistered.targetFileName == "report.json"
        assert self.jsonFileRegistered.targetFileSize == 100
        assert self.jsonFileRegistered.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileRegistered.targetId == 42
        assert self.jsonFileRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileRegistered.eventType == "jsonFileStorageEvent"
        assert self.jsonFileRegistered.event == "json file registered"
        assert self.jsonFileRegistered.classType == "JsonFileRegistered"
        assert self.jsonFileRegistered.className == "JsonFileRegistered"
        assert self.jsonFileRegistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileRegistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "register"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileStorageEvent"
        assert defaultEvt.event == "json file registered"
        assert defaultEvt.classType == "JsonFileRegistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileRegistered):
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
            JsonFileRegistered(storageName=123)
        with self.assertRaises(TypeError):
            JsonFileRegistered(storageAction=123)
        with self.assertRaises(TypeError):
            JsonFileRegistered(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileRegistered.to_dict()
        createdEvent = JsonFileRegistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileRegistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileRegistered.to_json()
        createdEvent = JsonFileRegistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileRegistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileRegistered.to_bytes()
        createdEvent = JsonFileRegistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileRegistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileRegistered.set_target_from_file, self.jsonFileRegistered.set_target_from_instance):
            self.jsonFileRegistered.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileRegistered.targetId == 55
            assert self.jsonFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.jsonFileRegistered.targetClassName == "CustomFile"
            assert self.jsonFileRegistered.targetClassId == 12
            assert self.jsonFileRegistered.targetClassCode == 0x120
            assert self.jsonFileRegistered.targetFilePath == sourceFile.filePath
            assert self.jsonFileRegistered.targetFileName == sourceFile.fileName
            assert self.jsonFileRegistered.targetFileSize == sourceFile.fileSize
            assert self.jsonFileRegistered.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileRegistered.targetId == 55
            assert self.jsonFileRegistered.targetFileSize == sourceFile.fileSize

        self.jsonFileRegistered.lock()
        assert self.jsonFileRegistered.set_target_from_file(sourceFile) == False
        assert self.jsonFileRegistered.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileRegistered.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileRegistered.update({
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
        assert self.jsonFileRegistered.targetFilePath == "data/updated.json"
        assert self.jsonFileRegistered.targetFileName == "updated.json"
        assert self.jsonFileRegistered.targetFileSize == 88
        assert self.jsonFileRegistered.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileRegistered.targetId == 43
        assert self.jsonFileRegistered.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileRegistered(
            storageName="_identity",
            storageAction="register_identity",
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
            event="json file registered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRegistered_identity",
            description="instance of json file registered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRegistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file registered event_identity",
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
                JsonFileRegistered.__init_from_dict__(instance.to_dict()),
                JsonFileRegistered.__init_from_json__(instance.to_json()),
                JsonFileRegistered.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileRegistered, FileEvent)
        assert isinstance(self.jsonFileRegistered, FileStorageEvent)
        assert isinstance(self.jsonFileRegistered, FileRegistered)
        assert isinstance(self.jsonFileRegistered, JsonFileEvent)
        assert isinstance(self.jsonFileRegistered, JsonFileStorageEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileRegistered.set_target_from_file, self.jsonFileRegistered.set_target_from_instance):
            self.jsonFileRegistered.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.jsonFileRegistered.targetFilePath == sourceFile.filePath
            assert self.jsonFileRegistered.targetJsonIsValid == True
            assert self.jsonFileRegistered.targetJsonRootType == "object"
            assert self.jsonFileRegistered.targetJsonLength == 2

            checksum = self.jsonFileRegistered.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileRegistered.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileRegistered()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileRegistered(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileRegistered(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileRegistered(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileRegistered, attrName, newValue)
            assert getattr(self.jsonFileRegistered, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileRegistered, attrName, badValue)

            assert getattr(self.jsonFileRegistered, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileRegistered, attrName)
            assert getattr(self.jsonFileRegistered, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileRegistered, f"_{attrName}", badValue)
            assert getattr(self.jsonFileRegistered, f"check_{attrName}_conformity")() == False
            assert self.jsonFileRegistered.check_attributes_conformity() == False
            assert self.jsonFileRegistered.to_dict() == {}
            assert str(self.jsonFileRegistered) == "class not conform"

            setattr(self.jsonFileRegistered, f"_{attrName}", goodValue)
            assert self.jsonFileRegistered.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileRegistered.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileRegistered.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileRegistered
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileRegistered.to_dict()
        checksum = self.jsonFileRegistered.checksum

        assert self.jsonFileRegistered.update("not_a_dict") == False
        assert self.jsonFileRegistered.update({"unknownKey": 1}) == False
        assert self.jsonFileRegistered.from_dict("not_a_dict") == False
        assert self.jsonFileRegistered.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileRegistered.checksum == checksum

        with mock.patch.object(FileRegistered, "to_dict", return_value=False):
            assert self.jsonFileRegistered.to_dict() == {}
        with mock.patch.object(FileRegistered, "from_dict", return_value=False):
            assert self.jsonFileRegistered.from_dict(data) == False
        with mock.patch.object(FileRegistered, "check_attributes_conformity", return_value=False):
            assert self.jsonFileRegistered.check_attributes_conformity() == False

        self.jsonFileRegistered.lock()
        assert self.jsonFileRegistered.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileRegistered.from_dict(data) == False
