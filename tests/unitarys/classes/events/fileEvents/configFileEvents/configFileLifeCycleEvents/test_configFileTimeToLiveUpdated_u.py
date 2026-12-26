"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileTimeToLiveUpdated import *

class Test_configFileTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the ConfigFileTimeToLiveUpdated

            attribute:
                configFileTimeToLiveUpdated: class to test

            test list:
                class conformity
                creation

                properties:
                    oldTimeToLive
                    newTimeToLive

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_oldTimeToLive_conformity
                        check_newTimeToLive_conformity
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
        self.configFileTimeToLiveUpdated = ConfigFileTimeToLiveUpdated(
            id=1,
            oldTimeToLive=60,
            newTimeToLive=300,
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
            event="config file time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileTimeToLiveUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileTimeToLiveUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTimeToLiveUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileTimeToLiveUpdated, ConfigFileTimeToLiveUpdated)
        assert isinstance(self.configFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.configFileTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.configFileTimeToLiveUpdated, ConfigFileEvent)
        assert isinstance(self.configFileTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.configFileTimeToLiveUpdated, Event)
        assert isinstance(self.configFileTimeToLiveUpdated, MainClass)
        assert isinstance(self.configFileTimeToLiveUpdated, Exception)

        assert self.configFileTimeToLiveUpdated.id == 1
        assert self.configFileTimeToLiveUpdated.oldTimeToLive == 60
        assert self.configFileTimeToLiveUpdated.newTimeToLive == 300
        assert self.configFileTimeToLiveUpdated.targetFilePath == "data/report.toml"
        assert self.configFileTimeToLiveUpdated.targetFileName == "report.toml"
        assert self.configFileTimeToLiveUpdated.targetFileSize == 100
        assert self.configFileTimeToLiveUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileTimeToLiveUpdated.targetId == 42
        assert self.configFileTimeToLiveUpdated.eventType == "configFileLifeCycleEvent"
        assert self.configFileTimeToLiveUpdated.classType == "ConfigFileTimeToLiveUpdated"
        assert self.configFileTimeToLiveUpdated.className == "ConfigFileTimeToLiveUpdated"
        assert self.configFileTimeToLiveUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileTimeToLiveUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileLifeCycleEvent"
        assert defaultEvt.event == "config file time to live updated"
        assert defaultEvt.classType == "ConfigFileTimeToLiveUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileTimeToLiveUpdated):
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
            ConfigFileTimeToLiveUpdated(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveUpdated(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveUpdated(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileTimeToLiveUpdated.to_dict()
        createdEvent = ConfigFileTimeToLiveUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileTimeToLiveUpdated.__init_from_dict__({"oldTimeToLive": 60})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileTimeToLiveUpdated.to_json()
        createdEvent = ConfigFileTimeToLiveUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileTimeToLiveUpdated.__init_from_json__(json.dumps({"oldTimeToLive": 60}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileTimeToLiveUpdated.to_bytes()
        createdEvent = ConfigFileTimeToLiveUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileTimeToLiveUpdated.__init_from_bytes__(json.dumps({"oldTimeToLive": 60}).encode(BYTES_ENCODING))

    ###properties###
    def test_oldTimeToLive(self):
        assert self.configFileTimeToLiveUpdated.oldTimeToLive == 60

    def test_oldTimeToLive_setter(self):
        self.configFileTimeToLiveUpdated.oldTimeToLive = 120
        assert self.configFileTimeToLiveUpdated.oldTimeToLive == 120

        self.configFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileTimeToLiveUpdated.oldTimeToLive = 240
        self.configFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileTimeToLiveUpdated.oldTimeToLive = "invalid"

    def test_newTimeToLive(self):
        assert self.configFileTimeToLiveUpdated.newTimeToLive == 300

    def test_newTimeToLive_setter(self):
        self.configFileTimeToLiveUpdated.newTimeToLive = 600
        assert self.configFileTimeToLiveUpdated.newTimeToLive == 600

        self.configFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileTimeToLiveUpdated.newTimeToLive = 900
        self.configFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileTimeToLiveUpdated.newTimeToLive = "invalid"

    ###methods###
    """check methods"""
    def test_check_oldTimeToLive_conformity(self):
        assert self.configFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == True
        with mock.patch.object(self.configFileTimeToLiveUpdated, "_oldTimeToLive", new="bad"):
            assert self.configFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == False

    def test_check_newTimeToLive_conformity(self):
        assert self.configFileTimeToLiveUpdated.check_newTimeToLive_conformity() == True
        with mock.patch.object(self.configFileTimeToLiveUpdated, "_newTimeToLive", new="bad"):
            assert self.configFileTimeToLiveUpdated.check_newTimeToLive_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.configFileTimeToLiveUpdated.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileTimeToLiveUpdated.check_attributes_conformity() == False

        with patch.object(self.configFileTimeToLiveUpdated, 'check_oldTimeToLive_conformity', return_value=False):
            assert self.configFileTimeToLiveUpdated.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "oldTimeToLive": 100,
            "newTimeToLive": 500,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.configFileTimeToLiveUpdated.update(updateData) == True
        assert self.configFileTimeToLiveUpdated.id == 99
        assert self.configFileTimeToLiveUpdated.oldTimeToLive == 100
        assert self.configFileTimeToLiveUpdated.newTimeToLive == 500
        assert self.configFileTimeToLiveUpdated.targetId == 88

        assert self.configFileTimeToLiveUpdated.update(False) == False
        assert self.configFileTimeToLiveUpdated.update({"unknownOnly": 123}) == False

        self.configFileTimeToLiveUpdated._readOnly = True
        assert self.configFileTimeToLiveUpdated.update(updateData) == False
        self.configFileTimeToLiveUpdated._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.configFileTimeToLiveUpdated.to_dict()
        assert data["id"] == 1
        assert data["oldTimeToLive"] == 60
        assert data["newTimeToLive"] == 300
        assert "checksum" in data

        dataNoChecksum = self.configFileTimeToLiveUpdated.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.configFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert self.configFileTimeToLiveUpdated.to_dict() == {}

    def test_from_dict(self):
        data = self.configFileTimeToLiveUpdated.to_dict()
        data["oldTimeToLive"] = 180
        data["newTimeToLive"] = 720
        assert self.configFileTimeToLiveUpdated.from_dict(data) == True
        assert self.configFileTimeToLiveUpdated.oldTimeToLive == 180
        assert self.configFileTimeToLiveUpdated.newTimeToLive == 720

        assert self.configFileTimeToLiveUpdated.from_dict(False) == False
        assert self.configFileTimeToLiveUpdated.from_dict({"bad": "dict"}) == False

        self.configFileTimeToLiveUpdated._readOnly = True
        assert self.configFileTimeToLiveUpdated.from_dict(data) == False
        self.configFileTimeToLiveUpdated._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.configFileTimeToLiveUpdated)
        assert "id: 1" in strOutput
        assert "oldTimeToLive: 60" in strOutput
        assert "newTimeToLive: 300" in strOutput

        with patch.object(self.configFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert str(self.configFileTimeToLiveUpdated) == "class not conform"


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

        for setTarget in (self.configFileTimeToLiveUpdated.set_target_from_file, self.configFileTimeToLiveUpdated.set_target_from_instance):
            self.configFileTimeToLiveUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileTimeToLiveUpdated.targetId == 55
            assert self.configFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.configFileTimeToLiveUpdated.targetClassName == "CustomFile"
            assert self.configFileTimeToLiveUpdated.targetClassId == 12
            assert self.configFileTimeToLiveUpdated.targetClassCode == 0x120
            assert self.configFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.configFileTimeToLiveUpdated.targetFileName == sourceFile.fileName
            assert self.configFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize
            assert self.configFileTimeToLiveUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileTimeToLiveUpdated.targetId == 55
            assert self.configFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize

        self.configFileTimeToLiveUpdated.lock()
        assert self.configFileTimeToLiveUpdated.set_target_from_file(sourceFile) == False
        assert self.configFileTimeToLiveUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileTimeToLiveUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileTimeToLiveUpdated.update({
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
        assert self.configFileTimeToLiveUpdated.targetFilePath == "data/updated.toml"
        assert self.configFileTimeToLiveUpdated.targetFileName == "updated.toml"
        assert self.configFileTimeToLiveUpdated.targetFileSize == 88
        assert self.configFileTimeToLiveUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileTimeToLiveUpdated.targetId == 43
        assert self.configFileTimeToLiveUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileTimeToLiveUpdated(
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
            event="config file time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveUpdated_identity",
            description="instance of config file time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file time to live updated event_identity",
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
                ConfigFileTimeToLiveUpdated.__init_from_dict__(instance.to_dict()),
                ConfigFileTimeToLiveUpdated.__init_from_json__(instance.to_json()),
                ConfigFileTimeToLiveUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileTimeToLiveUpdated, FileEvent)
        assert isinstance(self.configFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.configFileTimeToLiveUpdated, FileTimeToLiveUpdated)
        assert isinstance(self.configFileTimeToLiveUpdated, ConfigFileEvent)
        assert isinstance(self.configFileTimeToLiveUpdated, ConfigFileLifeCycleEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileTimeToLiveUpdated.set_target_from_file, self.configFileTimeToLiveUpdated.set_target_from_instance):
            self.configFileTimeToLiveUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.configFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.configFileTimeToLiveUpdated.targetConfigIsValid == True
            assert self.configFileTimeToLiveUpdated.targetConfigFormat == "toml"
            assert self.configFileTimeToLiveUpdated.targetConfigIsComplete == True

            checksum = self.configFileTimeToLiveUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.configFileTimeToLiveUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileTimeToLiveUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileTimeToLiveUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileTimeToLiveUpdated, attrName, newValue)
            assert getattr(self.configFileTimeToLiveUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileTimeToLiveUpdated, attrName, badValue)

            assert getattr(self.configFileTimeToLiveUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileTimeToLiveUpdated, attrName)
            assert getattr(self.configFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.configFileTimeToLiveUpdated, f"_{attrName}", badValue)
            assert getattr(self.configFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == False
            assert self.configFileTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.configFileTimeToLiveUpdated.to_dict() == {}
            assert str(self.configFileTimeToLiveUpdated) == "class not conform"

            setattr(self.configFileTimeToLiveUpdated, f"_{attrName}", goodValue)
            assert self.configFileTimeToLiveUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileTimeToLiveUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileTimeToLiveUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileTimeToLiveUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileTimeToLiveUpdated.to_dict()
        checksum = self.configFileTimeToLiveUpdated.checksum

        assert self.configFileTimeToLiveUpdated.update("not_a_dict") == False
        assert self.configFileTimeToLiveUpdated.update({"unknownKey": 1}) == False
        assert self.configFileTimeToLiveUpdated.from_dict("not_a_dict") == False
        assert self.configFileTimeToLiveUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileTimeToLiveUpdated.checksum == checksum

        with mock.patch.object(FileTimeToLiveUpdated, "to_dict", return_value=False):
            assert self.configFileTimeToLiveUpdated.to_dict() == {}
        with mock.patch.object(FileTimeToLiveUpdated, "from_dict", return_value=False):
            assert self.configFileTimeToLiveUpdated.from_dict(data) == False
        with mock.patch.object(FileTimeToLiveUpdated, "check_attributes_conformity", return_value=False):
            assert self.configFileTimeToLiveUpdated.check_attributes_conformity() == False

        self.configFileTimeToLiveUpdated.lock()
        assert self.configFileTimeToLiveUpdated.update({"targetConfigIsValid": False}) == False
        assert self.configFileTimeToLiveUpdated.from_dict(data) == False