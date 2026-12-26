"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileMoved import *

class Test_configFileMoved_u(unittest.TestCase):
    """
        testing class of the ConfigFileMoved

            attribute:
                configFileMoved: class to test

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
        self.configFileMoved = ConfigFileMoved(
            id=1,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            fileAction="move",
            destinationPath="data/archive/report.toml",
            targetFileSize=100,
            targetFileName="report.toml",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileManipulationEvent",
            event="config file moved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileMoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileMoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileMoved, ConfigFileMoved)
        assert isinstance(self.configFileMoved, FileManipulationEvent)
        assert isinstance(self.configFileMoved, FileOperationEvent)
        assert isinstance(self.configFileMoved, ConfigFileEvent)
        assert isinstance(self.configFileMoved, ClassEvent)
        assert isinstance(self.configFileMoved, Event)
        assert isinstance(self.configFileMoved, MainClass)
        assert isinstance(self.configFileMoved, Exception)

        assert self.configFileMoved.id == 1
        assert self.configFileMoved.targetFilePath == "data/report.toml"
        assert self.configFileMoved.fileAction == "move"
        assert self.configFileMoved.destinationPath == "data/archive/report.toml"
        assert self.configFileMoved.targetFileSize == 100
        assert self.configFileMoved.targetFileName == "report.toml"
        assert self.configFileMoved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileMoved.targetId == 42
        assert self.configFileMoved.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileMoved.eventType == "configFileManipulationEvent"
        assert self.configFileMoved.event == "config file moved"
        assert self.configFileMoved.classType == "ConfigFileMoved"
        assert self.configFileMoved.className == "ConfigFileMoved"
        assert self.configFileMoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileMoved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "move"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileManipulationEvent"
        assert defaultEvt.event == "config file moved"
        assert defaultEvt.classType == "ConfigFileMoved"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileMoved):
            raise defaultEvt
        with self.assertRaises(FileManipulationEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ConfigFileMoved(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileMoved(fileAction=123)
        with self.assertRaises(TypeError):
            ConfigFileMoved(destinationPath=123)
        with self.assertRaises(TypeError):
            ConfigFileMoved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileMoved.to_dict()
        createdEvent = ConfigFileMoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.toml"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileMoved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileMoved.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileMoved.to_json()
        createdEvent = ConfigFileMoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.toml"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileMoved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileMoved.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileMoved.to_bytes()
        createdEvent = ConfigFileMoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.toml"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileMoved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileMoved.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileMoved.set_target_from_file, self.configFileMoved.set_target_from_instance):
            self.configFileMoved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileMoved.targetId == 55
            assert self.configFileMoved.targetClassUuid == sourceFile.uuid
            assert self.configFileMoved.targetClassName == "CustomFile"
            assert self.configFileMoved.targetClassId == 12
            assert self.configFileMoved.targetClassCode == 0x120
            assert self.configFileMoved.targetFileSize == sourceFile.fileSize
            assert self.configFileMoved.targetFilePath == sourceFile.filePath
            assert self.configFileMoved.targetFileName == sourceFile.fileName
            assert self.configFileMoved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.configFileMoved.lock()
        assert self.configFileMoved.set_target_from_file(sourceFile) == False
        assert self.configFileMoved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileMoved.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileMoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileMoved.update({
            "targetFileSize": 88,
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.configFileMoved.targetFileSize == 88
        assert self.configFileMoved.targetFilePath == "data/updated.toml"
        assert self.configFileMoved.targetFileName == "updated.toml"
        assert self.configFileMoved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileMoved.targetId == 43
        assert self.configFileMoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileMoved(
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationEvent_identity",
            event="config file moved_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMoved_identity",
            description="instance of config file moved event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file moved event_identity",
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
                ConfigFileMoved.__init_from_dict__(instance.to_dict()),
                ConfigFileMoved.__init_from_json__(instance.to_json()),
                ConfigFileMoved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileMoved, FileEvent)
        assert isinstance(self.configFileMoved, FileOperationEvent)
        assert isinstance(self.configFileMoved, FileManipulationEvent)
        assert isinstance(self.configFileMoved, FileMoved)
        assert isinstance(self.configFileMoved, ConfigFileEvent)
        assert isinstance(self.configFileMoved, ConfigFileOperationEvent)
        assert isinstance(self.configFileMoved, ConfigFileManipulationEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileMoved.set_target_from_file, self.configFileMoved.set_target_from_instance):
            self.configFileMoved.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileMoved.targetClassUuid == sourceFile.uuid
            assert self.configFileMoved.targetFilePath == sourceFile.filePath
            assert self.configFileMoved.targetConfigIsValid == True
            assert self.configFileMoved.targetConfigFormat == "toml"
            assert self.configFileMoved.targetConfigIsComplete == True

            checksum = self.configFileMoved.checksum
            assert setTarget(basicFile) == False
            assert self.configFileMoved.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileMoved()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileMoved(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileMoved(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileMoved(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileMoved, attrName, newValue)
            assert getattr(self.configFileMoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileMoved, attrName, badValue)

            assert getattr(self.configFileMoved, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileMoved, attrName)
            assert getattr(self.configFileMoved, f"check_{attrName}_conformity")() == True

            setattr(self.configFileMoved, f"_{attrName}", badValue)
            assert getattr(self.configFileMoved, f"check_{attrName}_conformity")() == False
            assert self.configFileMoved.check_attributes_conformity() == False
            assert self.configFileMoved.to_dict() == {}
            assert str(self.configFileMoved) == "class not conform"

            setattr(self.configFileMoved, f"_{attrName}", goodValue)
            assert self.configFileMoved.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileMoved.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileMoved.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileMoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileMoved
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileMoved.to_dict()
        checksum = self.configFileMoved.checksum

        assert self.configFileMoved.update("not_a_dict") == False
        assert self.configFileMoved.update({"unknownKey": 1}) == False
        assert self.configFileMoved.from_dict("not_a_dict") == False
        assert self.configFileMoved.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileMoved.checksum == checksum

        with mock.patch.object(FileMoved, "to_dict", return_value=False):
            assert self.configFileMoved.to_dict() == {}
        with mock.patch.object(FileMoved, "from_dict", return_value=False):
            assert self.configFileMoved.from_dict(data) == False
        with mock.patch.object(FileMoved, "check_attributes_conformity", return_value=False):
            assert self.configFileMoved.check_attributes_conformity() == False

        self.configFileMoved.lock()
        assert self.configFileMoved.update({"targetConfigIsValid": False}) == False
        assert self.configFileMoved.from_dict(data) == False