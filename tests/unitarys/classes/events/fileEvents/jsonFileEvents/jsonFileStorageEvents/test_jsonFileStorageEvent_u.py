"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileStorageEvent import *

class Test_jsonFileStorageEvent_u(unittest.TestCase):
    """
        testing class of the JsonFileStorageEvent

            attribute:
                jsonFileStorageEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    storageName
                    storageAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_storageName_conformity
                        check_storageAction_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonFileStorageEvent = JsonFileStorageEvent(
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
            event="json file storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileStorageEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileStorageEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStorageEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileStorageEvent, JsonFileStorageEvent)
        assert isinstance(self.jsonFileStorageEvent, ClassStorageEvent)
        assert isinstance(self.jsonFileStorageEvent, JsonFileEvent)
        assert isinstance(self.jsonFileStorageEvent, ClassEvent)
        assert isinstance(self.jsonFileStorageEvent, Event)
        assert isinstance(self.jsonFileStorageEvent, MainClass)
        assert isinstance(self.jsonFileStorageEvent, Exception)

        assert self.jsonFileStorageEvent.id == 1
        assert self.jsonFileStorageEvent.storageName == "memory_registry"
        assert self.jsonFileStorageEvent.storageAction == "register"
        assert self.jsonFileStorageEvent.targetFilePath == "data/report.json"
        assert self.jsonFileStorageEvent.targetFileName == "report.json"
        assert self.jsonFileStorageEvent.targetFileSize == 100
        assert self.jsonFileStorageEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileStorageEvent.targetId == 42
        assert self.jsonFileStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileStorageEvent.eventType == "jsonFileStorageEvent"
        assert self.jsonFileStorageEvent.classType == "JsonFileStorageEvent"
        assert self.jsonFileStorageEvent.className == "JsonFileStorageEvent"
        assert self.jsonFileStorageEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonFileStorageEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.storageName == ""
        assert defaultEvent.storageAction == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonFileStorageEvent"
        assert defaultEvent.event == "json file storage event"
        assert defaultEvent.classType == "JsonFileStorageEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonFileStorageEvent):
            raise defaultEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvent
        with self.assertRaises(JsonFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonFileStorageEvent(storageName=123)
        with self.assertRaises(TypeError):
            JsonFileStorageEvent(storageAction=123)
        with self.assertRaises(TypeError):
            JsonFileStorageEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileStorageEvent.to_dict()
        createdEvent = JsonFileStorageEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == validDict["storageName"]
        assert createdEvent.storageAction == validDict["storageAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileStorageEvent.__init_from_dict__({"storageName": "sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileStorageEvent.to_json()
        createdEvent = JsonFileStorageEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileStorageEvent)
        assert createdEvent.storageName == self.jsonFileStorageEvent.storageName
        assert createdEvent.storageAction == self.jsonFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileStorageEvent.__init_from_json__(json.dumps({"storageName": "sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileStorageEvent.to_bytes()
        createdEvent = JsonFileStorageEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileStorageEvent)
        assert createdEvent.storageName == self.jsonFileStorageEvent.storageName
        assert createdEvent.storageAction == self.jsonFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileStorageEvent.__init_from_bytes__(json.dumps({"storageName": "sqlite"}).encode(BYTES_ENCODING))

    ###properties###
    def test_storageName(self):
        assert self.jsonFileStorageEvent.storageName == "memory_registry"

    def test_storageName_setter(self):
        self.jsonFileStorageEvent.storageName = "sqlite_db"
        assert self.jsonFileStorageEvent.storageName == "sqlite_db"

        self.jsonFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileStorageEvent.storageName = "blocked"
        self.jsonFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileStorageEvent.storageName = 123

    def test_storageAction(self):
        assert self.jsonFileStorageEvent.storageAction == "register"

    def test_storageAction_setter(self):
        self.jsonFileStorageEvent.storageAction = "save"
        assert self.jsonFileStorageEvent.storageAction == "save"

        self.jsonFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileStorageEvent.storageAction = "blocked"
        self.jsonFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileStorageEvent.storageAction = 123

    ###methods###
    """check methods"""
    def test_check_storageName_conformity(self):
        assert self.jsonFileStorageEvent.check_storageName_conformity() == True
        with mock.patch.object(self.jsonFileStorageEvent, "_storageName", new=123):
            assert self.jsonFileStorageEvent.check_storageName_conformity() == False

    def test_check_storageAction_conformity(self):
        assert self.jsonFileStorageEvent.check_storageAction_conformity() == True
        with mock.patch.object(self.jsonFileStorageEvent, "_storageAction", new=123):
            assert self.jsonFileStorageEvent.check_storageAction_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonFileStorageEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileStorageEvent.check_attributes_conformity() == False

        with patch.object(self.jsonFileStorageEvent, 'check_storageName_conformity', return_value=False):
            assert self.jsonFileStorageEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "storageName": "redis_cache",
            "storageAction": "load",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonFileStorageEvent.update(updateData) == True
        assert self.jsonFileStorageEvent.id == 99
        assert self.jsonFileStorageEvent.storageName == "redis_cache"
        assert self.jsonFileStorageEvent.storageAction == "load"
        assert self.jsonFileStorageEvent.targetId == 88

        assert self.jsonFileStorageEvent.update(False) == False
        assert self.jsonFileStorageEvent.update({"unknownOnly": 123}) == False

        self.jsonFileStorageEvent._readOnly = True
        assert self.jsonFileStorageEvent.update(updateData) == False
        self.jsonFileStorageEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileStorageEvent.to_dict()
        assert data["id"] == 1
        assert data["storageName"] == "memory_registry"
        assert data["storageAction"] == "register"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonFileStorageEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonFileStorageEvent, 'check_conformity', return_value=False):
            assert self.jsonFileStorageEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonFileStorageEvent.to_dict()
        data["storageName"] = "file_store"
        data["storageAction"] = "save"
        assert self.jsonFileStorageEvent.from_dict(data) == True
        assert self.jsonFileStorageEvent.storageName == "file_store"
        assert self.jsonFileStorageEvent.storageAction == "save"

        assert self.jsonFileStorageEvent.from_dict(False) == False
        assert self.jsonFileStorageEvent.from_dict({"bad": "dict"}) == False

        self.jsonFileStorageEvent._readOnly = True
        assert self.jsonFileStorageEvent.from_dict(data) == False
        self.jsonFileStorageEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileStorageEvent)
        assert "id: 1" in strOutput
        assert "storageName: memory_registry" in strOutput
        assert "storageAction: register" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonFileStorageEvent, 'check_conformity', return_value=False):
            assert str(self.jsonFileStorageEvent) == "class not conform"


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

        for setTarget in (self.jsonFileStorageEvent.set_target_from_file, self.jsonFileStorageEvent.set_target_from_instance):
            self.jsonFileStorageEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileStorageEvent.targetId == 55
            assert self.jsonFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileStorageEvent.targetClassName == "CustomFile"
            assert self.jsonFileStorageEvent.targetClassId == 12
            assert self.jsonFileStorageEvent.targetClassCode == 0x120
            assert self.jsonFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileStorageEvent.targetFileName == sourceFile.fileName
            assert self.jsonFileStorageEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonFileStorageEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileStorageEvent.targetId == 55
            assert self.jsonFileStorageEvent.targetFileSize == sourceFile.fileSize

        self.jsonFileStorageEvent.lock()
        assert self.jsonFileStorageEvent.set_target_from_file(sourceFile) == False
        assert self.jsonFileStorageEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileStorageEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileStorageEvent.update({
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
        assert self.jsonFileStorageEvent.targetFilePath == "data/updated.json"
        assert self.jsonFileStorageEvent.targetFileName == "updated.json"
        assert self.jsonFileStorageEvent.targetFileSize == 88
        assert self.jsonFileStorageEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileStorageEvent.targetId == 43
        assert self.jsonFileStorageEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonFileStorageEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileStorageEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileStorageEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileStorageEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonFileStorageEvent, attrName, new=badValue):
                assert self.jsonFileStorageEvent.check_attributes_conformity() == False
                assert self.jsonFileStorageEvent.to_dict() == {}
                assert str(self.jsonFileStorageEvent) == "class not conform"

        with patch.object(ClassStorageEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileStorageEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonFileStorageEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileStorageEvent(
            storageName="_identity",
            storageAction="_identity",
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
            event="json file storage event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStorageEvent_identity",
            description="instance of json file storage event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStorageEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file storage event_identity",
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
                JsonFileStorageEvent.__init_from_dict__(instance.to_dict()),
                JsonFileStorageEvent.__init_from_json__(instance.to_json()),
                JsonFileStorageEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileStorageEvent, FileEvent)
        assert isinstance(self.jsonFileStorageEvent, FileStorageEvent)
        assert isinstance(self.jsonFileStorageEvent, JsonFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileStorageEvent.set_target_from_file, self.jsonFileStorageEvent.set_target_from_instance):
            self.jsonFileStorageEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileStorageEvent.targetJsonIsValid == True
            assert self.jsonFileStorageEvent.targetJsonRootType == "object"
            assert self.jsonFileStorageEvent.targetJsonLength == 2

            checksum = self.jsonFileStorageEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileStorageEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileStorageEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileStorageEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileStorageEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileStorageEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileStorageEvent, attrName, newValue)
            assert getattr(self.jsonFileStorageEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileStorageEvent, attrName, badValue)

            assert getattr(self.jsonFileStorageEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileStorageEvent, attrName)
            assert getattr(self.jsonFileStorageEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileStorageEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonFileStorageEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonFileStorageEvent.check_attributes_conformity() == False
            assert self.jsonFileStorageEvent.to_dict() == {}
            assert str(self.jsonFileStorageEvent) == "class not conform"

            setattr(self.jsonFileStorageEvent, f"_{attrName}", goodValue)
            assert self.jsonFileStorageEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileStorageEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileStorageEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileStorageEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileStorageEvent.to_dict()
        checksum = self.jsonFileStorageEvent.checksum

        assert self.jsonFileStorageEvent.update("not_a_dict") == False
        assert self.jsonFileStorageEvent.update({"unknownKey": 1}) == False
        assert self.jsonFileStorageEvent.from_dict("not_a_dict") == False
        assert self.jsonFileStorageEvent.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileStorageEvent.checksum == checksum

        with mock.patch.object(FileStorageEvent, "to_dict", return_value=False):
            assert self.jsonFileStorageEvent.to_dict() == {}
        with mock.patch.object(FileStorageEvent, "from_dict", return_value=False):
            assert self.jsonFileStorageEvent.from_dict(data) == False
        with mock.patch.object(FileStorageEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonFileStorageEvent.check_attributes_conformity() == False

        self.jsonFileStorageEvent.lock()
        assert self.jsonFileStorageEvent.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileStorageEvent.from_dict(data) == False
