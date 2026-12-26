"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileSaved import *

class Test_jsonConfigFileSaved_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileSaved

            attribute:
                jsonConfigFileSaved: class to test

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
        self.jsonConfigFileSaved = JsonConfigFileSaved(
            id=1,
            storageName="sqlite_store",
            storageAction="save",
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
            event="json config file saved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileSaved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileSaved",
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
        assert isinstance(self.jsonConfigFileSaved, JsonConfigFileSaved)
        assert isinstance(self.jsonConfigFileSaved, FileStorageEvent)
        assert isinstance(self.jsonConfigFileSaved, ClassStorageEvent)
        assert isinstance(self.jsonConfigFileSaved, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileSaved, ClassEvent)
        assert isinstance(self.jsonConfigFileSaved, Event)
        assert isinstance(self.jsonConfigFileSaved, MainClass)
        assert isinstance(self.jsonConfigFileSaved, Exception)

        assert self.jsonConfigFileSaved.id == 1
        assert self.jsonConfigFileSaved.storageName == "sqlite_store"
        assert self.jsonConfigFileSaved.storageAction == "save"
        assert self.jsonConfigFileSaved.targetFilePath == "data/report.json"
        assert self.jsonConfigFileSaved.targetFileName == "report.json"
        assert self.jsonConfigFileSaved.targetFileSize == 100
        assert self.jsonConfigFileSaved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileSaved.targetId == 42
        assert self.jsonConfigFileSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileSaved.eventType == "jsonConfigFileStorageEvent"
        assert self.jsonConfigFileSaved.event == "json config file saved"
        assert self.jsonConfigFileSaved.classType == "JsonConfigFileSaved"
        assert self.jsonConfigFileSaved.className == "JsonConfigFileSaved"
        assert self.jsonConfigFileSaved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileSaved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "save"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileStorageEvent"
        assert defaultEvt.event == "json config file saved"
        assert defaultEvt.classType == "JsonConfigFileSaved"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileSaved):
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
            JsonConfigFileSaved(storageName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSaved(storageAction=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSaved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileSaved.to_dict()
        createdEvent = JsonConfigFileSaved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileSaved)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileSaved.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileSaved.to_json()
        createdEvent = JsonConfigFileSaved.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileSaved)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileSaved.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileSaved.to_bytes()
        createdEvent = JsonConfigFileSaved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileSaved)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileSaved.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonConfigFileSaved.set_target_from_file, self.jsonConfigFileSaved.set_target_from_instance):
            self.jsonConfigFileSaved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileSaved.targetId == 55
            assert self.jsonConfigFileSaved.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileSaved.targetClassName == "CustomFile"
            assert self.jsonConfigFileSaved.targetClassId == 12
            assert self.jsonConfigFileSaved.targetClassCode == 0x120
            assert self.jsonConfigFileSaved.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileSaved.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileSaved.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileSaved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileSaved.targetId == 55
            assert self.jsonConfigFileSaved.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileSaved.lock()
        assert self.jsonConfigFileSaved.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileSaved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileSaved.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileSaved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileSaved.update({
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
        assert self.jsonConfigFileSaved.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileSaved.targetFileName == "updated.json"
        assert self.jsonConfigFileSaved.targetFileSize == 88
        assert self.jsonConfigFileSaved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileSaved.targetId == 43
        assert self.jsonConfigFileSaved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileSaved(
            storageName="_identity",
            storageAction="save_identity",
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
            event="json config file saved_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSaved_identity",
            description="instance of json config file saved event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSaved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file saved event_identity",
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
                JsonConfigFileSaved.__init_from_dict__(instance.to_dict()),
                JsonConfigFileSaved.__init_from_json__(instance.to_json()),
                JsonConfigFileSaved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileSaved, FileEvent)
        assert isinstance(self.jsonConfigFileSaved, FileStorageEvent)
        assert isinstance(self.jsonConfigFileSaved, FileSaved)
        assert isinstance(self.jsonConfigFileSaved, JsonFileEvent)
        assert isinstance(self.jsonConfigFileSaved, JsonFileStorageEvent)
        assert isinstance(self.jsonConfigFileSaved, JsonFileSaved)
        assert isinstance(self.jsonConfigFileSaved, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileSaved, ConfigFileStorageEvent)
        assert isinstance(self.jsonConfigFileSaved, ConfigFileSaved)
        assert isinstance(self.jsonConfigFileSaved, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileSaved, JsonConfigFileStorageEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileSaved.set_target_from_file, self.jsonConfigFileSaved.set_target_from_instance):
            self.jsonConfigFileSaved.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileSaved.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileSaved.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileSaved.targetJsonIsValid == True
            assert self.jsonConfigFileSaved.targetJsonRootType == "object"
            assert self.jsonConfigFileSaved.targetJsonLength == 2

            checksum = self.jsonConfigFileSaved.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileSaved.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileSaved()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileSaved(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileSaved(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSaved(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileSaved, attrName, newValue)
            assert getattr(self.jsonConfigFileSaved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileSaved, attrName, badValue)

            assert getattr(self.jsonConfigFileSaved, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileSaved, attrName)
            assert getattr(self.jsonConfigFileSaved, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileSaved, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileSaved, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileSaved.check_attributes_conformity() == False
            assert self.jsonConfigFileSaved.to_dict() == {}
            assert str(self.jsonConfigFileSaved) == "class not conform"

            setattr(self.jsonConfigFileSaved, f"_{attrName}", goodValue)
            assert self.jsonConfigFileSaved.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileSaved.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileSaved.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileSaved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileSaved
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

        for setTarget in (self.jsonConfigFileSaved.set_target_from_file, self.jsonConfigFileSaved.set_target_from_instance):
            self.jsonConfigFileSaved.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileSaved.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileSaved.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileSaved.targetConfigIsValid == True
            assert self.jsonConfigFileSaved.targetConfigFormat == "json"
            assert self.jsonConfigFileSaved.targetConfigIsComplete == True

            checksum = self.jsonConfigFileSaved.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileSaved.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileSaved()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileSaved(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileSaved(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSaved(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileSaved, attrName, newValue)
            assert getattr(self.jsonConfigFileSaved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileSaved, attrName, badValue)

            assert getattr(self.jsonConfigFileSaved, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileSaved, attrName)
            assert getattr(self.jsonConfigFileSaved, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileSaved, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileSaved, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileSaved.check_attributes_conformity() == False
            assert self.jsonConfigFileSaved.to_dict() == {}
            assert str(self.jsonConfigFileSaved) == "class not conform"

            setattr(self.jsonConfigFileSaved, f"_{attrName}", goodValue)
            assert self.jsonConfigFileSaved.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileSaved.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileSaved.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileSaved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileSaved
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileSaved.to_dict()
        checksum = self.jsonConfigFileSaved.checksum

        assert self.jsonConfigFileSaved.update("not_a_dict") == False
        assert self.jsonConfigFileSaved.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileSaved.from_dict("not_a_dict") == False
        assert self.jsonConfigFileSaved.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileSaved.checksum == checksum

        with mock.patch.object(JsonFileSaved, "to_dict", return_value=False):
            assert self.jsonConfigFileSaved.to_dict() == {}
        with mock.patch.object(JsonFileSaved, "from_dict", return_value=False):
            assert self.jsonConfigFileSaved.from_dict(data) == False
        with mock.patch.object(JsonFileSaved, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileSaved.check_attributes_conformity() == False

        self.jsonConfigFileSaved.lock()
        assert self.jsonConfigFileSaved.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileSaved.from_dict(data) == False