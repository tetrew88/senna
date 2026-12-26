"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileStorageEvent import *

class Test_jsonConfigFileStorageEvent_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileStorageEvent

            attribute:
                jsonConfigFileStorageEvent: class to test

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
        self.jsonConfigFileStorageEvent = JsonConfigFileStorageEvent(
            id=1,
            storageName="memory_registry",
            storageAction="register",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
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
            eventType="jsonConfigFileStorageEvent",
            event="json config file storage event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileStorageEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileStorageEvent",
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
        assert isinstance(self.jsonConfigFileStorageEvent, JsonConfigFileStorageEvent)
        assert isinstance(self.jsonConfigFileStorageEvent, ClassStorageEvent)
        assert isinstance(self.jsonConfigFileStorageEvent, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileStorageEvent, ClassEvent)
        assert isinstance(self.jsonConfigFileStorageEvent, Event)
        assert isinstance(self.jsonConfigFileStorageEvent, MainClass)
        assert isinstance(self.jsonConfigFileStorageEvent, Exception)

        assert self.jsonConfigFileStorageEvent.id == 1
        assert self.jsonConfigFileStorageEvent.storageName == "memory_registry"
        assert self.jsonConfigFileStorageEvent.storageAction == "register"
        assert self.jsonConfigFileStorageEvent.targetFilePath == "data/report.json"
        assert self.jsonConfigFileStorageEvent.targetFileName == "report.json"
        assert self.jsonConfigFileStorageEvent.targetFileSize == 100
        assert self.jsonConfigFileStorageEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileStorageEvent.targetId == 42
        assert self.jsonConfigFileStorageEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileStorageEvent.eventType == "jsonConfigFileStorageEvent"
        assert self.jsonConfigFileStorageEvent.classType == "JsonConfigFileStorageEvent"
        assert self.jsonConfigFileStorageEvent.className == "JsonConfigFileStorageEvent"
        assert self.jsonConfigFileStorageEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonConfigFileStorageEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.storageName == ""
        assert defaultEvent.storageAction == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonConfigFileStorageEvent"
        assert defaultEvent.event == "json config file storage event"
        assert defaultEvent.classType == "JsonConfigFileStorageEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonConfigFileStorageEvent):
            raise defaultEvent
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvent
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent(storageName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent(storageAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileStorageEvent.to_dict()
        createdEvent = JsonConfigFileStorageEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == validDict["storageName"]
        assert createdEvent.storageAction == validDict["storageAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileStorageEvent.__init_from_dict__({"storageName": "sqlite"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileStorageEvent.to_json()
        createdEvent = JsonConfigFileStorageEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileStorageEvent)
        assert createdEvent.storageName == self.jsonConfigFileStorageEvent.storageName
        assert createdEvent.storageAction == self.jsonConfigFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileStorageEvent.__init_from_json__(json.dumps({"storageName": "sqlite"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileStorageEvent.to_bytes()
        createdEvent = JsonConfigFileStorageEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileStorageEvent)
        assert createdEvent.storageName == self.jsonConfigFileStorageEvent.storageName
        assert createdEvent.storageAction == self.jsonConfigFileStorageEvent.storageAction
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileStorageEvent.__init_from_bytes__(json.dumps({"storageName": "sqlite"}).encode(BYTES_ENCODING))

    ###properties###
    def test_storageName(self):
        assert self.jsonConfigFileStorageEvent.storageName == "memory_registry"

    def test_storageName_setter(self):
        self.jsonConfigFileStorageEvent.storageName = "sqlite_db"
        assert self.jsonConfigFileStorageEvent.storageName == "sqlite_db"

        self.jsonConfigFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileStorageEvent.storageName = "blocked"
        self.jsonConfigFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileStorageEvent.storageName = 123

    def test_storageAction(self):
        assert self.jsonConfigFileStorageEvent.storageAction == "register"

    def test_storageAction_setter(self):
        self.jsonConfigFileStorageEvent.storageAction = "save"
        assert self.jsonConfigFileStorageEvent.storageAction == "save"

        self.jsonConfigFileStorageEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileStorageEvent.storageAction = "blocked"
        self.jsonConfigFileStorageEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileStorageEvent.storageAction = 123

    ###methods###
    """check methods"""
    def test_check_storageName_conformity(self):
        assert self.jsonConfigFileStorageEvent.check_storageName_conformity() == True
        with mock.patch.object(self.jsonConfigFileStorageEvent, "_storageName", new=123):
            assert self.jsonConfigFileStorageEvent.check_storageName_conformity() == False

    def test_check_storageAction_conformity(self):
        assert self.jsonConfigFileStorageEvent.check_storageAction_conformity() == True
        with mock.patch.object(self.jsonConfigFileStorageEvent, "_storageAction", new=123):
            assert self.jsonConfigFileStorageEvent.check_storageAction_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonConfigFileStorageEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileStorageEvent.check_attributes_conformity() == False

        with patch.object(self.jsonConfigFileStorageEvent, 'check_storageName_conformity', return_value=False):
            assert self.jsonConfigFileStorageEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "storageName": "redis_cache",
            "storageAction": "load",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonConfigFileStorageEvent.update(updateData) == True
        assert self.jsonConfigFileStorageEvent.id == 99
        assert self.jsonConfigFileStorageEvent.storageName == "redis_cache"
        assert self.jsonConfigFileStorageEvent.storageAction == "load"
        assert self.jsonConfigFileStorageEvent.targetId == 88

        assert self.jsonConfigFileStorageEvent.update(False) == False
        assert self.jsonConfigFileStorageEvent.update({"unknownOnly": 123}) == False

        self.jsonConfigFileStorageEvent._readOnly = True
        assert self.jsonConfigFileStorageEvent.update(updateData) == False
        self.jsonConfigFileStorageEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonConfigFileStorageEvent.to_dict()
        assert data["id"] == 1
        assert data["storageName"] == "memory_registry"
        assert data["storageAction"] == "register"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonConfigFileStorageEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonConfigFileStorageEvent, 'check_conformity', return_value=False):
            assert self.jsonConfigFileStorageEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonConfigFileStorageEvent.to_dict()
        data["storageName"] = "file_store"
        data["storageAction"] = "save"
        assert self.jsonConfigFileStorageEvent.from_dict(data) == True
        assert self.jsonConfigFileStorageEvent.storageName == "file_store"
        assert self.jsonConfigFileStorageEvent.storageAction == "save"

        assert self.jsonConfigFileStorageEvent.from_dict(False) == False
        assert self.jsonConfigFileStorageEvent.from_dict({"bad": "dict"}) == False

        self.jsonConfigFileStorageEvent._readOnly = True
        assert self.jsonConfigFileStorageEvent.from_dict(data) == False
        self.jsonConfigFileStorageEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonConfigFileStorageEvent)
        assert "id: 1" in strOutput
        assert "storageName: memory_registry" in strOutput
        assert "storageAction: register" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonConfigFileStorageEvent, 'check_conformity', return_value=False):
            assert str(self.jsonConfigFileStorageEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonConfigFileStorageEvent.set_target_from_file, self.jsonConfigFileStorageEvent.set_target_from_instance):
            self.jsonConfigFileStorageEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileStorageEvent.targetId == 55
            assert self.jsonConfigFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileStorageEvent.targetClassName == "CustomFile"
            assert self.jsonConfigFileStorageEvent.targetClassId == 12
            assert self.jsonConfigFileStorageEvent.targetClassCode == 0x120
            assert self.jsonConfigFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileStorageEvent.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileStorageEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileStorageEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileStorageEvent.targetId == 55
            assert self.jsonConfigFileStorageEvent.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileStorageEvent.lock()
        assert self.jsonConfigFileStorageEvent.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileStorageEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileStorageEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileStorageEvent.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonConfigFileStorageEvent.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileStorageEvent.targetFileName == "updated.json"
        assert self.jsonConfigFileStorageEvent.targetFileSize == 88
        assert self.jsonConfigFileStorageEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileStorageEvent.targetId == 43
        assert self.jsonConfigFileStorageEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonConfigFileStorageEvent, attrName, new=badValue):
                assert self.jsonConfigFileStorageEvent.check_attributes_conformity() == False
                assert self.jsonConfigFileStorageEvent.to_dict() == {}
                assert str(self.jsonConfigFileStorageEvent) == "class not conform"

        with patch.object(ClassStorageEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileStorageEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonConfigFileStorageEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileStorageEvent(
            storageName="_identity",
            storageAction="_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="json config file storage event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStorageEvent_identity",
            description="instance of json config file storage event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStorageEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file storage event_identity",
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
                JsonConfigFileStorageEvent.__init_from_dict__(instance.to_dict()),
                JsonConfigFileStorageEvent.__init_from_json__(instance.to_json()),
                JsonConfigFileStorageEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileStorageEvent, FileEvent)
        assert isinstance(self.jsonConfigFileStorageEvent, FileStorageEvent)
        assert isinstance(self.jsonConfigFileStorageEvent, JsonFileEvent)
        assert isinstance(self.jsonConfigFileStorageEvent, JsonFileStorageEvent)
        assert isinstance(self.jsonConfigFileStorageEvent, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileStorageEvent, ConfigFileStorageEvent)
        assert isinstance(self.jsonConfigFileStorageEvent, JsonConfigFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileStorageEvent.set_target_from_file, self.jsonConfigFileStorageEvent.set_target_from_instance):
            self.jsonConfigFileStorageEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileStorageEvent.targetJsonIsValid == True
            assert self.jsonConfigFileStorageEvent.targetJsonRootType == "object"
            assert self.jsonConfigFileStorageEvent.targetJsonLength == 2

            checksum = self.jsonConfigFileStorageEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileStorageEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileStorageEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileStorageEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileStorageEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileStorageEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileStorageEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileStorageEvent, attrName)
            assert getattr(self.jsonConfigFileStorageEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileStorageEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileStorageEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileStorageEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileStorageEvent.to_dict() == {}
            assert str(self.jsonConfigFileStorageEvent) == "class not conform"

            setattr(self.jsonConfigFileStorageEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileStorageEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileStorageEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileStorageEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileStorageEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileStorageEvent.set_target_from_file, self.jsonConfigFileStorageEvent.set_target_from_instance):
            self.jsonConfigFileStorageEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileStorageEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileStorageEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileStorageEvent.targetConfigIsValid == True
            assert self.jsonConfigFileStorageEvent.targetConfigFormat == "json"
            assert self.jsonConfigFileStorageEvent.targetConfigIsComplete == True

            checksum = self.jsonConfigFileStorageEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileStorageEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileStorageEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileStorageEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileStorageEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileStorageEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileStorageEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileStorageEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileStorageEvent, attrName)
            assert getattr(self.jsonConfigFileStorageEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileStorageEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileStorageEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileStorageEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileStorageEvent.to_dict() == {}
            assert str(self.jsonConfigFileStorageEvent) == "class not conform"

            setattr(self.jsonConfigFileStorageEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileStorageEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileStorageEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileStorageEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileStorageEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileStorageEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileStorageEvent.to_dict()
        checksum = self.jsonConfigFileStorageEvent.checksum

        assert self.jsonConfigFileStorageEvent.update("not_a_dict") == False
        assert self.jsonConfigFileStorageEvent.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileStorageEvent.from_dict("not_a_dict") == False
        assert self.jsonConfigFileStorageEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileStorageEvent.checksum == checksum

        with mock.patch.object(JsonFileStorageEvent, "to_dict", return_value=False):
            assert self.jsonConfigFileStorageEvent.to_dict() == {}
        with mock.patch.object(JsonFileStorageEvent, "from_dict", return_value=False):
            assert self.jsonConfigFileStorageEvent.from_dict(data) == False
        with mock.patch.object(JsonFileStorageEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileStorageEvent.check_attributes_conformity() == False

        self.jsonConfigFileStorageEvent.lock()
        assert self.jsonConfigFileStorageEvent.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileStorageEvent.from_dict(data) == False