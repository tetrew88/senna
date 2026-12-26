"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileActivated import *

class Test_configFileActivated_u(unittest.TestCase):
    """
        testing class of the ConfigFileActivated

            attribute:
                configFileActivated: class to test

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
        self.configFileActivated = ConfigFileActivated(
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
            eventType="configFileActivated",
            event="config file activated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileActivated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileActivated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileActivatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileActivated, ConfigFileActivated)
        assert isinstance(self.configFileActivated, FileStateChanged)
        assert isinstance(self.configFileActivated, FileStateEvent)
        assert isinstance(self.configFileActivated, ClassStateEvent)
        assert isinstance(self.configFileActivated, ConfigFileEvent)
        assert isinstance(self.configFileActivated, ClassEvent)
        assert isinstance(self.configFileActivated, Event)
        assert isinstance(self.configFileActivated, MainClass)
        assert isinstance(self.configFileActivated, Exception)

        assert self.configFileActivated.id == 1
        assert self.configFileActivated.stateName == "isActive"
        assert self.configFileActivated.oldState == "False"
        assert self.configFileActivated.newState == "True"
        assert self.configFileActivated.targetFilePath == "data/report.toml"
        assert self.configFileActivated.targetFileName == "report.toml"
        assert self.configFileActivated.targetFileSize == 100
        assert self.configFileActivated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileActivated.targetId == 42
        assert self.configFileActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileActivated.targetClassName == "TestTargetFile"
        assert self.configFileActivated.targetClassId == 10
        assert self.configFileActivated.targetClassCode == 0x100
        assert self.configFileActivated.eventType == "configFileActivated"
        assert self.configFileActivated.event == "config file activated"
        assert self.configFileActivated.classType == "ConfigFileActivated"
        assert self.configFileActivated.className == "ConfigFileActivated"
        assert self.configFileActivated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileActivated = ConfigFileActivated(readOnly=False)
        assert defaultFileActivated.id == 0
        assert defaultFileActivated.stateName == "isActive"
        assert defaultFileActivated.oldState == "False"
        assert defaultFileActivated.newState == "True"
        assert defaultFileActivated.targetId == 0
        assert defaultFileActivated.targetClassUuid == ""
        assert defaultFileActivated.eventType == "configFileStateEvent"
        assert defaultFileActivated.event == "config file activated"
        assert defaultFileActivated.classType == "ConfigFileActivated"
        assert defaultFileActivated.className == "ConfigFileActivated"
        assert defaultFileActivated.isConform == True

        with self.assertRaises(ConfigFileActivated):
            raise defaultFileActivated
        with self.assertRaises(FileStateChanged):
            raise defaultFileActivated
        with self.assertRaises(FileStateEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultFileActivated
        with self.assertRaises(ConfigFileEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassEvent):
            raise defaultFileActivated
        with self.assertRaises(Event):
            raise defaultFileActivated

        with self.assertRaises(TypeError):
            ConfigFileActivated(stateName=123)
        with self.assertRaises(TypeError):
            ConfigFileActivated(oldState=123)
        with self.assertRaises(TypeError):
            ConfigFileActivated(newState=123)
        with self.assertRaises(TypeError):
            ConfigFileActivated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileActivated.to_dict()
        createdEvent = ConfigFileActivated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileActivated)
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
        assert createdEvent.eventType == "configFileActivated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileActivated.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileActivated.to_json()
        createdEvent = ConfigFileActivated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.configFileActivated.id
        assert createdEvent.stateName == self.configFileActivated.stateName
        assert createdEvent.oldState == self.configFileActivated.oldState
        assert createdEvent.newState == self.configFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileActivated.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileActivated.to_bytes()
        createdEvent = ConfigFileActivated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.configFileActivated.id
        assert createdEvent.stateName == self.configFileActivated.stateName
        assert createdEvent.oldState == self.configFileActivated.oldState
        assert createdEvent.newState == self.configFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileActivated.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileActivated.set_target_from_file, self.configFileActivated.set_target_from_instance):
            self.configFileActivated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileActivated.targetId == 55
            assert self.configFileActivated.targetClassUuid == sourceFile.uuid
            assert self.configFileActivated.targetClassName == "CustomFile"
            assert self.configFileActivated.targetClassId == 12
            assert self.configFileActivated.targetClassCode == 0x120
            assert self.configFileActivated.targetFilePath == sourceFile.filePath
            assert self.configFileActivated.targetFileName == sourceFile.fileName
            assert self.configFileActivated.targetFileSize == sourceFile.fileSize
            assert self.configFileActivated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileActivated.targetId == 55
            assert self.configFileActivated.targetFileSize == sourceFile.fileSize

        self.configFileActivated.lock()
        assert self.configFileActivated.set_target_from_file(sourceFile) == False
        assert self.configFileActivated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileActivated.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileActivated.update({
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
        assert self.configFileActivated.targetFilePath == "data/updated.toml"
        assert self.configFileActivated.targetFileName == "updated.toml"
        assert self.configFileActivated.targetFileSize == 88
        assert self.configFileActivated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileActivated.targetId == 43
        assert self.configFileActivated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileActivated(
            stateName="isActive_identity",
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
            event="config file activated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileActivated_identity",
            description="instance of config file activated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileActivated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file activated event_identity",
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
                ConfigFileActivated.__init_from_dict__(instance.to_dict()),
                ConfigFileActivated.__init_from_json__(instance.to_json()),
                ConfigFileActivated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileActivated, FileEvent)
        assert isinstance(self.configFileActivated, FileStateEvent)
        assert isinstance(self.configFileActivated, FileStateChanged)
        assert isinstance(self.configFileActivated, FileActivated)
        assert isinstance(self.configFileActivated, ConfigFileEvent)
        assert isinstance(self.configFileActivated, ConfigFileStateEvent)
        assert isinstance(self.configFileActivated, ConfigFileStateChanged)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileActivated.set_target_from_file, self.configFileActivated.set_target_from_instance):
            self.configFileActivated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileActivated.targetClassUuid == sourceFile.uuid
            assert self.configFileActivated.targetFilePath == sourceFile.filePath
            assert self.configFileActivated.targetConfigIsValid == True
            assert self.configFileActivated.targetConfigFormat == "toml"
            assert self.configFileActivated.targetConfigIsComplete == True

            checksum = self.configFileActivated.checksum
            assert setTarget(basicFile) == False
            assert self.configFileActivated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileActivated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileActivated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileActivated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileActivated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileActivated, attrName, newValue)
            assert getattr(self.configFileActivated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileActivated, attrName, badValue)

            assert getattr(self.configFileActivated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileActivated, attrName)
            assert getattr(self.configFileActivated, f"check_{attrName}_conformity")() == True

            setattr(self.configFileActivated, f"_{attrName}", badValue)
            assert getattr(self.configFileActivated, f"check_{attrName}_conformity")() == False
            assert self.configFileActivated.check_attributes_conformity() == False
            assert self.configFileActivated.to_dict() == {}
            assert str(self.configFileActivated) == "class not conform"

            setattr(self.configFileActivated, f"_{attrName}", goodValue)
            assert self.configFileActivated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileActivated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileActivated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileActivated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileActivated.to_dict()
        checksum = self.configFileActivated.checksum

        assert self.configFileActivated.update("not_a_dict") == False
        assert self.configFileActivated.update({"unknownKey": 1}) == False
        assert self.configFileActivated.from_dict("not_a_dict") == False
        assert self.configFileActivated.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileActivated.checksum == checksum

        with mock.patch.object(FileActivated, "to_dict", return_value=False):
            assert self.configFileActivated.to_dict() == {}
        with mock.patch.object(FileActivated, "from_dict", return_value=False):
            assert self.configFileActivated.from_dict(data) == False
        with mock.patch.object(FileActivated, "check_attributes_conformity", return_value=False):
            assert self.configFileActivated.check_attributes_conformity() == False

        self.configFileActivated.lock()
        assert self.configFileActivated.update({"targetConfigIsValid": False}) == False
        assert self.configFileActivated.from_dict(data) == False