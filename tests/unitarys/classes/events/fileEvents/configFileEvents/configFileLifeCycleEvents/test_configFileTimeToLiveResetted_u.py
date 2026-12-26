"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileTimeToLiveResetted import *

class Test_configFileTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the ConfigFileTimeToLiveResetted

            attribute:
                configFileTimeToLiveResetted: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    set methods:
                        set_target_from_instance

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.configFileTimeToLiveResetted = ConfigFileTimeToLiveResetted(
            id=1,
            oldTimeToLive=120,
            newTimeToLive=120,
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
            event="config file time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileTimeToLiveResetted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileTimeToLiveResetted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTimeToLiveResettedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileTimeToLiveResetted, ConfigFileTimeToLiveResetted)
        assert isinstance(self.configFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.configFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.configFileTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.configFileTimeToLiveResetted, ConfigFileEvent)
        assert isinstance(self.configFileTimeToLiveResetted, ClassEvent)
        assert isinstance(self.configFileTimeToLiveResetted, Event)
        assert isinstance(self.configFileTimeToLiveResetted, MainClass)
        assert isinstance(self.configFileTimeToLiveResetted, Exception)

        assert self.configFileTimeToLiveResetted.id == 1
        assert self.configFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.configFileTimeToLiveResetted.newTimeToLive == 120
        assert self.configFileTimeToLiveResetted.targetFilePath == "data/report.toml"
        assert self.configFileTimeToLiveResetted.targetFileName == "report.toml"
        assert self.configFileTimeToLiveResetted.targetFileSize == 100
        assert self.configFileTimeToLiveResetted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileTimeToLiveResetted.targetId == 42
        assert self.configFileTimeToLiveResetted.eventType == "configFileLifeCycleEvent"
        assert self.configFileTimeToLiveResetted.event == "config file time to live resetted"
        assert self.configFileTimeToLiveResetted.classType == "ConfigFileTimeToLiveResetted"
        assert self.configFileTimeToLiveResetted.className == "ConfigFileTimeToLiveResetted"
        assert self.configFileTimeToLiveResetted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileTimeToLiveResetted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileLifeCycleEvent"
        assert defaultEvt.event == "config file time to live resetted"
        assert defaultEvt.classType == "ConfigFileTimeToLiveResetted"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileTimeToLiveResetted):
            raise defaultEvt
        with self.assertRaises(FileTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveResetted(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveResetted(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveResetted(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileTimeToLiveResetted.to_dict()
        createdEvent = ConfigFileTimeToLiveResetted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileTimeToLiveResetted.__init_from_dict__({"oldTimeToLive": 120})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileTimeToLiveResetted.to_json()
        createdEvent = ConfigFileTimeToLiveResetted.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileTimeToLiveResetted.__init_from_json__(json.dumps({"oldTimeToLive": 120}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileTimeToLiveResetted.to_bytes()
        createdEvent = ConfigFileTimeToLiveResetted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileTimeToLiveResetted.__init_from_bytes__(json.dumps({"oldTimeToLive": 120}).encode(BYTES_ENCODING))

    ###methods###
    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = ConfigFile(id=77, className="SessionToken", classId=14, classCode=0x140, timeToLive=3600)
        assert self.configFileTimeToLiveResetted.set_target_from_instance(targetObj) == True
        assert self.configFileTimeToLiveResetted.targetId == 77
        assert self.configFileTimeToLiveResetted.targetClassUuid == targetObj.uuid
        assert self.configFileTimeToLiveResetted.targetClassName == "SessionToken"
        assert self.configFileTimeToLiveResetted.oldTimeToLive == 3600
        assert self.configFileTimeToLiveResetted.newTimeToLive == 3600

        assert self.configFileTimeToLiveResetted.set_target_from_instance("not_a_mainclass") == False

        self.configFileTimeToLiveResetted._readOnly = True
        assert self.configFileTimeToLiveResetted.set_target_from_instance(targetObj) == False
        self.configFileTimeToLiveResetted._readOnly = False


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = ConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__,
            timeToLive=3600
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.configFileTimeToLiveResetted.set_target_from_file, self.configFileTimeToLiveResetted.set_target_from_instance):
            self.configFileTimeToLiveResetted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileTimeToLiveResetted.targetId == 55
            assert self.configFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.configFileTimeToLiveResetted.targetClassName == "CustomFile"
            assert self.configFileTimeToLiveResetted.targetClassId == 12
            assert self.configFileTimeToLiveResetted.targetClassCode == 0x120
            assert self.configFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.configFileTimeToLiveResetted.targetFileName == sourceFile.fileName
            assert self.configFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.configFileTimeToLiveResetted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileTimeToLiveResetted.targetId == 55
            assert self.configFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.configFileTimeToLiveResetted.oldTimeToLive == 3600
            assert self.configFileTimeToLiveResetted.newTimeToLive == 3600

        self.configFileTimeToLiveResetted.lock()
        assert self.configFileTimeToLiveResetted.set_target_from_file(sourceFile) == False
        assert self.configFileTimeToLiveResetted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileTimeToLiveResetted.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileTimeToLiveResetted.update({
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
        assert self.configFileTimeToLiveResetted.targetFilePath == "data/updated.toml"
        assert self.configFileTimeToLiveResetted.targetFileName == "updated.toml"
        assert self.configFileTimeToLiveResetted.targetFileSize == 88
        assert self.configFileTimeToLiveResetted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileTimeToLiveResetted.targetId == 43
        assert self.configFileTimeToLiveResetted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileTimeToLiveResetted(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            event="config file time to live resetted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveResetted_identity",
            description="instance of config file time to live resetted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveResetted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file time to live resetted event_identity",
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
                ConfigFileTimeToLiveResetted.__init_from_dict__(instance.to_dict()),
                ConfigFileTimeToLiveResetted.__init_from_json__(instance.to_json()),
                ConfigFileTimeToLiveResetted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileTimeToLiveResetted, FileEvent)
        assert isinstance(self.configFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.configFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.configFileTimeToLiveResetted, FileTimeToLiveResetted)
        assert isinstance(self.configFileTimeToLiveResetted, ConfigFileEvent)
        assert isinstance(self.configFileTimeToLiveResetted, ConfigFileLifeCycleEvent)
        assert isinstance(self.configFileTimeToLiveResetted, ConfigFileTimeToLiveUpdated)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileTimeToLiveResetted.set_target_from_file, self.configFileTimeToLiveResetted.set_target_from_instance):
            self.configFileTimeToLiveResetted.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.configFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.configFileTimeToLiveResetted.targetConfigIsValid == True
            assert self.configFileTimeToLiveResetted.targetConfigFormat == "toml"
            assert self.configFileTimeToLiveResetted.targetConfigIsComplete == True

            checksum = self.configFileTimeToLiveResetted.checksum
            assert setTarget(basicFile) == False
            assert self.configFileTimeToLiveResetted.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileTimeToLiveResetted()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveResetted(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveResetted(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveResetted(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileTimeToLiveResetted, attrName, newValue)
            assert getattr(self.configFileTimeToLiveResetted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileTimeToLiveResetted, attrName, badValue)

            assert getattr(self.configFileTimeToLiveResetted, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileTimeToLiveResetted, attrName)
            assert getattr(self.configFileTimeToLiveResetted, f"check_{attrName}_conformity")() == True

            setattr(self.configFileTimeToLiveResetted, f"_{attrName}", badValue)
            assert getattr(self.configFileTimeToLiveResetted, f"check_{attrName}_conformity")() == False
            assert self.configFileTimeToLiveResetted.check_attributes_conformity() == False
            assert self.configFileTimeToLiveResetted.to_dict() == {}
            assert str(self.configFileTimeToLiveResetted) == "class not conform"

            setattr(self.configFileTimeToLiveResetted, f"_{attrName}", goodValue)
            assert self.configFileTimeToLiveResetted.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileTimeToLiveResetted.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileTimeToLiveResetted.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileTimeToLiveResetted
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileTimeToLiveResetted.to_dict()
        checksum = self.configFileTimeToLiveResetted.checksum

        assert self.configFileTimeToLiveResetted.update("not_a_dict") == False
        assert self.configFileTimeToLiveResetted.update({"unknownKey": 1}) == False
        assert self.configFileTimeToLiveResetted.from_dict("not_a_dict") == False
        assert self.configFileTimeToLiveResetted.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileTimeToLiveResetted.checksum == checksum

        with mock.patch.object(FileTimeToLiveResetted, "to_dict", return_value=False):
            assert self.configFileTimeToLiveResetted.to_dict() == {}
        with mock.patch.object(FileTimeToLiveResetted, "from_dict", return_value=False):
            assert self.configFileTimeToLiveResetted.from_dict(data) == False
        with mock.patch.object(FileTimeToLiveResetted, "check_attributes_conformity", return_value=False):
            assert self.configFileTimeToLiveResetted.check_attributes_conformity() == False

        self.configFileTimeToLiveResetted.lock()
        assert self.configFileTimeToLiveResetted.update({"targetConfigIsValid": False}) == False
        assert self.configFileTimeToLiveResetted.from_dict(data) == False


    def test_set_target_from_json_file_with_timeToLive(self):
        assert self.configFileTimeToLiveResetted.set_target_from_file(ConfigFile(id=2, timeToLive=120)) == True
        assert self.configFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.configFileTimeToLiveResetted.newTimeToLive == 120