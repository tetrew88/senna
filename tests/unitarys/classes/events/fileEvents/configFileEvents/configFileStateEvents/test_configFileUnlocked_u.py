"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileUnlocked import *

class Test_configFileUnlocked_u(unittest.TestCase):
    """
        testing class of the ConfigFileUnlocked

            attribute:
                configFileUnlocked: class to test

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
        self.configFileUnlocked = ConfigFileUnlocked(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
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
            eventType="configFileUnlocked",
            event="config file unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileUnlocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileUnlocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnlockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileUnlocked, ConfigFileUnlocked)
        assert isinstance(self.configFileUnlocked, FileStateChanged)
        assert isinstance(self.configFileUnlocked, FileStateEvent)
        assert isinstance(self.configFileUnlocked, ClassStateEvent)
        assert isinstance(self.configFileUnlocked, ConfigFileEvent)
        assert isinstance(self.configFileUnlocked, ClassEvent)
        assert isinstance(self.configFileUnlocked, Event)
        assert isinstance(self.configFileUnlocked, MainClass)
        assert isinstance(self.configFileUnlocked, Exception)

        assert self.configFileUnlocked.id == 1
        assert self.configFileUnlocked.stateName == "readOnly"
        assert self.configFileUnlocked.oldState == "True"
        assert self.configFileUnlocked.newState == "False"
        assert self.configFileUnlocked.targetFilePath == "data/report.toml"
        assert self.configFileUnlocked.targetFileName == "report.toml"
        assert self.configFileUnlocked.targetFileSize == 100
        assert self.configFileUnlocked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileUnlocked.targetId == 42
        assert self.configFileUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileUnlocked.targetClassName == "TestTargetFile"
        assert self.configFileUnlocked.targetClassId == 10
        assert self.configFileUnlocked.targetClassCode == 0x100
        assert self.configFileUnlocked.eventType == "configFileUnlocked"
        assert self.configFileUnlocked.event == "config file unlocked"
        assert self.configFileUnlocked.classType == "ConfigFileUnlocked"
        assert self.configFileUnlocked.className == "ConfigFileUnlocked"
        assert self.configFileUnlocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileUnlocked = ConfigFileUnlocked(readOnly=False)
        assert defaultFileUnlocked.id == 0
        assert defaultFileUnlocked.stateName == "readOnly"
        assert defaultFileUnlocked.oldState == "True"
        assert defaultFileUnlocked.newState == "False"
        assert defaultFileUnlocked.targetId == 0
        assert defaultFileUnlocked.targetClassUuid == ""
        assert defaultFileUnlocked.eventType == "configFileStateEvent"
        assert defaultFileUnlocked.event == "config file unlocked"
        assert defaultFileUnlocked.classType == "ConfigFileUnlocked"
        assert defaultFileUnlocked.className == "ConfigFileUnlocked"
        assert defaultFileUnlocked.isConform == True

        with self.assertRaises(ConfigFileUnlocked):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateChanged):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ConfigFileEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultFileUnlocked
        with self.assertRaises(Event):
            raise defaultFileUnlocked

        with self.assertRaises(TypeError):
            ConfigFileUnlocked(stateName=123)
        with self.assertRaises(TypeError):
            ConfigFileUnlocked(oldState=123)
        with self.assertRaises(TypeError):
            ConfigFileUnlocked(newState=123)
        with self.assertRaises(TypeError):
            ConfigFileUnlocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileUnlocked.to_dict()
        createdEvent = ConfigFileUnlocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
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
        assert createdEvent.eventType == "configFileUnlocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileUnlocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileUnlocked.to_json()
        createdEvent = ConfigFileUnlocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.configFileUnlocked.id
        assert createdEvent.stateName == self.configFileUnlocked.stateName
        assert createdEvent.oldState == self.configFileUnlocked.oldState
        assert createdEvent.newState == self.configFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileUnlocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileUnlocked.to_bytes()
        createdEvent = ConfigFileUnlocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.configFileUnlocked.id
        assert createdEvent.stateName == self.configFileUnlocked.stateName
        assert createdEvent.oldState == self.configFileUnlocked.oldState
        assert createdEvent.newState == self.configFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileUnlocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileUnlocked.set_target_from_file, self.configFileUnlocked.set_target_from_instance):
            self.configFileUnlocked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileUnlocked.targetId == 55
            assert self.configFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.configFileUnlocked.targetClassName == "CustomFile"
            assert self.configFileUnlocked.targetClassId == 12
            assert self.configFileUnlocked.targetClassCode == 0x120
            assert self.configFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.configFileUnlocked.targetFileName == sourceFile.fileName
            assert self.configFileUnlocked.targetFileSize == sourceFile.fileSize
            assert self.configFileUnlocked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileUnlocked.targetId == 55
            assert self.configFileUnlocked.targetFileSize == sourceFile.fileSize

        self.configFileUnlocked.lock()
        assert self.configFileUnlocked.set_target_from_file(sourceFile) == False
        assert self.configFileUnlocked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileUnlocked.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileUnlocked.update({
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
        assert self.configFileUnlocked.targetFilePath == "data/updated.toml"
        assert self.configFileUnlocked.targetFileName == "updated.toml"
        assert self.configFileUnlocked.targetFileSize == 88
        assert self.configFileUnlocked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileUnlocked.targetId == 43
        assert self.configFileUnlocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileUnlocked(
            stateName="readOnly_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="config file unlocked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUnlocked_identity",
            description="instance of config file unlocked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file unlocked event_identity",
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
                ConfigFileUnlocked.__init_from_dict__(instance.to_dict()),
                ConfigFileUnlocked.__init_from_json__(instance.to_json()),
                ConfigFileUnlocked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileUnlocked, FileEvent)
        assert isinstance(self.configFileUnlocked, FileStateEvent)
        assert isinstance(self.configFileUnlocked, FileStateChanged)
        assert isinstance(self.configFileUnlocked, FileUnlocked)
        assert isinstance(self.configFileUnlocked, ConfigFileEvent)
        assert isinstance(self.configFileUnlocked, ConfigFileStateEvent)
        assert isinstance(self.configFileUnlocked, ConfigFileStateChanged)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileUnlocked.set_target_from_file, self.configFileUnlocked.set_target_from_instance):
            self.configFileUnlocked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.configFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.configFileUnlocked.targetConfigIsValid == True
            assert self.configFileUnlocked.targetConfigFormat == "toml"
            assert self.configFileUnlocked.targetConfigIsComplete == True

            checksum = self.configFileUnlocked.checksum
            assert setTarget(basicFile) == False
            assert self.configFileUnlocked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileUnlocked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileUnlocked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileUnlocked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileUnlocked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileUnlocked, attrName, newValue)
            assert getattr(self.configFileUnlocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileUnlocked, attrName, badValue)

            assert getattr(self.configFileUnlocked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileUnlocked, attrName)
            assert getattr(self.configFileUnlocked, f"check_{attrName}_conformity")() == True

            setattr(self.configFileUnlocked, f"_{attrName}", badValue)
            assert getattr(self.configFileUnlocked, f"check_{attrName}_conformity")() == False
            assert self.configFileUnlocked.check_attributes_conformity() == False
            assert self.configFileUnlocked.to_dict() == {}
            assert str(self.configFileUnlocked) == "class not conform"

            setattr(self.configFileUnlocked, f"_{attrName}", goodValue)
            assert self.configFileUnlocked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileUnlocked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileUnlocked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileUnlocked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileUnlocked.to_dict()
        checksum = self.configFileUnlocked.checksum

        assert self.configFileUnlocked.update("not_a_dict") == False
        assert self.configFileUnlocked.update({"unknownKey": 1}) == False
        assert self.configFileUnlocked.from_dict("not_a_dict") == False
        assert self.configFileUnlocked.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileUnlocked.checksum == checksum

        with mock.patch.object(FileUnlocked, "to_dict", return_value=False):
            assert self.configFileUnlocked.to_dict() == {}
        with mock.patch.object(FileUnlocked, "from_dict", return_value=False):
            assert self.configFileUnlocked.from_dict(data) == False
        with mock.patch.object(FileUnlocked, "check_attributes_conformity", return_value=False):
            assert self.configFileUnlocked.check_attributes_conformity() == False

        self.configFileUnlocked.lock()
        assert self.configFileUnlocked.update({"targetConfigIsValid": False}) == False
        assert self.configFileUnlocked.from_dict(data) == False