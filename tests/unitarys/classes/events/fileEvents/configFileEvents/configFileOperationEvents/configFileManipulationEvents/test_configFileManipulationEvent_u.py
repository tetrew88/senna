"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileManipulationEvents.configFileManipulationEvent import *

class Test_configFileManipulationEvent_u(unittest.TestCase):
    """
        testing class of the ConfigFileManipulationEvent

            attribute:
                configFileManipulationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    destinationPath

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_destinationPath_conformity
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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.configFileManipulationEvent = ConfigFileManipulationEvent(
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
            event="config file manipulation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileManipulationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileManipulationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileManipulationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileManipulationEvent, ConfigFileManipulationEvent)
        assert isinstance(self.configFileManipulationEvent, FileOperationEvent)
        assert isinstance(self.configFileManipulationEvent, ConfigFileEvent)
        assert isinstance(self.configFileManipulationEvent, ClassEvent)
        assert isinstance(self.configFileManipulationEvent, Event)
        assert isinstance(self.configFileManipulationEvent, MainClass)
        assert isinstance(self.configFileManipulationEvent, Exception)

        assert self.configFileManipulationEvent.id == 1
        assert self.configFileManipulationEvent.targetFilePath == "data/report.toml"
        assert self.configFileManipulationEvent.fileAction == "move"
        assert self.configFileManipulationEvent.destinationPath == "data/archive/report.toml"
        assert self.configFileManipulationEvent.targetFileSize == 100
        assert self.configFileManipulationEvent.targetFileName == "report.toml"
        assert self.configFileManipulationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileManipulationEvent.targetId == 42
        assert self.configFileManipulationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileManipulationEvent.eventType == "configFileManipulationEvent"
        assert self.configFileManipulationEvent.event == "config file manipulation event"
        assert self.configFileManipulationEvent.classType == "ConfigFileManipulationEvent"
        assert self.configFileManipulationEvent.className == "ConfigFileManipulationEvent"
        assert self.configFileManipulationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileManipulationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileManipulationEvent"
        assert defaultEvt.event == "config file manipulation event"
        assert defaultEvt.classType == "ConfigFileManipulationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileManipulationEvent):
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
            ConfigFileManipulationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileManipulationEvent(fileAction=123)
        with self.assertRaises(TypeError):
            ConfigFileManipulationEvent(destinationPath=123)
        with self.assertRaises(TypeError):
            ConfigFileManipulationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileManipulationEvent.to_dict()
        createdEvent = ConfigFileManipulationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileManipulationEvent)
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
            ConfigFileManipulationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileManipulationEvent.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileManipulationEvent.to_json()
        createdEvent = ConfigFileManipulationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.toml"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileManipulationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileManipulationEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileManipulationEvent.to_bytes()
        createdEvent = ConfigFileManipulationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.toml"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileManipulationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileManipulationEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


    ###properties###
    def test_destinationPath(self):
        assert self.configFileManipulationEvent.destinationPath == "data/archive/report.toml"

    def test_destinationPath_setter(self):
        self.configFileManipulationEvent.destinationPath = "updated"
        assert self.configFileManipulationEvent.destinationPath == "updated"

        self.configFileManipulationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileManipulationEvent.destinationPath = "blocked"
        self.configFileManipulationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileManipulationEvent.destinationPath = 123

    ###methods###
    """check methods"""
    def test_check_destinationPath_conformity(self):
        assert self.configFileManipulationEvent.check_destinationPath_conformity() == True
        with mock.patch.object(self.configFileManipulationEvent, "_destinationPath", new=123):
            assert self.configFileManipulationEvent.check_destinationPath_conformity() == False
            assert self.configFileManipulationEvent.check_attributes_conformity() == False
            assert self.configFileManipulationEvent.to_dict() == {}
            assert str(self.configFileManipulationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.configFileManipulationEvent.check_attributes_conformity() == True

        with patch.object(FileOperationEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileManipulationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "destinationPath": "updated_destinationPath",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.configFileManipulationEvent.update(updateData) == True
        assert self.configFileManipulationEvent.id == 99
        assert self.configFileManipulationEvent.destinationPath == "updated_destinationPath"
        assert self.configFileManipulationEvent.targetId == 88

        assert self.configFileManipulationEvent.update(False) == False
        assert self.configFileManipulationEvent.update({"unknownOnly": 123}) == False

        self.configFileManipulationEvent._readOnly = True
        assert self.configFileManipulationEvent.update(updateData) == False
        self.configFileManipulationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.configFileManipulationEvent.to_dict()
        assert data["destinationPath"] == "data/archive/report.toml"
        assert "checksum" in data
        assert "checksum" not in self.configFileManipulationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.configFileManipulationEvent.to_dict()
        data["destinationPath"] = "loaded_destinationPath"
        assert self.configFileManipulationEvent.from_dict(data) == True
        assert self.configFileManipulationEvent.destinationPath == "loaded_destinationPath"

        assert self.configFileManipulationEvent.from_dict(False) == False
        assert self.configFileManipulationEvent.from_dict({"bad": "dict"}) == False

        self.configFileManipulationEvent._readOnly = True
        assert self.configFileManipulationEvent.from_dict(data) == False
        self.configFileManipulationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.configFileManipulationEvent)
        assert "id: 1" in strOutput
        assert "destinationPath: data/archive/report.toml" in strOutput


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

        for setTarget in (self.configFileManipulationEvent.set_target_from_file, self.configFileManipulationEvent.set_target_from_instance):
            self.configFileManipulationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileManipulationEvent.targetId == 55
            assert self.configFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileManipulationEvent.targetClassName == "CustomFile"
            assert self.configFileManipulationEvent.targetClassId == 12
            assert self.configFileManipulationEvent.targetClassCode == 0x120
            assert self.configFileManipulationEvent.targetFileSize == sourceFile.fileSize
            assert self.configFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.configFileManipulationEvent.targetFileName == sourceFile.fileName
            assert self.configFileManipulationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.configFileManipulationEvent.lock()
        assert self.configFileManipulationEvent.set_target_from_file(sourceFile) == False
        assert self.configFileManipulationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileManipulationEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileManipulationEvent.update({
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
        assert self.configFileManipulationEvent.targetFileSize == 88
        assert self.configFileManipulationEvent.targetFilePath == "data/updated.toml"
        assert self.configFileManipulationEvent.targetFileName == "updated.toml"
        assert self.configFileManipulationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileManipulationEvent.targetId == 43
        assert self.configFileManipulationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileManipulationEvent(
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
            event="config file manipulation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileManipulationEvent_identity",
            description="instance of config file manipulation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileManipulationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file manipulation event_identity",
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
                ConfigFileManipulationEvent.__init_from_dict__(instance.to_dict()),
                ConfigFileManipulationEvent.__init_from_json__(instance.to_json()),
                ConfigFileManipulationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileManipulationEvent, FileEvent)
        assert isinstance(self.configFileManipulationEvent, FileOperationEvent)
        assert isinstance(self.configFileManipulationEvent, FileManipulationEvent)
        assert isinstance(self.configFileManipulationEvent, ConfigFileEvent)
        assert isinstance(self.configFileManipulationEvent, ConfigFileOperationEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileManipulationEvent.set_target_from_file, self.configFileManipulationEvent.set_target_from_instance):
            self.configFileManipulationEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.configFileManipulationEvent.targetConfigIsValid == True
            assert self.configFileManipulationEvent.targetConfigFormat == "toml"
            assert self.configFileManipulationEvent.targetConfigIsComplete == True

            checksum = self.configFileManipulationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.configFileManipulationEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileManipulationEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileManipulationEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileManipulationEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileManipulationEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileManipulationEvent, attrName, newValue)
            assert getattr(self.configFileManipulationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileManipulationEvent, attrName, badValue)

            assert getattr(self.configFileManipulationEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileManipulationEvent, attrName)
            assert getattr(self.configFileManipulationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.configFileManipulationEvent, f"_{attrName}", badValue)
            assert getattr(self.configFileManipulationEvent, f"check_{attrName}_conformity")() == False
            assert self.configFileManipulationEvent.check_attributes_conformity() == False
            assert self.configFileManipulationEvent.to_dict() == {}
            assert str(self.configFileManipulationEvent) == "class not conform"

            setattr(self.configFileManipulationEvent, f"_{attrName}", goodValue)
            assert self.configFileManipulationEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileManipulationEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileManipulationEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileManipulationEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileManipulationEvent.to_dict()
        checksum = self.configFileManipulationEvent.checksum

        assert self.configFileManipulationEvent.update("not_a_dict") == False
        assert self.configFileManipulationEvent.update({"unknownKey": 1}) == False
        assert self.configFileManipulationEvent.from_dict("not_a_dict") == False
        assert self.configFileManipulationEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileManipulationEvent.checksum == checksum

        with mock.patch.object(FileManipulationEvent, "to_dict", return_value=False):
            assert self.configFileManipulationEvent.to_dict() == {}
        with mock.patch.object(FileManipulationEvent, "from_dict", return_value=False):
            assert self.configFileManipulationEvent.from_dict(data) == False
        with mock.patch.object(FileManipulationEvent, "check_attributes_conformity", return_value=False):
            assert self.configFileManipulationEvent.check_attributes_conformity() == False

        self.configFileManipulationEvent.lock()
        assert self.configFileManipulationEvent.update({"targetConfigIsValid": False}) == False
        assert self.configFileManipulationEvent.from_dict(data) == False