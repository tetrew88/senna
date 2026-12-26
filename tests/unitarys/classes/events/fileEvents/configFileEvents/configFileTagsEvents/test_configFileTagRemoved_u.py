"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagRemoved import *

class Test_configFileTagRemoved_u(unittest.TestCase):
    """
        testing class of the ConfigFileTagRemoved

            attribute:
                configFileTagRemoved: class to test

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
        self.configFileTagRemoved = ConfigFileTagRemoved(
            id=1,
            targetTag="deprecated_tag",
            tagAction="removed",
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
            eventType="configFileTagRemoved",
            event="config file tag removed",
            subEvent="tagRemoved",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileTagRemoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagRemovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileTagRemoved, ConfigFileTagRemoved)
        assert isinstance(self.configFileTagRemoved, FileTagsEvent)
        assert isinstance(self.configFileTagRemoved, ClassTagsEvent)
        assert isinstance(self.configFileTagRemoved, ConfigFileEvent)
        assert isinstance(self.configFileTagRemoved, ClassEvent)
        assert isinstance(self.configFileTagRemoved, Event)
        assert isinstance(self.configFileTagRemoved, MainClass)
        assert isinstance(self.configFileTagRemoved, Exception)

        assert self.configFileTagRemoved.id == 1
        assert self.configFileTagRemoved.targetTag == "deprecated_tag"
        assert self.configFileTagRemoved.tagAction == "removed"
        assert self.configFileTagRemoved.targetFilePath == "data/report.toml"
        assert self.configFileTagRemoved.targetFileName == "report.toml"
        assert self.configFileTagRemoved.targetFileSize == 100
        assert self.configFileTagRemoved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileTagRemoved.targetId == 42
        assert self.configFileTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileTagRemoved.targetClassName == "TestTargetFile"
        assert self.configFileTagRemoved.targetClassId == 10
        assert self.configFileTagRemoved.targetClassCode == 0x100
        assert self.configFileTagRemoved.eventType == "configFileTagRemoved"
        assert self.configFileTagRemoved.event == "config file tag removed"
        assert self.configFileTagRemoved.classType == "ConfigFileTagRemoved"
        assert self.configFileTagRemoved.className == "ConfigFileTagRemoved"
        assert self.configFileTagRemoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagRemoved = ConfigFileTagRemoved(readOnly=False)
        assert defaultFileTagRemoved.id == 0
        assert defaultFileTagRemoved.targetTag == ""
        assert defaultFileTagRemoved.tagAction == "removed"
        assert defaultFileTagRemoved.targetId == 0
        assert defaultFileTagRemoved.targetClassUuid == ""
        assert defaultFileTagRemoved.eventType == "configFileTagsEvent"
        assert defaultFileTagRemoved.event == "config file tag removed"
        assert defaultFileTagRemoved.classType == "ConfigFileTagRemoved"
        assert defaultFileTagRemoved.className == "ConfigFileTagRemoved"
        assert defaultFileTagRemoved.isConform == True

        with self.assertRaises(ConfigFileTagRemoved):
            raise defaultFileTagRemoved

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(ConfigFileEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(Event):
            raise defaultFileTagRemoved

        with self.assertRaises(TypeError):
            ConfigFileTagRemoved(targetTag=123)
        with self.assertRaises(TypeError):
            ConfigFileTagRemoved(tagAction=123)
        with self.assertRaises(TypeError):
            ConfigFileTagRemoved(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileTagRemoved.to_dict()
        createdEvent = ConfigFileTagRemoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "configFileTagRemoved"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTagRemoved.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ConfigFileTagRemoved.__init_from_dict__({"targetTag": "deprecated_tag"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileTagRemoved.to_json()
        createdEvent = ConfigFileTagRemoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.configFileTagRemoved.id
        assert createdEvent.targetTag == self.configFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.configFileTagRemoved.tagAction
        assert createdEvent.targetId == self.configFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTagRemoved.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ConfigFileTagRemoved.__init_from_json__(json.dumps({"targetTag": "deprecated_tag"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileTagRemoved.to_bytes()
        createdEvent = ConfigFileTagRemoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.configFileTagRemoved.id
        assert createdEvent.targetTag == self.configFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.configFileTagRemoved.tagAction
        assert createdEvent.targetId == self.configFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTagRemoved.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ConfigFileTagRemoved.__init_from_bytes__(json.dumps({"targetTag": "deprecated_tag"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileTagRemoved.set_target_from_file, self.configFileTagRemoved.set_target_from_instance):
            self.configFileTagRemoved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileTagRemoved.targetId == 55
            assert self.configFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.configFileTagRemoved.targetClassName == "CustomFile"
            assert self.configFileTagRemoved.targetClassId == 12
            assert self.configFileTagRemoved.targetClassCode == 0x120
            assert self.configFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.configFileTagRemoved.targetFileName == sourceFile.fileName
            assert self.configFileTagRemoved.targetFileSize == sourceFile.fileSize
            assert self.configFileTagRemoved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileTagRemoved.targetId == 55
            assert self.configFileTagRemoved.targetFileSize == sourceFile.fileSize

        self.configFileTagRemoved.lock()
        assert self.configFileTagRemoved.set_target_from_file(sourceFile) == False
        assert self.configFileTagRemoved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileTagRemoved.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileTagRemoved.update({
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
        assert self.configFileTagRemoved.targetFilePath == "data/updated.toml"
        assert self.configFileTagRemoved.targetFileName == "updated.toml"
        assert self.configFileTagRemoved.targetFileSize == 88
        assert self.configFileTagRemoved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileTagRemoved.targetId == 43
        assert self.configFileTagRemoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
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
            eventType="fileTagsEvent_identity",
            event="config file tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagRemoved_identity",
            description="instance of config file tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file tag removed event_identity",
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
                ConfigFileTagRemoved.__init_from_dict__(instance.to_dict()),
                ConfigFileTagRemoved.__init_from_json__(instance.to_json()),
                ConfigFileTagRemoved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileTagRemoved, FileEvent)
        assert isinstance(self.configFileTagRemoved, FileTagsEvent)
        assert isinstance(self.configFileTagRemoved, FileTagRemoved)
        assert isinstance(self.configFileTagRemoved, ConfigFileEvent)
        assert isinstance(self.configFileTagRemoved, ConfigFileTagsEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileTagRemoved.set_target_from_file, self.configFileTagRemoved.set_target_from_instance):
            self.configFileTagRemoved.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.configFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.configFileTagRemoved.targetConfigIsValid == True
            assert self.configFileTagRemoved.targetConfigFormat == "toml"
            assert self.configFileTagRemoved.targetConfigIsComplete == True

            checksum = self.configFileTagRemoved.checksum
            assert setTarget(basicFile) == False
            assert self.configFileTagRemoved.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileTagRemoved()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileTagRemoved(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileTagRemoved(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileTagRemoved(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileTagRemoved, attrName, newValue)
            assert getattr(self.configFileTagRemoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileTagRemoved, attrName, badValue)

            assert getattr(self.configFileTagRemoved, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileTagRemoved, attrName)
            assert getattr(self.configFileTagRemoved, f"check_{attrName}_conformity")() == True

            setattr(self.configFileTagRemoved, f"_{attrName}", badValue)
            assert getattr(self.configFileTagRemoved, f"check_{attrName}_conformity")() == False
            assert self.configFileTagRemoved.check_attributes_conformity() == False
            assert self.configFileTagRemoved.to_dict() == {}
            assert str(self.configFileTagRemoved) == "class not conform"

            setattr(self.configFileTagRemoved, f"_{attrName}", goodValue)
            assert self.configFileTagRemoved.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileTagRemoved.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileTagRemoved.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileTagRemoved
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileTagRemoved.to_dict()
        checksum = self.configFileTagRemoved.checksum

        assert self.configFileTagRemoved.update("not_a_dict") == False
        assert self.configFileTagRemoved.update({"unknownKey": 1}) == False
        assert self.configFileTagRemoved.from_dict("not_a_dict") == False
        assert self.configFileTagRemoved.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileTagRemoved.checksum == checksum

        with mock.patch.object(FileTagRemoved, "to_dict", return_value=False):
            assert self.configFileTagRemoved.to_dict() == {}
        with mock.patch.object(FileTagRemoved, "from_dict", return_value=False):
            assert self.configFileTagRemoved.from_dict(data) == False
        with mock.patch.object(FileTagRemoved, "check_attributes_conformity", return_value=False):
            assert self.configFileTagRemoved.check_attributes_conformity() == False

        self.configFileTagRemoved.lock()
        assert self.configFileTagRemoved.update({"targetConfigIsValid": False}) == False
        assert self.configFileTagRemoved.from_dict(data) == False