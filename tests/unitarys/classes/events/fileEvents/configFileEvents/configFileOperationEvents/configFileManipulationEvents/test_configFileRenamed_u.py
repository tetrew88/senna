"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileRenamed import *

class Test_configFileRenamed_u(unittest.TestCase):
    """
        testing class of the ConfigFileRenamed

            attribute:
                configFileRenamed: class to test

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
        self.configFileRenamed = ConfigFileRenamed(
            id=1,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            fileAction="rename",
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
            event="config file renamed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileRenamed",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileRenamed",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileRenamedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileRenamed, ConfigFileRenamed)
        assert isinstance(self.configFileRenamed, FileManipulationEvent)
        assert isinstance(self.configFileRenamed, FileOperationEvent)
        assert isinstance(self.configFileRenamed, ConfigFileEvent)
        assert isinstance(self.configFileRenamed, ClassEvent)
        assert isinstance(self.configFileRenamed, Event)
        assert isinstance(self.configFileRenamed, MainClass)
        assert isinstance(self.configFileRenamed, Exception)

        assert self.configFileRenamed.id == 1
        assert self.configFileRenamed.targetFilePath == "data/report.toml"
        assert self.configFileRenamed.fileAction == "rename"
        assert self.configFileRenamed.destinationPath == "data/archive/report.toml"
        assert self.configFileRenamed.targetFileSize == 100
        assert self.configFileRenamed.targetFileName == "report.toml"
        assert self.configFileRenamed.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileRenamed.targetId == 42
        assert self.configFileRenamed.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileRenamed.eventType == "configFileManipulationEvent"
        assert self.configFileRenamed.event == "config file renamed"
        assert self.configFileRenamed.classType == "ConfigFileRenamed"
        assert self.configFileRenamed.className == "ConfigFileRenamed"
        assert self.configFileRenamed.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileRenamed(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "rename"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileManipulationEvent"
        assert defaultEvt.event == "config file renamed"
        assert defaultEvt.classType == "ConfigFileRenamed"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileRenamed):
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
            ConfigFileRenamed(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileRenamed(fileAction=123)
        with self.assertRaises(TypeError):
            ConfigFileRenamed(destinationPath=123)
        with self.assertRaises(TypeError):
            ConfigFileRenamed(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileRenamed.to_dict()
        createdEvent = ConfigFileRenamed.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileRenamed)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "rename"
        assert createdEvent.destinationPath == "data/archive/report.toml"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileRenamed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileRenamed.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileRenamed.to_json()
        createdEvent = ConfigFileRenamed.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileRenamed)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "rename"
        assert createdEvent.destinationPath == "data/archive/report.toml"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileRenamed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileRenamed.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileRenamed.to_bytes()
        createdEvent = ConfigFileRenamed.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileRenamed)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "rename"
        assert createdEvent.destinationPath == "data/archive/report.toml"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileRenamed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileRenamed.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileRenamed.set_target_from_file, self.configFileRenamed.set_target_from_instance):
            self.configFileRenamed.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileRenamed.targetId == 55
            assert self.configFileRenamed.targetClassUuid == sourceFile.uuid
            assert self.configFileRenamed.targetClassName == "CustomFile"
            assert self.configFileRenamed.targetClassId == 12
            assert self.configFileRenamed.targetClassCode == 0x120
            assert self.configFileRenamed.targetFileSize == sourceFile.fileSize
            assert self.configFileRenamed.targetFilePath == sourceFile.filePath
            assert self.configFileRenamed.targetFileName == sourceFile.fileName
            assert self.configFileRenamed.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.configFileRenamed.lock()
        assert self.configFileRenamed.set_target_from_file(sourceFile) == False
        assert self.configFileRenamed.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileRenamed.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileRenamed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileRenamed.update({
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
        assert self.configFileRenamed.targetFileSize == 88
        assert self.configFileRenamed.targetFilePath == "data/updated.toml"
        assert self.configFileRenamed.targetFileName == "updated.toml"
        assert self.configFileRenamed.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileRenamed.targetId == 43
        assert self.configFileRenamed.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileRenamed(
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
            event="config file renamed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRenamed_identity",
            description="instance of config file renamed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRenamed_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file renamed event_identity",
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
                ConfigFileRenamed.__init_from_dict__(instance.to_dict()),
                ConfigFileRenamed.__init_from_json__(instance.to_json()),
                ConfigFileRenamed.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileRenamed, FileEvent)
        assert isinstance(self.configFileRenamed, FileOperationEvent)
        assert isinstance(self.configFileRenamed, FileManipulationEvent)
        assert isinstance(self.configFileRenamed, FileRenamed)
        assert isinstance(self.configFileRenamed, ConfigFileEvent)
        assert isinstance(self.configFileRenamed, ConfigFileOperationEvent)
        assert isinstance(self.configFileRenamed, ConfigFileManipulationEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileRenamed.set_target_from_file, self.configFileRenamed.set_target_from_instance):
            self.configFileRenamed.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileRenamed.targetClassUuid == sourceFile.uuid
            assert self.configFileRenamed.targetFilePath == sourceFile.filePath
            assert self.configFileRenamed.targetConfigIsValid == True
            assert self.configFileRenamed.targetConfigFormat == "toml"
            assert self.configFileRenamed.targetConfigIsComplete == True

            checksum = self.configFileRenamed.checksum
            assert setTarget(basicFile) == False
            assert self.configFileRenamed.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileRenamed()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileRenamed(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileRenamed(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileRenamed(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileRenamed, attrName, newValue)
            assert getattr(self.configFileRenamed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileRenamed, attrName, badValue)

            assert getattr(self.configFileRenamed, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileRenamed, attrName)
            assert getattr(self.configFileRenamed, f"check_{attrName}_conformity")() == True

            setattr(self.configFileRenamed, f"_{attrName}", badValue)
            assert getattr(self.configFileRenamed, f"check_{attrName}_conformity")() == False
            assert self.configFileRenamed.check_attributes_conformity() == False
            assert self.configFileRenamed.to_dict() == {}
            assert str(self.configFileRenamed) == "class not conform"

            setattr(self.configFileRenamed, f"_{attrName}", goodValue)
            assert self.configFileRenamed.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileRenamed.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileRenamed.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileRenamed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileRenamed
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileRenamed.to_dict()
        checksum = self.configFileRenamed.checksum

        assert self.configFileRenamed.update("not_a_dict") == False
        assert self.configFileRenamed.update({"unknownKey": 1}) == False
        assert self.configFileRenamed.from_dict("not_a_dict") == False
        assert self.configFileRenamed.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileRenamed.checksum == checksum

        with mock.patch.object(FileRenamed, "to_dict", return_value=False):
            assert self.configFileRenamed.to_dict() == {}
        with mock.patch.object(FileRenamed, "from_dict", return_value=False):
            assert self.configFileRenamed.from_dict(data) == False
        with mock.patch.object(FileRenamed, "check_attributes_conformity", return_value=False):
            assert self.configFileRenamed.check_attributes_conformity() == False

        self.configFileRenamed.lock()
        assert self.configFileRenamed.update({"targetConfigIsValid": False}) == False
        assert self.configFileRenamed.from_dict(data) == False