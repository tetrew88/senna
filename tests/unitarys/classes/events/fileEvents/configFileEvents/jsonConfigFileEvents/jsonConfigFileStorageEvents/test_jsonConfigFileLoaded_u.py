"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileLoaded import *

class Test_jsonConfigFileLoaded_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileLoaded

            attribute:
                jsonConfigFileLoaded: class to test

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
        self.jsonConfigFileLoaded = JsonConfigFileLoaded(
            id=1,
            storageName="sqlite_store",
            storageAction="load",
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
            event="json config file loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileLoaded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileLoaded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLoadedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonConfigFileLoaded, JsonConfigFileLoaded)
        assert isinstance(self.jsonConfigFileLoaded, FileStorageEvent)
        assert isinstance(self.jsonConfigFileLoaded, ClassStorageEvent)
        assert isinstance(self.jsonConfigFileLoaded, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileLoaded, ClassEvent)
        assert isinstance(self.jsonConfigFileLoaded, Event)
        assert isinstance(self.jsonConfigFileLoaded, MainClass)
        assert isinstance(self.jsonConfigFileLoaded, Exception)

        assert self.jsonConfigFileLoaded.id == 1
        assert self.jsonConfigFileLoaded.storageName == "sqlite_store"
        assert self.jsonConfigFileLoaded.storageAction == "load"
        assert self.jsonConfigFileLoaded.targetFilePath == "data/report.json"
        assert self.jsonConfigFileLoaded.targetFileName == "report.json"
        assert self.jsonConfigFileLoaded.targetFileSize == 100
        assert self.jsonConfigFileLoaded.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileLoaded.targetId == 42
        assert self.jsonConfigFileLoaded.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileLoaded.eventType == "jsonConfigFileStorageEvent"
        assert self.jsonConfigFileLoaded.event == "json config file loaded"
        assert self.jsonConfigFileLoaded.classType == "JsonConfigFileLoaded"
        assert self.jsonConfigFileLoaded.className == "JsonConfigFileLoaded"
        assert self.jsonConfigFileLoaded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileLoaded(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "load"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileStorageEvent"
        assert defaultEvt.event == "json config file loaded"
        assert defaultEvt.classType == "JsonConfigFileLoaded"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileLoaded):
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
            JsonConfigFileLoaded(storageName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileLoaded(storageAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileLoaded(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileLoaded.to_dict()
        createdEvent = JsonConfigFileLoaded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileLoaded)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileLoaded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileLoaded.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileLoaded.to_json()
        createdEvent = JsonConfigFileLoaded.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileLoaded)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileLoaded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileLoaded.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileLoaded.to_bytes()
        createdEvent = JsonConfigFileLoaded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileLoaded)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileLoaded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileLoaded.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileLoaded.set_target_from_file, self.jsonConfigFileLoaded.set_target_from_instance):
            self.jsonConfigFileLoaded.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileLoaded.targetId == 55
            assert self.jsonConfigFileLoaded.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileLoaded.targetClassName == "CustomFile"
            assert self.jsonConfigFileLoaded.targetClassId == 12
            assert self.jsonConfigFileLoaded.targetClassCode == 0x120
            assert self.jsonConfigFileLoaded.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileLoaded.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileLoaded.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileLoaded.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileLoaded.targetId == 55
            assert self.jsonConfigFileLoaded.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileLoaded.lock()
        assert self.jsonConfigFileLoaded.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileLoaded.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileLoaded.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileLoaded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileLoaded.update({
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
        assert self.jsonConfigFileLoaded.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileLoaded.targetFileName == "updated.json"
        assert self.jsonConfigFileLoaded.targetFileSize == 88
        assert self.jsonConfigFileLoaded.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileLoaded.targetId == 43
        assert self.jsonConfigFileLoaded.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileLoaded(
            storageName="_identity",
            storageAction="load_identity",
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
            event="json config file loaded_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLoaded_identity",
            description="instance of json config file loaded event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLoaded_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file loaded event_identity",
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
                JsonConfigFileLoaded.__init_from_dict__(instance.to_dict()),
                JsonConfigFileLoaded.__init_from_json__(instance.to_json()),
                JsonConfigFileLoaded.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileLoaded, FileEvent)
        assert isinstance(self.jsonConfigFileLoaded, FileStorageEvent)
        assert isinstance(self.jsonConfigFileLoaded, FileLoaded)
        assert isinstance(self.jsonConfigFileLoaded, JsonFileEvent)
        assert isinstance(self.jsonConfigFileLoaded, JsonFileStorageEvent)
        assert isinstance(self.jsonConfigFileLoaded, JsonFileLoaded)
        assert isinstance(self.jsonConfigFileLoaded, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileLoaded, ConfigFileStorageEvent)
        assert isinstance(self.jsonConfigFileLoaded, ConfigFileLoaded)
        assert isinstance(self.jsonConfigFileLoaded, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileLoaded, JsonConfigFileStorageEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileLoaded.set_target_from_file, self.jsonConfigFileLoaded.set_target_from_instance):
            self.jsonConfigFileLoaded.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileLoaded.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileLoaded.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileLoaded.targetJsonIsValid == True
            assert self.jsonConfigFileLoaded.targetJsonRootType == "object"
            assert self.jsonConfigFileLoaded.targetJsonLength == 2

            checksum = self.jsonConfigFileLoaded.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileLoaded.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileLoaded()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileLoaded(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileLoaded(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileLoaded(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileLoaded, attrName, newValue)
            assert getattr(self.jsonConfigFileLoaded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileLoaded, attrName, badValue)

            assert getattr(self.jsonConfigFileLoaded, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileLoaded, attrName)
            assert getattr(self.jsonConfigFileLoaded, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileLoaded, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileLoaded, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileLoaded.check_attributes_conformity() == False
            assert self.jsonConfigFileLoaded.to_dict() == {}
            assert str(self.jsonConfigFileLoaded) == "class not conform"

            setattr(self.jsonConfigFileLoaded, f"_{attrName}", goodValue)
            assert self.jsonConfigFileLoaded.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileLoaded.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileLoaded.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileLoaded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileLoaded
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

        for setTarget in (self.jsonConfigFileLoaded.set_target_from_file, self.jsonConfigFileLoaded.set_target_from_instance):
            self.jsonConfigFileLoaded.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileLoaded.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileLoaded.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileLoaded.targetConfigIsValid == True
            assert self.jsonConfigFileLoaded.targetConfigFormat == "json"
            assert self.jsonConfigFileLoaded.targetConfigIsComplete == True

            checksum = self.jsonConfigFileLoaded.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileLoaded.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileLoaded()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileLoaded(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileLoaded(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileLoaded(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileLoaded, attrName, newValue)
            assert getattr(self.jsonConfigFileLoaded, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileLoaded, attrName, badValue)

            assert getattr(self.jsonConfigFileLoaded, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileLoaded, attrName)
            assert getattr(self.jsonConfigFileLoaded, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileLoaded, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileLoaded, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileLoaded.check_attributes_conformity() == False
            assert self.jsonConfigFileLoaded.to_dict() == {}
            assert str(self.jsonConfigFileLoaded) == "class not conform"

            setattr(self.jsonConfigFileLoaded, f"_{attrName}", goodValue)
            assert self.jsonConfigFileLoaded.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileLoaded.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileLoaded.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileLoaded(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileLoaded
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileLoaded.to_dict()
        checksum = self.jsonConfigFileLoaded.checksum

        assert self.jsonConfigFileLoaded.update("not_a_dict") == False
        assert self.jsonConfigFileLoaded.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileLoaded.from_dict("not_a_dict") == False
        assert self.jsonConfigFileLoaded.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileLoaded.checksum == checksum

        with mock.patch.object(JsonFileLoaded, "to_dict", return_value=False):
            assert self.jsonConfigFileLoaded.to_dict() == {}
        with mock.patch.object(JsonFileLoaded, "from_dict", return_value=False):
            assert self.jsonConfigFileLoaded.from_dict(data) == False
        with mock.patch.object(JsonFileLoaded, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileLoaded.check_attributes_conformity() == False

        self.jsonConfigFileLoaded.lock()
        assert self.jsonConfigFileLoaded.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileLoaded.from_dict(data) == False