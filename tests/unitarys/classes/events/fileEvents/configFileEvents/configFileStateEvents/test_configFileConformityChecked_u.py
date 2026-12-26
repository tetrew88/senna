"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileConformityChecked import *

class Test_configFileConformityChecked_u(unittest.TestCase):
    """
        testing class of the ConfigFileConformityChecked

            attribute:
                configFileConformityChecked: class to test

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
        self.configFileConformityChecked = ConfigFileConformityChecked(
            id=1,
            stateName="isConform",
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
            eventType="configFileStateEvent",
            event="config file conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileConformityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileConformityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileConformityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileConformityChecked, ConfigFileConformityChecked)
        assert isinstance(self.configFileConformityChecked, FileStateChanged)
        assert isinstance(self.configFileConformityChecked, FileStateEvent)
        assert isinstance(self.configFileConformityChecked, ClassStateEvent)
        assert isinstance(self.configFileConformityChecked, ConfigFileEvent)
        assert isinstance(self.configFileConformityChecked, ClassEvent)
        assert isinstance(self.configFileConformityChecked, Event)
        assert isinstance(self.configFileConformityChecked, MainClass)
        assert isinstance(self.configFileConformityChecked, Exception)

        assert self.configFileConformityChecked.id == 1
        assert self.configFileConformityChecked.stateName == "isConform"
        assert self.configFileConformityChecked.oldState == "False"
        assert self.configFileConformityChecked.newState == "True"
        assert self.configFileConformityChecked.targetFilePath == "data/report.toml"
        assert self.configFileConformityChecked.targetFileName == "report.toml"
        assert self.configFileConformityChecked.targetFileSize == 100
        assert self.configFileConformityChecked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileConformityChecked.targetId == 42
        assert self.configFileConformityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileConformityChecked.eventType == "configFileStateEvent"
        assert self.configFileConformityChecked.event == "config file conformity checked"
        assert self.configFileConformityChecked.classType == "ConfigFileConformityChecked"
        assert self.configFileConformityChecked.className == "ConfigFileConformityChecked"
        assert self.configFileConformityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileConformityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "isConform"
        assert defaultEvt.oldState == "False"
        assert defaultEvt.newState == "True"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileStateEvent"
        assert defaultEvt.event == "config file conformity checked"
        assert defaultEvt.classType == "ConfigFileConformityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileConformityChecked):
            raise defaultEvt
        with self.assertRaises(FileStateChanged):
            raise defaultEvt
        with self.assertRaises(FileStateEvent):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ConfigFileConformityChecked(stateName=123)
        with self.assertRaises(TypeError):
            ConfigFileConformityChecked(oldState=123)
        with self.assertRaises(TypeError):
            ConfigFileConformityChecked(newState=123)
        with self.assertRaises(TypeError):
            ConfigFileConformityChecked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileConformityChecked.to_dict()
        createdEvent = ConfigFileConformityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "isConform"
        assert createdEvent.oldState == "False"
        assert createdEvent.newState == "True"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileConformityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileConformityChecked.__init_from_dict__({"stateName": "isConform"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileConformityChecked.to_json()
        createdEvent = ConfigFileConformityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileConformityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileConformityChecked.__init_from_json__(json.dumps({"stateName": "isConform"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileConformityChecked.to_bytes()
        createdEvent = ConfigFileConformityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileConformityChecked)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileConformityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileConformityChecked.__init_from_bytes__(json.dumps({"stateName": "isConform"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileConformityChecked.set_target_from_file, self.configFileConformityChecked.set_target_from_instance):
            self.configFileConformityChecked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileConformityChecked.targetId == 55
            assert self.configFileConformityChecked.targetClassUuid == sourceFile.uuid
            assert self.configFileConformityChecked.targetClassName == "CustomFile"
            assert self.configFileConformityChecked.targetClassId == 12
            assert self.configFileConformityChecked.targetClassCode == 0x120
            assert self.configFileConformityChecked.targetFilePath == sourceFile.filePath
            assert self.configFileConformityChecked.targetFileName == sourceFile.fileName
            assert self.configFileConformityChecked.targetFileSize == sourceFile.fileSize
            assert self.configFileConformityChecked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileConformityChecked.targetId == 55
            assert self.configFileConformityChecked.targetFileSize == sourceFile.fileSize

        self.configFileConformityChecked.lock()
        assert self.configFileConformityChecked.set_target_from_file(sourceFile) == False
        assert self.configFileConformityChecked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileConformityChecked.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileConformityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileConformityChecked.update({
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
        assert self.configFileConformityChecked.targetFilePath == "data/updated.toml"
        assert self.configFileConformityChecked.targetFileName == "updated.toml"
        assert self.configFileConformityChecked.targetFileSize == 88
        assert self.configFileConformityChecked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileConformityChecked.targetId == 43
        assert self.configFileConformityChecked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileConformityChecked(
            stateName="isConform_identity",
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
            event="config file conformity checked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileConformityChecked_identity",
            description="instance of config file conformity checked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileConformityChecked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file conformity checked event_identity",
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
                ConfigFileConformityChecked.__init_from_dict__(instance.to_dict()),
                ConfigFileConformityChecked.__init_from_json__(instance.to_json()),
                ConfigFileConformityChecked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileConformityChecked, FileEvent)
        assert isinstance(self.configFileConformityChecked, FileStateEvent)
        assert isinstance(self.configFileConformityChecked, FileStateChanged)
        assert isinstance(self.configFileConformityChecked, FileConformityChecked)
        assert isinstance(self.configFileConformityChecked, ConfigFileEvent)
        assert isinstance(self.configFileConformityChecked, ConfigFileStateEvent)
        assert isinstance(self.configFileConformityChecked, ConfigFileStateChanged)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileConformityChecked.set_target_from_file, self.configFileConformityChecked.set_target_from_instance):
            self.configFileConformityChecked.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileConformityChecked.targetClassUuid == sourceFile.uuid
            assert self.configFileConformityChecked.targetFilePath == sourceFile.filePath
            assert self.configFileConformityChecked.targetConfigIsValid == True
            assert self.configFileConformityChecked.targetConfigFormat == "toml"
            assert self.configFileConformityChecked.targetConfigIsComplete == True

            checksum = self.configFileConformityChecked.checksum
            assert setTarget(basicFile) == False
            assert self.configFileConformityChecked.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileConformityChecked()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileConformityChecked(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileConformityChecked(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileConformityChecked(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileConformityChecked, attrName, newValue)
            assert getattr(self.configFileConformityChecked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileConformityChecked, attrName, badValue)

            assert getattr(self.configFileConformityChecked, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileConformityChecked, attrName)
            assert getattr(self.configFileConformityChecked, f"check_{attrName}_conformity")() == True

            setattr(self.configFileConformityChecked, f"_{attrName}", badValue)
            assert getattr(self.configFileConformityChecked, f"check_{attrName}_conformity")() == False
            assert self.configFileConformityChecked.check_attributes_conformity() == False
            assert self.configFileConformityChecked.to_dict() == {}
            assert str(self.configFileConformityChecked) == "class not conform"

            setattr(self.configFileConformityChecked, f"_{attrName}", goodValue)
            assert self.configFileConformityChecked.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileConformityChecked.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileConformityChecked.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileConformityChecked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileConformityChecked
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileConformityChecked.to_dict()
        checksum = self.configFileConformityChecked.checksum

        assert self.configFileConformityChecked.update("not_a_dict") == False
        assert self.configFileConformityChecked.update({"unknownKey": 1}) == False
        assert self.configFileConformityChecked.from_dict("not_a_dict") == False
        assert self.configFileConformityChecked.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileConformityChecked.checksum == checksum

        with mock.patch.object(FileConformityChecked, "to_dict", return_value=False):
            assert self.configFileConformityChecked.to_dict() == {}
        with mock.patch.object(FileConformityChecked, "from_dict", return_value=False):
            assert self.configFileConformityChecked.from_dict(data) == False
        with mock.patch.object(FileConformityChecked, "check_attributes_conformity", return_value=False):
            assert self.configFileConformityChecked.check_attributes_conformity() == False

        self.configFileConformityChecked.lock()
        assert self.configFileConformityChecked.update({"targetConfigIsValid": False}) == False
        assert self.configFileConformityChecked.from_dict(data) == False