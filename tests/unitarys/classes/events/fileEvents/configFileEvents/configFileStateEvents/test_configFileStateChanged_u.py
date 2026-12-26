"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileStateChanged import *

class Test_configFileStateChanged_u(unittest.TestCase):
    """
        testing class of the ConfigFileStateChanged

            attribute:
                configFileStateChanged: class to test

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
        self.configFileStateChanged = ConfigFileStateChanged(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="configFileStateChanged",
            event="config file state changed",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileStateChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileStateChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateChangedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileStateChanged, ConfigFileStateChanged)
        assert isinstance(self.configFileStateChanged, FileStateEvent)
        assert isinstance(self.configFileStateChanged, ClassStateEvent)
        assert isinstance(self.configFileStateChanged, ConfigFileEvent)
        assert isinstance(self.configFileStateChanged, ClassEvent)
        assert isinstance(self.configFileStateChanged, Event)
        assert isinstance(self.configFileStateChanged, MainClass)
        assert isinstance(self.configFileStateChanged, Exception)

        assert self.configFileStateChanged.id == 1
        assert self.configFileStateChanged.stateName == "isActive"
        assert self.configFileStateChanged.oldState == "False"
        assert self.configFileStateChanged.newState == "True"
        assert self.configFileStateChanged.targetFilePath == "data/report.toml"
        assert self.configFileStateChanged.targetFileName == "report.toml"
        assert self.configFileStateChanged.targetFileSize == 100
        assert self.configFileStateChanged.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileStateChanged.targetId == 42
        assert self.configFileStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileStateChanged.targetClassName == "TestTargetFile"
        assert self.configFileStateChanged.targetClassId == 10
        assert self.configFileStateChanged.targetClassCode == 0x100
        assert self.configFileStateChanged.eventType == "configFileStateChanged"
        assert self.configFileStateChanged.event == "config file state changed"
        assert self.configFileStateChanged.classType == "ConfigFileStateChanged"
        assert self.configFileStateChanged.className == "ConfigFileStateChanged"
        assert self.configFileStateChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileStateChanged = ConfigFileStateChanged(readOnly=False)
        assert defaultFileStateChanged.id == 0
        assert defaultFileStateChanged.stateName == ""
        assert defaultFileStateChanged.oldState == ""
        assert defaultFileStateChanged.newState == ""
        assert defaultFileStateChanged.targetId == 0
        assert defaultFileStateChanged.targetClassUuid == ""
        assert defaultFileStateChanged.eventType == "configFileStateEvent"
        assert defaultFileStateChanged.event == "config file state changed"
        assert defaultFileStateChanged.classType == "ConfigFileStateChanged"
        assert defaultFileStateChanged.className == "ConfigFileStateChanged"
        assert defaultFileStateChanged.isConform == True

        with self.assertRaises(ConfigFileStateChanged):
            raise defaultFileStateChanged
        with self.assertRaises(FileStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ConfigFileEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultFileStateChanged
        with self.assertRaises(Event):
            raise defaultFileStateChanged

        with self.assertRaises(TypeError):
            ConfigFileStateChanged(stateName=123)
        with self.assertRaises(TypeError):
            ConfigFileStateChanged(oldState=123)
        with self.assertRaises(TypeError):
            ConfigFileStateChanged(newState=123)
        with self.assertRaises(TypeError):
            ConfigFileStateChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileStateChanged.to_dict()
        createdEvent = ConfigFileStateChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "configFileStateChanged"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileStateChanged.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileStateChanged.to_json()
        createdEvent = ConfigFileStateChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.configFileStateChanged.id
        assert createdEvent.stateName == self.configFileStateChanged.stateName
        assert createdEvent.oldState == self.configFileStateChanged.oldState
        assert createdEvent.newState == self.configFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileStateChanged.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileStateChanged.to_bytes()
        createdEvent = ConfigFileStateChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.configFileStateChanged.id
        assert createdEvent.stateName == self.configFileStateChanged.stateName
        assert createdEvent.oldState == self.configFileStateChanged.oldState
        assert createdEvent.newState == self.configFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileStateChanged.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileStateChanged.set_target_from_file, self.configFileStateChanged.set_target_from_instance):
            self.configFileStateChanged.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileStateChanged.targetId == 55
            assert self.configFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.configFileStateChanged.targetClassName == "CustomFile"
            assert self.configFileStateChanged.targetClassId == 12
            assert self.configFileStateChanged.targetClassCode == 0x120
            assert self.configFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.configFileStateChanged.targetFileName == sourceFile.fileName
            assert self.configFileStateChanged.targetFileSize == sourceFile.fileSize
            assert self.configFileStateChanged.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileStateChanged.targetId == 55
            assert self.configFileStateChanged.targetFileSize == sourceFile.fileSize

        self.configFileStateChanged.lock()
        assert self.configFileStateChanged.set_target_from_file(sourceFile) == False
        assert self.configFileStateChanged.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileStateChanged.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileStateChanged.update({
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
        assert self.configFileStateChanged.targetFilePath == "data/updated.toml"
        assert self.configFileStateChanged.targetFileName == "updated.toml"
        assert self.configFileStateChanged.targetFileSize == 88
        assert self.configFileStateChanged.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileStateChanged.targetId == 43
        assert self.configFileStateChanged.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileStateChanged(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            eventType="fileStateEvent_identity",
            event="config file state changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateChanged_identity",
            description="instance of config file state changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file state changed event_identity",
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
                ConfigFileStateChanged.__init_from_dict__(instance.to_dict()),
                ConfigFileStateChanged.__init_from_json__(instance.to_json()),
                ConfigFileStateChanged.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileStateChanged, FileEvent)
        assert isinstance(self.configFileStateChanged, FileStateEvent)
        assert isinstance(self.configFileStateChanged, FileStateChanged)
        assert isinstance(self.configFileStateChanged, ConfigFileEvent)
        assert isinstance(self.configFileStateChanged, ConfigFileStateEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileStateChanged.set_target_from_file, self.configFileStateChanged.set_target_from_instance):
            self.configFileStateChanged.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.configFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.configFileStateChanged.targetConfigIsValid == True
            assert self.configFileStateChanged.targetConfigFormat == "toml"
            assert self.configFileStateChanged.targetConfigIsComplete == True

            checksum = self.configFileStateChanged.checksum
            assert setTarget(basicFile) == False
            assert self.configFileStateChanged.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileStateChanged()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileStateChanged(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileStateChanged(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileStateChanged(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileStateChanged, attrName, newValue)
            assert getattr(self.configFileStateChanged, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileStateChanged, attrName, badValue)

            assert getattr(self.configFileStateChanged, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileStateChanged, attrName)
            assert getattr(self.configFileStateChanged, f"check_{attrName}_conformity")() == True

            setattr(self.configFileStateChanged, f"_{attrName}", badValue)
            assert getattr(self.configFileStateChanged, f"check_{attrName}_conformity")() == False
            assert self.configFileStateChanged.check_attributes_conformity() == False
            assert self.configFileStateChanged.to_dict() == {}
            assert str(self.configFileStateChanged) == "class not conform"

            setattr(self.configFileStateChanged, f"_{attrName}", goodValue)
            assert self.configFileStateChanged.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileStateChanged.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileStateChanged.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileStateChanged
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileStateChanged.to_dict()
        checksum = self.configFileStateChanged.checksum

        assert self.configFileStateChanged.update("not_a_dict") == False
        assert self.configFileStateChanged.update({"unknownKey": 1}) == False
        assert self.configFileStateChanged.from_dict("not_a_dict") == False
        assert self.configFileStateChanged.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileStateChanged.checksum == checksum

        with mock.patch.object(FileStateChanged, "to_dict", return_value=False):
            assert self.configFileStateChanged.to_dict() == {}
        with mock.patch.object(FileStateChanged, "from_dict", return_value=False):
            assert self.configFileStateChanged.from_dict(data) == False
        with mock.patch.object(FileStateChanged, "check_attributes_conformity", return_value=False):
            assert self.configFileStateChanged.check_attributes_conformity() == False

        self.configFileStateChanged.lock()
        assert self.configFileStateChanged.update({"targetConfigIsValid": False}) == False
        assert self.configFileStateChanged.from_dict(data) == False