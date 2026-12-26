"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileLifeCycleEvent import *

class Test_configFileLifeCycleEvent_u(unittest.TestCase):
    """
        testing class of the ConfigFileLifeCycleEvent

            attribute:
                configFileLifeCycleEvent: class to test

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
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.configFileLifeCycleEvent = ConfigFileLifeCycleEvent(
            id=1,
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
            eventType="configFileLifeCycleEvent",
            event="config file life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileLifeCycleEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileLifeCycleEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLifeCycleEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileLifeCycleEvent, ConfigFileLifeCycleEvent)
        assert isinstance(self.configFileLifeCycleEvent, ClassLifeCycleEvent)
        assert isinstance(self.configFileLifeCycleEvent, ConfigFileEvent)
        assert isinstance(self.configFileLifeCycleEvent, ClassEvent)
        assert isinstance(self.configFileLifeCycleEvent, Event)
        assert isinstance(self.configFileLifeCycleEvent, MainClass)
        assert isinstance(self.configFileLifeCycleEvent, Exception)

        assert self.configFileLifeCycleEvent.id == 1
        assert self.configFileLifeCycleEvent.targetFilePath == "data/report.toml"
        assert self.configFileLifeCycleEvent.targetFileName == "report.toml"
        assert self.configFileLifeCycleEvent.targetFileSize == 100
        assert self.configFileLifeCycleEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileLifeCycleEvent.targetId == 42
        assert self.configFileLifeCycleEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileLifeCycleEvent.targetClassName == "TestTargetFile"
        assert self.configFileLifeCycleEvent.targetClassId == 10
        assert self.configFileLifeCycleEvent.targetClassCode == 0x100
        assert self.configFileLifeCycleEvent.eventType == "configFileLifeCycleEvent"
        assert self.configFileLifeCycleEvent.event == "config file life cycle event"
        assert self.configFileLifeCycleEvent.classType == "ConfigFileLifeCycleEvent"
        assert self.configFileLifeCycleEvent.className == "ConfigFileLifeCycleEvent"
        assert self.configFileLifeCycleEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ConfigFileLifeCycleEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.targetId == 0
        assert defaultEvent.targetClassUuid == ""
        assert defaultEvent.eventType == "configFileLifeCycleEvent"
        assert defaultEvent.event == "config file life cycle event"
        assert defaultEvent.classType == "ConfigFileLifeCycleEvent"
        assert defaultEvent.className == "ConfigFileLifeCycleEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ConfigFileLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvent
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ConfigFileLifeCycleEvent(id="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileLifeCycleEvent(targetId="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileLifeCycleEvent(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileLifeCycleEvent.to_dict()
        createdEvent = ConfigFileLifeCycleEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "configFileLifeCycleEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileLifeCycleEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileLifeCycleEvent.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileLifeCycleEvent.to_json()
        createdEvent = ConfigFileLifeCycleEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.configFileLifeCycleEvent.id
        assert createdEvent.targetId == self.configFileLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileLifeCycleEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileLifeCycleEvent.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileLifeCycleEvent.to_bytes()
        createdEvent = ConfigFileLifeCycleEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.configFileLifeCycleEvent.id
        assert createdEvent.targetId == self.configFileLifeCycleEvent.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileLifeCycleEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileLifeCycleEvent.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileLifeCycleEvent.set_target_from_file, self.configFileLifeCycleEvent.set_target_from_instance):
            self.configFileLifeCycleEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileLifeCycleEvent.targetId == 55
            assert self.configFileLifeCycleEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileLifeCycleEvent.targetClassName == "CustomFile"
            assert self.configFileLifeCycleEvent.targetClassId == 12
            assert self.configFileLifeCycleEvent.targetClassCode == 0x120
            assert self.configFileLifeCycleEvent.targetFilePath == sourceFile.filePath
            assert self.configFileLifeCycleEvent.targetFileName == sourceFile.fileName
            assert self.configFileLifeCycleEvent.targetFileSize == sourceFile.fileSize
            assert self.configFileLifeCycleEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileLifeCycleEvent.targetId == 55
            assert self.configFileLifeCycleEvent.targetFileSize == sourceFile.fileSize

        self.configFileLifeCycleEvent.lock()
        assert self.configFileLifeCycleEvent.set_target_from_file(sourceFile) == False
        assert self.configFileLifeCycleEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileLifeCycleEvent.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileLifeCycleEvent.update({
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
        assert self.configFileLifeCycleEvent.targetFilePath == "data/updated.toml"
        assert self.configFileLifeCycleEvent.targetFileName == "updated.toml"
        assert self.configFileLifeCycleEvent.targetFileSize == 88
        assert self.configFileLifeCycleEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileLifeCycleEvent.targetId == 43
        assert self.configFileLifeCycleEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            ConfigFileLifeCycleEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileLifeCycleEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileLifeCycleEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            ConfigFileLifeCycleEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.configFileLifeCycleEvent, attrName, new=badValue):
                assert self.configFileLifeCycleEvent.check_attributes_conformity() == False
                assert self.configFileLifeCycleEvent.to_dict() == {}
                assert str(self.configFileLifeCycleEvent) == "class not conform"

        with patch.object(ClassLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileLifeCycleEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.configFileLifeCycleEvent)
        assert "targetFilePath: data/report.toml" in strOutput
        assert "targetFileName: report.toml" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileLifeCycleEvent(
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
            eventType="fileLifeCycleEvent_identity",
            event="config file life cycle event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLifeCycleEvent_identity",
            description="instance of config file life cycle event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLifeCycleEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file life cycle event_identity",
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
                ConfigFileLifeCycleEvent.__init_from_dict__(instance.to_dict()),
                ConfigFileLifeCycleEvent.__init_from_json__(instance.to_json()),
                ConfigFileLifeCycleEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileLifeCycleEvent, FileEvent)
        assert isinstance(self.configFileLifeCycleEvent, FileLifeCycleEvent)
        assert isinstance(self.configFileLifeCycleEvent, ConfigFileEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileLifeCycleEvent.set_target_from_file, self.configFileLifeCycleEvent.set_target_from_instance):
            self.configFileLifeCycleEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileLifeCycleEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileLifeCycleEvent.targetFilePath == sourceFile.filePath
            assert self.configFileLifeCycleEvent.targetConfigIsValid == True
            assert self.configFileLifeCycleEvent.targetConfigFormat == "toml"
            assert self.configFileLifeCycleEvent.targetConfigIsComplete == True

            checksum = self.configFileLifeCycleEvent.checksum
            assert setTarget(basicFile) == False
            assert self.configFileLifeCycleEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileLifeCycleEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileLifeCycleEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileLifeCycleEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileLifeCycleEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileLifeCycleEvent, attrName, newValue)
            assert getattr(self.configFileLifeCycleEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileLifeCycleEvent, attrName, badValue)

            assert getattr(self.configFileLifeCycleEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileLifeCycleEvent, attrName)
            assert getattr(self.configFileLifeCycleEvent, f"check_{attrName}_conformity")() == True

            setattr(self.configFileLifeCycleEvent, f"_{attrName}", badValue)
            assert getattr(self.configFileLifeCycleEvent, f"check_{attrName}_conformity")() == False
            assert self.configFileLifeCycleEvent.check_attributes_conformity() == False
            assert self.configFileLifeCycleEvent.to_dict() == {}
            assert str(self.configFileLifeCycleEvent) == "class not conform"

            setattr(self.configFileLifeCycleEvent, f"_{attrName}", goodValue)
            assert self.configFileLifeCycleEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileLifeCycleEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileLifeCycleEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileLifeCycleEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileLifeCycleEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileLifeCycleEvent.to_dict()
        checksum = self.configFileLifeCycleEvent.checksum

        assert self.configFileLifeCycleEvent.update("not_a_dict") == False
        assert self.configFileLifeCycleEvent.update({"unknownKey": 1}) == False
        assert self.configFileLifeCycleEvent.from_dict("not_a_dict") == False
        assert self.configFileLifeCycleEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileLifeCycleEvent.checksum == checksum

        with mock.patch.object(FileLifeCycleEvent, "to_dict", return_value=False):
            assert self.configFileLifeCycleEvent.to_dict() == {}
        with mock.patch.object(FileLifeCycleEvent, "from_dict", return_value=False):
            assert self.configFileLifeCycleEvent.from_dict(data) == False
        with mock.patch.object(FileLifeCycleEvent, "check_attributes_conformity", return_value=False):
            assert self.configFileLifeCycleEvent.check_attributes_conformity() == False

        self.configFileLifeCycleEvent.lock()
        assert self.configFileLifeCycleEvent.update({"targetConfigIsValid": False}) == False
        assert self.configFileLifeCycleEvent.from_dict(data) == False