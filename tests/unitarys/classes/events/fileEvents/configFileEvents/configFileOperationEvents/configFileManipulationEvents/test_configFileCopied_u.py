"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileCopied import *

class Test_configFileCopied_u(unittest.TestCase):
    """
        testing class of the ConfigFileCopied

            attribute:
                configFileCopied: class to test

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
        self.configFileCopied = ConfigFileCopied(
            id=1,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            fileAction="copy",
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
            event="config file copied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileCopied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileCopied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileCopiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileCopied, ConfigFileCopied)
        assert isinstance(self.configFileCopied, FileManipulationEvent)
        assert isinstance(self.configFileCopied, FileOperationEvent)
        assert isinstance(self.configFileCopied, ConfigFileEvent)
        assert isinstance(self.configFileCopied, ClassEvent)
        assert isinstance(self.configFileCopied, Event)
        assert isinstance(self.configFileCopied, MainClass)
        assert isinstance(self.configFileCopied, Exception)

        assert self.configFileCopied.id == 1
        assert self.configFileCopied.targetFilePath == "data/report.toml"
        assert self.configFileCopied.fileAction == "copy"
        assert self.configFileCopied.destinationPath == "data/archive/report.toml"
        assert self.configFileCopied.targetFileSize == 100
        assert self.configFileCopied.targetFileName == "report.toml"
        assert self.configFileCopied.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileCopied.targetId == 42
        assert self.configFileCopied.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileCopied.eventType == "configFileManipulationEvent"
        assert self.configFileCopied.event == "config file copied"
        assert self.configFileCopied.classType == "ConfigFileCopied"
        assert self.configFileCopied.className == "ConfigFileCopied"
        assert self.configFileCopied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileCopied(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "copy"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileManipulationEvent"
        assert defaultEvt.event == "config file copied"
        assert defaultEvt.classType == "ConfigFileCopied"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileCopied):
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
            ConfigFileCopied(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileCopied(fileAction=123)
        with self.assertRaises(TypeError):
            ConfigFileCopied(destinationPath=123)
        with self.assertRaises(TypeError):
            ConfigFileCopied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileCopied.to_dict()
        createdEvent = ConfigFileCopied.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.toml"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileCopied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileCopied.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileCopied.to_json()
        createdEvent = ConfigFileCopied.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.toml"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileCopied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileCopied.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileCopied.to_bytes()
        createdEvent = ConfigFileCopied.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.toml"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileCopied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileCopied.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileCopied.set_target_from_file, self.configFileCopied.set_target_from_instance):
            self.configFileCopied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileCopied.targetId == 55
            assert self.configFileCopied.targetClassUuid == sourceFile.uuid
            assert self.configFileCopied.targetClassName == "CustomFile"
            assert self.configFileCopied.targetClassId == 12
            assert self.configFileCopied.targetClassCode == 0x120
            assert self.configFileCopied.targetFileSize == sourceFile.fileSize
            assert self.configFileCopied.targetFilePath == sourceFile.filePath
            assert self.configFileCopied.targetFileName == sourceFile.fileName
            assert self.configFileCopied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.configFileCopied.lock()
        assert self.configFileCopied.set_target_from_file(sourceFile) == False
        assert self.configFileCopied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileCopied.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileCopied.update({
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
        assert self.configFileCopied.targetFileSize == 88
        assert self.configFileCopied.targetFilePath == "data/updated.toml"
        assert self.configFileCopied.targetFileName == "updated.toml"
        assert self.configFileCopied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileCopied.targetId == 43
        assert self.configFileCopied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileCopied(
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
            event="config file copied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCopied_identity",
            description="instance of config file copied event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCopied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file copied event_identity",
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
                ConfigFileCopied.__init_from_dict__(instance.to_dict()),
                ConfigFileCopied.__init_from_json__(instance.to_json()),
                ConfigFileCopied.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileCopied, FileEvent)
        assert isinstance(self.configFileCopied, FileOperationEvent)
        assert isinstance(self.configFileCopied, FileManipulationEvent)
        assert isinstance(self.configFileCopied, FileCopied)
        assert isinstance(self.configFileCopied, ConfigFileEvent)
        assert isinstance(self.configFileCopied, ConfigFileOperationEvent)
        assert isinstance(self.configFileCopied, ConfigFileManipulationEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileCopied.set_target_from_file, self.configFileCopied.set_target_from_instance):
            self.configFileCopied.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileCopied.targetClassUuid == sourceFile.uuid
            assert self.configFileCopied.targetFilePath == sourceFile.filePath
            assert self.configFileCopied.targetConfigIsValid == True
            assert self.configFileCopied.targetConfigFormat == "toml"
            assert self.configFileCopied.targetConfigIsComplete == True

            checksum = self.configFileCopied.checksum
            assert setTarget(basicFile) == False
            assert self.configFileCopied.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileCopied()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileCopied(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileCopied(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileCopied(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileCopied, attrName, newValue)
            assert getattr(self.configFileCopied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileCopied, attrName, badValue)

            assert getattr(self.configFileCopied, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileCopied, attrName)
            assert getattr(self.configFileCopied, f"check_{attrName}_conformity")() == True

            setattr(self.configFileCopied, f"_{attrName}", badValue)
            assert getattr(self.configFileCopied, f"check_{attrName}_conformity")() == False
            assert self.configFileCopied.check_attributes_conformity() == False
            assert self.configFileCopied.to_dict() == {}
            assert str(self.configFileCopied) == "class not conform"

            setattr(self.configFileCopied, f"_{attrName}", goodValue)
            assert self.configFileCopied.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileCopied.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileCopied.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileCopied
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileCopied.to_dict()
        checksum = self.configFileCopied.checksum

        assert self.configFileCopied.update("not_a_dict") == False
        assert self.configFileCopied.update({"unknownKey": 1}) == False
        assert self.configFileCopied.from_dict("not_a_dict") == False
        assert self.configFileCopied.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileCopied.checksum == checksum

        with mock.patch.object(FileCopied, "to_dict", return_value=False):
            assert self.configFileCopied.to_dict() == {}
        with mock.patch.object(FileCopied, "from_dict", return_value=False):
            assert self.configFileCopied.from_dict(data) == False
        with mock.patch.object(FileCopied, "check_attributes_conformity", return_value=False):
            assert self.configFileCopied.check_attributes_conformity() == False

        self.configFileCopied.lock()
        assert self.configFileCopied.update({"targetConfigIsValid": False}) == False
        assert self.configFileCopied.from_dict(data) == False