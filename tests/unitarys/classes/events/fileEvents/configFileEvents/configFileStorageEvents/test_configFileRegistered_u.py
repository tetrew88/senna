"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileRegistered import *

class Test_configFileRegistered_u(unittest.TestCase):
    """
        testing class of the ConfigFileRegistered

            attribute:
                configFileRegistered: class to test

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
        self.configFileRegistered = ConfigFileRegistered(
            id=1,
            storageName="memory_registry",
            storageAction="register",
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            targetFileName="report.toml",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileStorageEvent",
            event="config file registered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileRegistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileRegistered",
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
        assert isinstance(self.configFileRegistered, ConfigFileRegistered)
        assert isinstance(self.configFileRegistered, FileStorageEvent)
        assert isinstance(self.configFileRegistered, ClassStorageEvent)
        assert isinstance(self.configFileRegistered, ConfigFileEvent)
        assert isinstance(self.configFileRegistered, ClassEvent)
        assert isinstance(self.configFileRegistered, Event)
        assert isinstance(self.configFileRegistered, MainClass)
        assert isinstance(self.configFileRegistered, Exception)

        assert self.configFileRegistered.id == 1
        assert self.configFileRegistered.storageName == "memory_registry"
        assert self.configFileRegistered.storageAction == "register"
        assert self.configFileRegistered.targetFilePath == "data/report.toml"
        assert self.configFileRegistered.targetFileName == "report.toml"
        assert self.configFileRegistered.targetFileSize == 100
        assert self.configFileRegistered.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileRegistered.targetId == 42
        assert self.configFileRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileRegistered.eventType == "configFileStorageEvent"
        assert self.configFileRegistered.event == "config file registered"
        assert self.configFileRegistered.classType == "ConfigFileRegistered"
        assert self.configFileRegistered.className == "ConfigFileRegistered"
        assert self.configFileRegistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileRegistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "register"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileStorageEvent"
        assert defaultEvt.event == "config file registered"
        assert defaultEvt.classType == "ConfigFileRegistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileRegistered):
            raise defaultEvt
        with self.assertRaises(FileStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ConfigFileRegistered(storageName=123)
        with self.assertRaises(TypeError):
            ConfigFileRegistered(storageAction=123)
        with self.assertRaises(TypeError):
            ConfigFileRegistered(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileRegistered.to_dict()
        createdEvent = ConfigFileRegistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileRegistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileRegistered.to_json()
        createdEvent = ConfigFileRegistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileRegistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileRegistered.to_bytes()
        createdEvent = ConfigFileRegistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileRegistered)
        assert isinstance(createdEvent, FileStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileRegistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = ConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.configFileRegistered.set_target_from_file, self.configFileRegistered.set_target_from_instance):
            self.configFileRegistered.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileRegistered.targetId == 55
            assert self.configFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.configFileRegistered.targetClassName == "CustomFile"
            assert self.configFileRegistered.targetClassId == 12
            assert self.configFileRegistered.targetClassCode == 0x120
            assert self.configFileRegistered.targetFilePath == sourceFile.filePath
            assert self.configFileRegistered.targetFileName == sourceFile.fileName
            assert self.configFileRegistered.targetFileSize == sourceFile.fileSize
            assert self.configFileRegistered.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileRegistered.targetId == 55
            assert self.configFileRegistered.targetFileSize == sourceFile.fileSize

        self.configFileRegistered.lock()
        assert self.configFileRegistered.set_target_from_file(sourceFile) == False
        assert self.configFileRegistered.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileRegistered.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileRegistered.update({
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.configFileRegistered.targetFilePath == "data/updated.toml"
        assert self.configFileRegistered.targetFileName == "updated.toml"
        assert self.configFileRegistered.targetFileSize == 88
        assert self.configFileRegistered.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileRegistered.targetId == 43
        assert self.configFileRegistered.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileRegistered(
            storageName="_identity",
            storageAction="register_identity",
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
            event="config file registered_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRegistered_identity",
            description="instance of config file registered event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRegistered_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file registered event_identity",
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
                ConfigFileRegistered.__init_from_dict__(instance.to_dict()),
                ConfigFileRegistered.__init_from_json__(instance.to_json()),
                ConfigFileRegistered.__init_from_bytes__(instance.to_bytes())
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


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.configFileRegistered, FileEvent)
        assert isinstance(self.configFileRegistered, FileStorageEvent)
        assert isinstance(self.configFileRegistered, FileRegistered)
        assert isinstance(self.configFileRegistered, ConfigFileEvent)
        assert isinstance(self.configFileRegistered, ConfigFileStorageEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileRegistered.set_target_from_file, self.configFileRegistered.set_target_from_instance):
            self.configFileRegistered.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileRegistered.targetClassUuid == sourceFile.uuid
            assert self.configFileRegistered.targetFilePath == sourceFile.filePath
            assert self.configFileRegistered.targetConfigIsValid == True
            assert self.configFileRegistered.targetConfigFormat == "toml"
            assert self.configFileRegistered.targetConfigIsComplete == True

            checksum = self.configFileRegistered.checksum
            assert setTarget(basicFile) == False
            assert self.configFileRegistered.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileRegistered()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileRegistered(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileRegistered(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileRegistered(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileRegistered, attrName, newValue)
            assert getattr(self.configFileRegistered, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileRegistered, attrName, badValue)

            assert getattr(self.configFileRegistered, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileRegistered, attrName)
            assert getattr(self.configFileRegistered, f"check_{attrName}_conformity")() == True

            setattr(self.configFileRegistered, f"_{attrName}", badValue)
            assert getattr(self.configFileRegistered, f"check_{attrName}_conformity")() == False
            assert self.configFileRegistered.check_attributes_conformity() == False
            assert self.configFileRegistered.to_dict() == {}
            assert str(self.configFileRegistered) == "class not conform"

            setattr(self.configFileRegistered, f"_{attrName}", goodValue)
            assert self.configFileRegistered.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileRegistered.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileRegistered.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileRegistered(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileRegistered
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileRegistered.to_dict()
        checksum = self.configFileRegistered.checksum

        assert self.configFileRegistered.update("not_a_dict") == False
        assert self.configFileRegistered.update({"unknownKey": 1}) == False
        assert self.configFileRegistered.from_dict("not_a_dict") == False
        assert self.configFileRegistered.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileRegistered.checksum == checksum

        with mock.patch.object(FileRegistered, "to_dict", return_value=False):
            assert self.configFileRegistered.to_dict() == {}
        with mock.patch.object(FileRegistered, "from_dict", return_value=False):
            assert self.configFileRegistered.from_dict(data) == False
        with mock.patch.object(FileRegistered, "check_attributes_conformity", return_value=False):
            assert self.configFileRegistered.check_attributes_conformity() == False

        self.configFileRegistered.lock()
        assert self.configFileRegistered.update({"targetConfigIsValid": False}) == False
        assert self.configFileRegistered.from_dict(data) == False