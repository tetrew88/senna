"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileInitialized import *

class Test_configFileInitialized_u(unittest.TestCase):
    """
        testing class of the ConfigFileInitialized

            attribute:
                configFileInitialized: class to test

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
        self.configFileInitialized = ConfigFileInitialized(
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
            event="config file initialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileInitialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileInitialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInitializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileInitialized, ConfigFileInitialized)
        assert isinstance(self.configFileInitialized, FileLifeCycleEvent)
        assert isinstance(self.configFileInitialized, ClassLifeCycleEvent)
        assert isinstance(self.configFileInitialized, ConfigFileEvent)
        assert isinstance(self.configFileInitialized, ClassEvent)
        assert isinstance(self.configFileInitialized, Event)
        assert isinstance(self.configFileInitialized, MainClass)
        assert isinstance(self.configFileInitialized, Exception)

        assert self.configFileInitialized.id == 1
        assert self.configFileInitialized.targetFilePath == "data/report.toml"
        assert self.configFileInitialized.targetFileName == "report.toml"
        assert self.configFileInitialized.targetFileSize == 100
        assert self.configFileInitialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileInitialized.targetId == 42
        assert self.configFileInitialized.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileInitialized.targetClassName == "TestTargetFile"
        assert self.configFileInitialized.targetClassId == 10
        assert self.configFileInitialized.targetClassCode == 0x100
        assert self.configFileInitialized.eventType == "configFileLifeCycleEvent"
        assert self.configFileInitialized.event == "config file initialized"
        assert self.configFileInitialized.classType == "ConfigFileInitialized"
        assert self.configFileInitialized.className == "ConfigFileInitialized"
        assert self.configFileInitialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileInitialized = ConfigFileInitialized(readOnly=False)
        assert defaultFileInitialized.id == 0
        assert defaultFileInitialized.targetId == 0
        assert defaultFileInitialized.targetClassUuid == ""
        assert defaultFileInitialized.eventType == "configFileLifeCycleEvent"
        assert defaultFileInitialized.event == "config file initialized"
        assert defaultFileInitialized.classType == "ConfigFileInitialized"
        assert defaultFileInitialized.className == "ConfigFileInitialized"
        assert defaultFileInitialized.isConform == True

        with self.assertRaises(ConfigFileInitialized):
            raise defaultFileInitialized
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileInitialized
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileInitialized
        with self.assertRaises(ConfigFileEvent):
            raise defaultFileInitialized
        with self.assertRaises(ClassEvent):
            raise defaultFileInitialized
        with self.assertRaises(Event):
            raise defaultFileInitialized

        with self.assertRaises(TypeError):
            ConfigFileInitialized(id="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileInitialized(targetId="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileInitialized(targetClassUuid=123)

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileInitialized.to_dict()
        createdEvent = ConfigFileInitialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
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
            ConfigFileInitialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileInitialized.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileInitialized.to_json()
        createdEvent = ConfigFileInitialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.configFileInitialized.id
        assert createdEvent.targetId == self.configFileInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileInitialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileInitialized.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileInitialized.to_bytes()
        createdEvent = ConfigFileInitialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileInitialized)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.configFileInitialized.id
        assert createdEvent.targetId == self.configFileInitialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileInitialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileInitialized.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileInitialized.set_target_from_file, self.configFileInitialized.set_target_from_instance):
            self.configFileInitialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileInitialized.targetId == 55
            assert self.configFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.configFileInitialized.targetClassName == "CustomFile"
            assert self.configFileInitialized.targetClassId == 12
            assert self.configFileInitialized.targetClassCode == 0x120
            assert self.configFileInitialized.targetFilePath == sourceFile.filePath
            assert self.configFileInitialized.targetFileName == sourceFile.fileName
            assert self.configFileInitialized.targetFileSize == sourceFile.fileSize
            assert self.configFileInitialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileInitialized.targetId == 55
            assert self.configFileInitialized.targetFileSize == sourceFile.fileSize

        self.configFileInitialized.lock()
        assert self.configFileInitialized.set_target_from_file(sourceFile) == False
        assert self.configFileInitialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileInitialized.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileInitialized.update({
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
        assert self.configFileInitialized.targetFilePath == "data/updated.toml"
        assert self.configFileInitialized.targetFileName == "updated.toml"
        assert self.configFileInitialized.targetFileSize == 88
        assert self.configFileInitialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileInitialized.targetId == 43
        assert self.configFileInitialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileInitialized(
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
            event="config file initialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInitialized_identity",
            description="instance of config file initialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInitialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file initialized event_identity",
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
                ConfigFileInitialized.__init_from_dict__(instance.to_dict()),
                ConfigFileInitialized.__init_from_json__(instance.to_json()),
                ConfigFileInitialized.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileInitialized, FileEvent)
        assert isinstance(self.configFileInitialized, FileLifeCycleEvent)
        assert isinstance(self.configFileInitialized, FileInitialized)
        assert isinstance(self.configFileInitialized, ConfigFileEvent)
        assert isinstance(self.configFileInitialized, ConfigFileLifeCycleEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileInitialized.set_target_from_file, self.configFileInitialized.set_target_from_instance):
            self.configFileInitialized.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileInitialized.targetClassUuid == sourceFile.uuid
            assert self.configFileInitialized.targetFilePath == sourceFile.filePath
            assert self.configFileInitialized.targetConfigIsValid == True
            assert self.configFileInitialized.targetConfigFormat == "toml"
            assert self.configFileInitialized.targetConfigIsComplete == True

            checksum = self.configFileInitialized.checksum
            assert setTarget(basicFile) == False
            assert self.configFileInitialized.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileInitialized()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileInitialized(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileInitialized(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileInitialized(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileInitialized, attrName, newValue)
            assert getattr(self.configFileInitialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileInitialized, attrName, badValue)

            assert getattr(self.configFileInitialized, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileInitialized, attrName)
            assert getattr(self.configFileInitialized, f"check_{attrName}_conformity")() == True

            setattr(self.configFileInitialized, f"_{attrName}", badValue)
            assert getattr(self.configFileInitialized, f"check_{attrName}_conformity")() == False
            assert self.configFileInitialized.check_attributes_conformity() == False
            assert self.configFileInitialized.to_dict() == {}
            assert str(self.configFileInitialized) == "class not conform"

            setattr(self.configFileInitialized, f"_{attrName}", goodValue)
            assert self.configFileInitialized.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileInitialized.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileInitialized.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileInitialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileInitialized
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileInitialized.to_dict()
        checksum = self.configFileInitialized.checksum

        assert self.configFileInitialized.update("not_a_dict") == False
        assert self.configFileInitialized.update({"unknownKey": 1}) == False
        assert self.configFileInitialized.from_dict("not_a_dict") == False
        assert self.configFileInitialized.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileInitialized.checksum == checksum

        with mock.patch.object(FileInitialized, "to_dict", return_value=False):
            assert self.configFileInitialized.to_dict() == {}
        with mock.patch.object(FileInitialized, "from_dict", return_value=False):
            assert self.configFileInitialized.from_dict(data) == False
        with mock.patch.object(FileInitialized, "check_attributes_conformity", return_value=False):
            assert self.configFileInitialized.check_attributes_conformity() == False

        self.configFileInitialized.lock()
        assert self.configFileInitialized.update({"targetConfigIsValid": False}) == False
        assert self.configFileInitialized.from_dict(data) == False