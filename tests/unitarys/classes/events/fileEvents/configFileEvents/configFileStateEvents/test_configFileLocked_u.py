"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileLocked import *

class Test_configFileLocked_u(unittest.TestCase):
    """
        testing class of the ConfigFileLocked

            attribute:
                configFileLocked: class to test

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
        self.configFileLocked = ConfigFileLocked(
            id=1,
            stateName="readOnly",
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
            eventType="configFileLocked",
            event="config file locked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileLocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileLocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileLocked, ConfigFileLocked)
        assert isinstance(self.configFileLocked, FileStateChanged)
        assert isinstance(self.configFileLocked, FileStateEvent)
        assert isinstance(self.configFileLocked, ClassStateEvent)
        assert isinstance(self.configFileLocked, ConfigFileEvent)
        assert isinstance(self.configFileLocked, ClassEvent)
        assert isinstance(self.configFileLocked, Event)
        assert isinstance(self.configFileLocked, MainClass)
        assert isinstance(self.configFileLocked, Exception)

        assert self.configFileLocked.id == 1
        assert self.configFileLocked.stateName == "readOnly"
        assert self.configFileLocked.oldState == "False"
        assert self.configFileLocked.newState == "True"
        assert self.configFileLocked.targetFilePath == "data/report.toml"
        assert self.configFileLocked.targetFileName == "report.toml"
        assert self.configFileLocked.targetFileSize == 100
        assert self.configFileLocked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileLocked.targetId == 42
        assert self.configFileLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileLocked.targetClassName == "TestTargetFile"
        assert self.configFileLocked.targetClassId == 10
        assert self.configFileLocked.targetClassCode == 0x100
        assert self.configFileLocked.eventType == "configFileLocked"
        assert self.configFileLocked.event == "config file locked"
        assert self.configFileLocked.classType == "ConfigFileLocked"
        assert self.configFileLocked.className == "ConfigFileLocked"
        assert self.configFileLocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileLocked = ConfigFileLocked(readOnly=False)
        assert defaultFileLocked.id == 0
        assert defaultFileLocked.stateName == "readOnly"
        assert defaultFileLocked.oldState == "False"
        assert defaultFileLocked.newState == "True"
        assert defaultFileLocked.targetId == 0
        assert defaultFileLocked.targetClassUuid == ""
        assert defaultFileLocked.eventType == "configFileStateEvent"
        assert defaultFileLocked.event == "config file locked"
        assert defaultFileLocked.classType == "ConfigFileLocked"
        assert defaultFileLocked.className == "ConfigFileLocked"
        assert defaultFileLocked.isConform == True

        with self.assertRaises(ConfigFileLocked):
            raise defaultFileLocked
        with self.assertRaises(FileStateChanged):
            raise defaultFileLocked
        with self.assertRaises(FileStateEvent):
            raise defaultFileLocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFileLocked
        with self.assertRaises(ConfigFileEvent):
            raise defaultFileLocked
        with self.assertRaises(ClassEvent):
            raise defaultFileLocked
        with self.assertRaises(Event):
            raise defaultFileLocked

        with self.assertRaises(TypeError):
            ConfigFileLocked(stateName=123)
        with self.assertRaises(TypeError):
            ConfigFileLocked(oldState=123)
        with self.assertRaises(TypeError):
            ConfigFileLocked(newState=123)
        with self.assertRaises(TypeError):
            ConfigFileLocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileLocked.to_dict()
        createdEvent = ConfigFileLocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileLocked)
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
        assert createdEvent.eventType == "configFileLocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileLocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileLocked.to_json()
        createdEvent = ConfigFileLocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileLocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.configFileLocked.id
        assert createdEvent.stateName == self.configFileLocked.stateName
        assert createdEvent.oldState == self.configFileLocked.oldState
        assert createdEvent.newState == self.configFileLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileLocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileLocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileLocked.to_bytes()
        createdEvent = ConfigFileLocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileLocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.configFileLocked.id
        assert createdEvent.stateName == self.configFileLocked.stateName
        assert createdEvent.oldState == self.configFileLocked.oldState
        assert createdEvent.newState == self.configFileLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileLocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileLocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileLocked.set_target_from_file, self.configFileLocked.set_target_from_instance):
            self.configFileLocked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileLocked.targetId == 55
            assert self.configFileLocked.targetClassUuid == sourceFile.uuid
            assert self.configFileLocked.targetClassName == "CustomFile"
            assert self.configFileLocked.targetClassId == 12
            assert self.configFileLocked.targetClassCode == 0x120
            assert self.configFileLocked.targetFilePath == sourceFile.filePath
            assert self.configFileLocked.targetFileName == sourceFile.fileName
            assert self.configFileLocked.targetFileSize == sourceFile.fileSize
            assert self.configFileLocked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileLocked.targetId == 55
            assert self.configFileLocked.targetFileSize == sourceFile.fileSize

        self.configFileLocked.lock()
        assert self.configFileLocked.set_target_from_file(sourceFile) == False
        assert self.configFileLocked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileLocked.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileLocked.update({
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
        assert self.configFileLocked.targetFilePath == "data/updated.toml"
        assert self.configFileLocked.targetFileName == "updated.toml"
        assert self.configFileLocked.targetFileSize == 88
        assert self.configFileLocked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileLocked.targetId == 43
        assert self.configFileLocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileLocked(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="config file locked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLocked_identity",
            description="instance of config file locked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file locked event_identity",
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
                ConfigFileLocked.__init_from_dict__(instance.to_dict()),
                ConfigFileLocked.__init_from_json__(instance.to_json()),
                ConfigFileLocked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileLocked, FileEvent)
        assert isinstance(self.configFileLocked, FileStateEvent)
        assert isinstance(self.configFileLocked, FileStateChanged)
        assert isinstance(self.configFileLocked, FileLocked)
        assert isinstance(self.configFileLocked, ConfigFileEvent)
        assert isinstance(self.configFileLocked, ConfigFileStateEvent)
        assert isinstance(self.configFileLocked, ConfigFileStateChanged)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileLocked.set_target_from_file, self.configFileLocked.set_target_from_instance):
            self.configFileLocked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileLocked.targetClassUuid == sourceFile.uuid
            assert self.configFileLocked.targetFilePath == sourceFile.filePath
            assert self.configFileLocked.targetConfigIsValid == True
            assert self.configFileLocked.targetConfigFormat == "toml"
            assert self.configFileLocked.targetConfigIsComplete == True

            checksum = self.configFileLocked.checksum
            assert setTarget(basicFile) == False
            assert self.configFileLocked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileLocked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileLocked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileLocked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileLocked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileLocked, attrName, newValue)
            assert getattr(self.configFileLocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileLocked, attrName, badValue)

            assert getattr(self.configFileLocked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileLocked, attrName)
            assert getattr(self.configFileLocked, f"check_{attrName}_conformity")() == True

            setattr(self.configFileLocked, f"_{attrName}", badValue)
            assert getattr(self.configFileLocked, f"check_{attrName}_conformity")() == False
            assert self.configFileLocked.check_attributes_conformity() == False
            assert self.configFileLocked.to_dict() == {}
            assert str(self.configFileLocked) == "class not conform"

            setattr(self.configFileLocked, f"_{attrName}", goodValue)
            assert self.configFileLocked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileLocked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileLocked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileLocked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileLocked.to_dict()
        checksum = self.configFileLocked.checksum

        assert self.configFileLocked.update("not_a_dict") == False
        assert self.configFileLocked.update({"unknownKey": 1}) == False
        assert self.configFileLocked.from_dict("not_a_dict") == False
        assert self.configFileLocked.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileLocked.checksum == checksum

        with mock.patch.object(FileLocked, "to_dict", return_value=False):
            assert self.configFileLocked.to_dict() == {}
        with mock.patch.object(FileLocked, "from_dict", return_value=False):
            assert self.configFileLocked.from_dict(data) == False
        with mock.patch.object(FileLocked, "check_attributes_conformity", return_value=False):
            assert self.configFileLocked.check_attributes_conformity() == False

        self.configFileLocked.lock()
        assert self.configFileLocked.update({"targetConfigIsValid": False}) == False
        assert self.configFileLocked.from_dict(data) == False