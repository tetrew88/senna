"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileSaved import *

class Test_jsonFileSaved_u(unittest.TestCase):
    """
        testing class of the JsonFileSaved

            attribute:
                jsonFileSaved: class to test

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
        self.jsonFileSaved = JsonFileSaved(
            id=1,
            storageName="sqlite_store",
            storageAction="save",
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
            event="json file saved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileSaved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileSaved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSavedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileSaved, JsonFileSaved)
        assert isinstance(self.jsonFileSaved, FileStorageEvent)
        assert isinstance(self.jsonFileSaved, ClassStorageEvent)
        assert isinstance(self.jsonFileSaved, JsonFileEvent)
        assert isinstance(self.jsonFileSaved, ClassEvent)
        assert isinstance(self.jsonFileSaved, Event)
        assert isinstance(self.jsonFileSaved, MainClass)
        assert isinstance(self.jsonFileSaved, Exception)

        assert self.jsonFileSaved.id == 1
        assert self.jsonFileSaved.storageName == "sqlite_store"
        assert self.jsonFileSaved.storageAction == "save"
        assert self.jsonFileSaved.targetFilePath == "data/report.json"
        assert self.jsonFileSaved.targetFileName == "report.json"
        assert self.jsonFileSaved.targetFileSize == 100
        assert self.jsonFileSaved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileSaved.targetId == 42
        assert self.jsonFileSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileSaved.eventType == "jsonFileStorageEvent"
        assert self.jsonFileSaved.event == "json file saved"
        assert self.jsonFileSaved.classType == "JsonFileSaved"
        assert self.jsonFileSaved.className == "JsonFileSaved"
        assert self.jsonFileSaved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileSaved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "save"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileStorageEvent"
        assert defaultEvt.event == "json file saved"
        assert defaultEvt.classType == "JsonFileSaved"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileSaved):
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
            JsonFileSaved(storageName=123)
        with self.assertRaises(TypeError):
            JsonFileSaved(storageAction=123)
        with self.assertRaises(TypeError):
            JsonFileSaved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileSaved.to_dict()
        createdEvent = JsonFileSaved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileSaved)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileSaved.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileSaved.to_json()
        createdEvent = JsonFileSaved.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileSaved)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileSaved.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileSaved.to_bytes()
        createdEvent = JsonFileSaved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileSaved)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileSaved.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileSaved.set_target_from_file, self.jsonFileSaved.set_target_from_instance):
            self.jsonFileSaved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileSaved.targetId == 55
            assert self.jsonFileSaved.targetClassUuid == sourceFile.uuid
            assert self.jsonFileSaved.targetClassName == "CustomFile"
            assert self.jsonFileSaved.targetClassId == 12
            assert self.jsonFileSaved.targetClassCode == 0x120
            assert self.jsonFileSaved.targetFilePath == sourceFile.filePath
            assert self.jsonFileSaved.targetFileName == sourceFile.fileName
            assert self.jsonFileSaved.targetFileSize == sourceFile.fileSize
            assert self.jsonFileSaved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileSaved.targetId == 55
            assert self.jsonFileSaved.targetFileSize == sourceFile.fileSize

        self.jsonFileSaved.lock()
        assert self.jsonFileSaved.set_target_from_file(sourceFile) == False
        assert self.jsonFileSaved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileSaved.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileSaved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileSaved.update({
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
        assert self.jsonFileSaved.targetFilePath == "data/updated.json"
        assert self.jsonFileSaved.targetFileName == "updated.json"
        assert self.jsonFileSaved.targetFileSize == 88
        assert self.jsonFileSaved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileSaved.targetId == 43
        assert self.jsonFileSaved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileSaved(
            storageName="_identity",
            storageAction="save_identity",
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
            event="json file saved_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSaved_identity",
            description="instance of json file saved event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSaved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file saved event_identity",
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
                JsonFileSaved.__init_from_dict__(instance.to_dict()),
                JsonFileSaved.__init_from_json__(instance.to_json()),
                JsonFileSaved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileSaved, FileEvent)
        assert isinstance(self.jsonFileSaved, FileStorageEvent)
        assert isinstance(self.jsonFileSaved, FileSaved)
        assert isinstance(self.jsonFileSaved, JsonFileEvent)
        assert isinstance(self.jsonFileSaved, JsonFileStorageEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileSaved.set_target_from_file, self.jsonFileSaved.set_target_from_instance):
            self.jsonFileSaved.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileSaved.targetClassUuid == sourceFile.uuid
            assert self.jsonFileSaved.targetFilePath == sourceFile.filePath
            assert self.jsonFileSaved.targetJsonIsValid == True
            assert self.jsonFileSaved.targetJsonRootType == "object"
            assert self.jsonFileSaved.targetJsonLength == 2

            checksum = self.jsonFileSaved.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileSaved.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileSaved()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileSaved(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileSaved(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileSaved(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileSaved, attrName, newValue)
            assert getattr(self.jsonFileSaved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileSaved, attrName, badValue)

            assert getattr(self.jsonFileSaved, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileSaved, attrName)
            assert getattr(self.jsonFileSaved, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileSaved, f"_{attrName}", badValue)
            assert getattr(self.jsonFileSaved, f"check_{attrName}_conformity")() == False
            assert self.jsonFileSaved.check_attributes_conformity() == False
            assert self.jsonFileSaved.to_dict() == {}
            assert str(self.jsonFileSaved) == "class not conform"

            setattr(self.jsonFileSaved, f"_{attrName}", goodValue)
            assert self.jsonFileSaved.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileSaved.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileSaved.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileSaved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileSaved
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileSaved.to_dict()
        checksum = self.jsonFileSaved.checksum

        assert self.jsonFileSaved.update("not_a_dict") == False
        assert self.jsonFileSaved.update({"unknownKey": 1}) == False
        assert self.jsonFileSaved.from_dict("not_a_dict") == False
        assert self.jsonFileSaved.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileSaved.checksum == checksum

        with mock.patch.object(FileSaved, "to_dict", return_value=False):
            assert self.jsonFileSaved.to_dict() == {}
        with mock.patch.object(FileSaved, "from_dict", return_value=False):
            assert self.jsonFileSaved.from_dict(data) == False
        with mock.patch.object(FileSaved, "check_attributes_conformity", return_value=False):
            assert self.jsonFileSaved.check_attributes_conformity() == False

        self.jsonFileSaved.lock()
        assert self.jsonFileSaved.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileSaved.from_dict(data) == False
