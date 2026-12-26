"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileRegistered import *

class Test_jsonConfigFileRegistered_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileRegistered

            attribute:
                jsonConfigFileRegistered: class to test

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
        self.jsonConfigFileRegistered = JsonConfigFileRegistered(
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
            event="json config file registered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileRegistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileRegistered",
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
        assert isinstance(self.jsonConfigFileRegistered, JsonConfigFileRegistered)
        assert isinstance(self.jsonConfigFileRegistered, FileStorageEvent)
        assert isinstance(self.jsonConfigFileRegistered, ClassStorageEvent)
        assert isinstance(self.jsonConfigFileRegistered, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileRegistered, ClassEvent)
        assert isinstance(self.jsonConfigFileRegistered, Event)
        assert isinstance(self.jsonConfigFileRegistered, MainClass)
        assert isinstance(self.jsonConfigFileRegistered, Exception)

        assert self.jsonConfigFileRegistered.id == 1
        assert self.jsonConfigFileRegistered.storageName == "memory_registry"
        assert self.jsonConfigFileRegistered.storageAction == "register"
        assert self.jsonConfigFileRegistered.targetFilePath == "data/report.json"
        assert self.jsonConfigFileRegistered.targetFileName == "report.json"
        assert self.jsonConfigFileRegistered.targetFileSize == 100
        assert self.jsonConfigFileRegistered.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileRegistered.targetId == 42
        assert self.jsonConfigFileRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileRegistered.eventType == "jsonConfigFileStorageEvent"
        assert self.jsonConfigFileRegistered.event == "json config file registered"
        assert self.jsonConfigFileRegistered.classType == "JsonConfigFileRegistered"
        assert self.jsonConfigFileRegistered.className == "JsonConfigFileRegistered"
        assert self.jsonConfigFileRegistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileRegistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "register"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileStorageEvent"
        assert defaultEvt.event == "json config file registered"
        assert defaultEvt.classType == "JsonConfigFileRegistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileRegistered):
            raise defaultEvt
        with self.assertRaises(FileStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonConfigFileRegistered(storageName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileRegistered(storageAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileRegistered(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileRegistered.to_dict()
        createdEvent = JsonConfigFileRegistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileRegistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileRegistered.to_json()
        createdEvent = JsonConfigFileRegistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileRegistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileRegistered.to_bytes()
        createdEvent = JsonConfigFileRegistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileRegistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileRegistered.set_target_from_file, self.jsonConfigFileRegistered.set_target_from_instance):
            self.jsonConfigFileRegistered.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileRegistered.targetId == 55
            assert self.jsonConfigFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileRegistered.targetClassName == "CustomFile"
            assert self.jsonConfigFileRegistered.targetClassId == 12
            assert self.jsonConfigFileRegistered.targetClassCode == 0x120
            assert self.jsonConfigFileRegistered.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileRegistered.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileRegistered.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileRegistered.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileRegistered.targetId == 55
            assert self.jsonConfigFileRegistered.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileRegistered.lock()
        assert self.jsonConfigFileRegistered.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileRegistered.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileRegistered.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileRegistered.update({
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
        assert self.jsonConfigFileRegistered.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileRegistered.targetFileName == "updated.json"
        assert self.jsonConfigFileRegistered.targetFileSize == 88
        assert self.jsonConfigFileRegistered.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileRegistered.targetId == 43
        assert self.jsonConfigFileRegistered.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileRegistered(
            storageName="_identity",
            storageAction="register_identity",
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
            event="json config file registered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRegistered_identity",
            description="instance of json config file registered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRegistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file registered event_identity",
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
                JsonConfigFileRegistered.__init_from_dict__(instance.to_dict()),
                JsonConfigFileRegistered.__init_from_json__(instance.to_json()),
                JsonConfigFileRegistered.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileRegistered, FileEvent)
        assert isinstance(self.jsonConfigFileRegistered, FileStorageEvent)
        assert isinstance(self.jsonConfigFileRegistered, FileRegistered)
        assert isinstance(self.jsonConfigFileRegistered, JsonFileEvent)
        assert isinstance(self.jsonConfigFileRegistered, JsonFileStorageEvent)
        assert isinstance(self.jsonConfigFileRegistered, JsonFileRegistered)
        assert isinstance(self.jsonConfigFileRegistered, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileRegistered, ConfigFileStorageEvent)
        assert isinstance(self.jsonConfigFileRegistered, ConfigFileRegistered)
        assert isinstance(self.jsonConfigFileRegistered, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileRegistered, JsonConfigFileStorageEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileRegistered.set_target_from_file, self.jsonConfigFileRegistered.set_target_from_instance):
            self.jsonConfigFileRegistered.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileRegistered.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileRegistered.targetJsonIsValid == True
            assert self.jsonConfigFileRegistered.targetJsonRootType == "object"
            assert self.jsonConfigFileRegistered.targetJsonLength == 2

            checksum = self.jsonConfigFileRegistered.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileRegistered.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileRegistered()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileRegistered(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileRegistered(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileRegistered(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileRegistered, attrName, newValue)
            assert getattr(self.jsonConfigFileRegistered, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileRegistered, attrName, badValue)

            assert getattr(self.jsonConfigFileRegistered, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileRegistered, attrName)
            assert getattr(self.jsonConfigFileRegistered, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileRegistered, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileRegistered, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileRegistered.check_attributes_conformity() == False
            assert self.jsonConfigFileRegistered.to_dict() == {}
            assert str(self.jsonConfigFileRegistered) == "class not conform"

            setattr(self.jsonConfigFileRegistered, f"_{attrName}", goodValue)
            assert self.jsonConfigFileRegistered.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileRegistered.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileRegistered.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileRegistered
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

        for setTarget in (self.jsonConfigFileRegistered.set_target_from_file, self.jsonConfigFileRegistered.set_target_from_instance):
            self.jsonConfigFileRegistered.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileRegistered.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileRegistered.targetConfigIsValid == True
            assert self.jsonConfigFileRegistered.targetConfigFormat == "json"
            assert self.jsonConfigFileRegistered.targetConfigIsComplete == True

            checksum = self.jsonConfigFileRegistered.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileRegistered.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileRegistered()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileRegistered(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileRegistered(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileRegistered(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileRegistered, attrName, newValue)
            assert getattr(self.jsonConfigFileRegistered, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileRegistered, attrName, badValue)

            assert getattr(self.jsonConfigFileRegistered, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileRegistered, attrName)
            assert getattr(self.jsonConfigFileRegistered, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileRegistered, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileRegistered, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileRegistered.check_attributes_conformity() == False
            assert self.jsonConfigFileRegistered.to_dict() == {}
            assert str(self.jsonConfigFileRegistered) == "class not conform"

            setattr(self.jsonConfigFileRegistered, f"_{attrName}", goodValue)
            assert self.jsonConfigFileRegistered.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileRegistered.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileRegistered.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileRegistered
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileRegistered.to_dict()
        checksum = self.jsonConfigFileRegistered.checksum

        assert self.jsonConfigFileRegistered.update("not_a_dict") == False
        assert self.jsonConfigFileRegistered.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileRegistered.from_dict("not_a_dict") == False
        assert self.jsonConfigFileRegistered.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileRegistered.checksum == checksum

        with mock.patch.object(JsonFileRegistered, "to_dict", return_value=False):
            assert self.jsonConfigFileRegistered.to_dict() == {}
        with mock.patch.object(JsonFileRegistered, "from_dict", return_value=False):
            assert self.jsonConfigFileRegistered.from_dict(data) == False
        with mock.patch.object(JsonFileRegistered, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileRegistered.check_attributes_conformity() == False

        self.jsonConfigFileRegistered.lock()
        assert self.jsonConfigFileRegistered.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileRegistered.from_dict(data) == False