"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileExpired import *

class Test_configFileExpired_u(unittest.TestCase):
    """
        testing class of the ConfigFileExpired

            attribute:
                configFileExpired: class to test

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
        self.configFileExpired = ConfigFileExpired(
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
            eventType="configFileExpired",
            event="config file expired",
            subEvent="ttlElapsed",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileExpired",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileExpired",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileExpiredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileExpired, ConfigFileExpired)
        assert isinstance(self.configFileExpired, FileLifeCycleEvent)
        assert isinstance(self.configFileExpired, ClassLifeCycleEvent)
        assert isinstance(self.configFileExpired, ConfigFileEvent)
        assert isinstance(self.configFileExpired, ClassEvent)
        assert isinstance(self.configFileExpired, Event)
        assert isinstance(self.configFileExpired, MainClass)
        assert isinstance(self.configFileExpired, Exception)

        assert self.configFileExpired.id == 1
        assert self.configFileExpired.targetFilePath == "data/report.toml"
        assert self.configFileExpired.targetFileName == "report.toml"
        assert self.configFileExpired.targetFileSize == 100
        assert self.configFileExpired.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileExpired.targetId == 42
        assert self.configFileExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileExpired.targetClassName == "TestTargetFile"
        assert self.configFileExpired.targetClassId == 10
        assert self.configFileExpired.targetClassCode == 0x100
        assert self.configFileExpired.eventType == "configFileExpired"
        assert self.configFileExpired.event == "config file expired"
        assert self.configFileExpired.classType == "ConfigFileExpired"
        assert self.configFileExpired.className == "ConfigFileExpired"
        assert self.configFileExpired.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileExpired = ConfigFileExpired(readOnly=False)
        assert defaultFileExpired.id == 0
        assert defaultFileExpired.targetId == 0
        assert defaultFileExpired.targetClassUuid == ""
        assert defaultFileExpired.eventType == "configFileLifeCycleEvent"
        assert defaultFileExpired.event == "config file expired"
        assert defaultFileExpired.classType == "ConfigFileExpired"
        assert defaultFileExpired.className == "ConfigFileExpired"
        assert defaultFileExpired.isConform == True

        with self.assertRaises(ConfigFileExpired):
            raise defaultFileExpired
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultFileExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFileExpired
        with self.assertRaises(ConfigFileEvent):
            raise defaultFileExpired
        with self.assertRaises(ClassEvent):
            raise defaultFileExpired
        with self.assertRaises(Event):
            raise defaultFileExpired

        with self.assertRaises(TypeError):
            ConfigFileExpired(id="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileExpired(targetId="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileExpired(targetClassUuid=123)


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileExpired.to_dict()
        createdEvent = ConfigFileExpired.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "configFileExpired"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileExpired.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileExpired.to_json()
        createdEvent = ConfigFileExpired.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.configFileExpired.id
        assert createdEvent.targetId == self.configFileExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileExpired.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileExpired.to_bytes()
        createdEvent = ConfigFileExpired.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileExpired)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert createdEvent.id == self.configFileExpired.id
        assert createdEvent.targetId == self.configFileExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileExpired.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileExpired.set_target_from_file, self.configFileExpired.set_target_from_instance):
            self.configFileExpired.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileExpired.targetId == 55
            assert self.configFileExpired.targetClassUuid == sourceFile.uuid
            assert self.configFileExpired.targetClassName == "CustomFile"
            assert self.configFileExpired.targetClassId == 12
            assert self.configFileExpired.targetClassCode == 0x120
            assert self.configFileExpired.targetFilePath == sourceFile.filePath
            assert self.configFileExpired.targetFileName == sourceFile.fileName
            assert self.configFileExpired.targetFileSize == sourceFile.fileSize
            assert self.configFileExpired.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileExpired.targetId == 55
            assert self.configFileExpired.targetFileSize == sourceFile.fileSize

        self.configFileExpired.lock()
        assert self.configFileExpired.set_target_from_file(sourceFile) == False
        assert self.configFileExpired.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileExpired.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileExpired.update({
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
        assert self.configFileExpired.targetFilePath == "data/updated.toml"
        assert self.configFileExpired.targetFileName == "updated.toml"
        assert self.configFileExpired.targetFileSize == 88
        assert self.configFileExpired.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileExpired.targetId == 43
        assert self.configFileExpired.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileExpired(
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
            event="config file expired_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileExpired_identity",
            description="instance of config file expired event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileExpired_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file expired event_identity",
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
                ConfigFileExpired.__init_from_dict__(instance.to_dict()),
                ConfigFileExpired.__init_from_json__(instance.to_json()),
                ConfigFileExpired.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileExpired, FileEvent)
        assert isinstance(self.configFileExpired, FileLifeCycleEvent)
        assert isinstance(self.configFileExpired, FileExpired)
        assert isinstance(self.configFileExpired, ConfigFileEvent)
        assert isinstance(self.configFileExpired, ConfigFileLifeCycleEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileExpired.set_target_from_file, self.configFileExpired.set_target_from_instance):
            self.configFileExpired.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileExpired.targetClassUuid == sourceFile.uuid
            assert self.configFileExpired.targetFilePath == sourceFile.filePath
            assert self.configFileExpired.targetConfigIsValid == True
            assert self.configFileExpired.targetConfigFormat == "toml"
            assert self.configFileExpired.targetConfigIsComplete == True

            checksum = self.configFileExpired.checksum
            assert setTarget(basicFile) == False
            assert self.configFileExpired.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileExpired()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileExpired(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileExpired(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileExpired(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileExpired, attrName, newValue)
            assert getattr(self.configFileExpired, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileExpired, attrName, badValue)

            assert getattr(self.configFileExpired, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileExpired, attrName)
            assert getattr(self.configFileExpired, f"check_{attrName}_conformity")() == True

            setattr(self.configFileExpired, f"_{attrName}", badValue)
            assert getattr(self.configFileExpired, f"check_{attrName}_conformity")() == False
            assert self.configFileExpired.check_attributes_conformity() == False
            assert self.configFileExpired.to_dict() == {}
            assert str(self.configFileExpired) == "class not conform"

            setattr(self.configFileExpired, f"_{attrName}", goodValue)
            assert self.configFileExpired.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileExpired.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileExpired.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileExpired(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileExpired
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileExpired.to_dict()
        checksum = self.configFileExpired.checksum

        assert self.configFileExpired.update("not_a_dict") == False
        assert self.configFileExpired.update({"unknownKey": 1}) == False
        assert self.configFileExpired.from_dict("not_a_dict") == False
        assert self.configFileExpired.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileExpired.checksum == checksum

        with mock.patch.object(FileExpired, "to_dict", return_value=False):
            assert self.configFileExpired.to_dict() == {}
        with mock.patch.object(FileExpired, "from_dict", return_value=False):
            assert self.configFileExpired.from_dict(data) == False
        with mock.patch.object(FileExpired, "check_attributes_conformity", return_value=False):
            assert self.configFileExpired.check_attributes_conformity() == False

        self.configFileExpired.lock()
        assert self.configFileExpired.update({"targetConfigIsValid": False}) == False
        assert self.configFileExpired.from_dict(data) == False