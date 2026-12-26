"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagsUpdated import *

class Test_configFileTagsUpdated_u(unittest.TestCase):
    """
        testing class of the ConfigFileTagsUpdated

            attribute:
                configFileTagsUpdated: class to test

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
        self.configFileTagsUpdated = ConfigFileTagsUpdated(
            id=1,
            tagAction="updated",
            targetTag="production",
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
            eventType="configFileTagsEvent",
            event="config file tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileTagsUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileTagsUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagsUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileTagsUpdated, ConfigFileTagsUpdated)
        assert isinstance(self.configFileTagsUpdated, FileTagsEvent)
        assert isinstance(self.configFileTagsUpdated, ClassTagsEvent)
        assert isinstance(self.configFileTagsUpdated, ConfigFileEvent)
        assert isinstance(self.configFileTagsUpdated, ClassEvent)
        assert isinstance(self.configFileTagsUpdated, Event)
        assert isinstance(self.configFileTagsUpdated, MainClass)
        assert isinstance(self.configFileTagsUpdated, Exception)

        assert self.configFileTagsUpdated.id == 1
        assert self.configFileTagsUpdated.tagAction == "updated"
        assert self.configFileTagsUpdated.targetTag == "production"
        assert self.configFileTagsUpdated.targetFilePath == "data/report.toml"
        assert self.configFileTagsUpdated.targetFileName == "report.toml"
        assert self.configFileTagsUpdated.targetFileSize == 100
        assert self.configFileTagsUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileTagsUpdated.targetId == 42
        assert self.configFileTagsUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileTagsUpdated.eventType == "configFileTagsEvent"
        assert self.configFileTagsUpdated.event == "config file tags updated"
        assert self.configFileTagsUpdated.classType == "ConfigFileTagsUpdated"
        assert self.configFileTagsUpdated.className == "ConfigFileTagsUpdated"
        assert self.configFileTagsUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileTagsUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.tagAction == "updated"
        assert defaultEvt.targetTag == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileTagsEvent"
        assert defaultEvt.event == "config file tags updated"
        assert defaultEvt.classType == "ConfigFileTagsUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileTagsUpdated):
            raise defaultEvt
        with self.assertRaises(FileTagsEvent):
            raise defaultEvt
        with self.assertRaises(ClassTagsEvent):
            raise defaultEvt
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ConfigFileTagsUpdated(tagAction=123)
        with self.assertRaises(TypeError):
            ConfigFileTagsUpdated(targetTag=123)
        with self.assertRaises(TypeError):
            ConfigFileTagsUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileTagsUpdated.to_dict()
        createdEvent = ConfigFileTagsUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileTagsUpdated)
        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTagsUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileTagsUpdated.__init_from_dict__({"tagAction": "updated"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileTagsUpdated.to_json()
        createdEvent = ConfigFileTagsUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileTagsUpdated)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTagsUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileTagsUpdated.__init_from_json__(json.dumps({"tagAction": "updated"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileTagsUpdated.to_bytes()
        createdEvent = ConfigFileTagsUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileTagsUpdated)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileTagsUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileTagsUpdated.__init_from_bytes__(json.dumps({"tagAction": "updated"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileTagsUpdated.set_target_from_file, self.configFileTagsUpdated.set_target_from_instance):
            self.configFileTagsUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileTagsUpdated.targetId == 55
            assert self.configFileTagsUpdated.targetClassUuid == sourceFile.uuid
            assert self.configFileTagsUpdated.targetClassName == "CustomFile"
            assert self.configFileTagsUpdated.targetClassId == 12
            assert self.configFileTagsUpdated.targetClassCode == 0x120
            assert self.configFileTagsUpdated.targetFilePath == sourceFile.filePath
            assert self.configFileTagsUpdated.targetFileName == sourceFile.fileName
            assert self.configFileTagsUpdated.targetFileSize == sourceFile.fileSize
            assert self.configFileTagsUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileTagsUpdated.targetId == 55
            assert self.configFileTagsUpdated.targetFileSize == sourceFile.fileSize

        self.configFileTagsUpdated.lock()
        assert self.configFileTagsUpdated.set_target_from_file(sourceFile) == False
        assert self.configFileTagsUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileTagsUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileTagsUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileTagsUpdated.update({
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
        assert self.configFileTagsUpdated.targetFilePath == "data/updated.toml"
        assert self.configFileTagsUpdated.targetFileName == "updated.toml"
        assert self.configFileTagsUpdated.targetFileSize == 88
        assert self.configFileTagsUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileTagsUpdated.targetId == 43
        assert self.configFileTagsUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileTagsUpdated(
            targetTag="_identity",
            tagAction="updated_identity",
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
            event="config file tags updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsUpdated_identity",
            description="instance of config file tags updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file tags updated event_identity",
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
                ConfigFileTagsUpdated.__init_from_dict__(instance.to_dict()),
                ConfigFileTagsUpdated.__init_from_json__(instance.to_json()),
                ConfigFileTagsUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileTagsUpdated, FileEvent)
        assert isinstance(self.configFileTagsUpdated, FileTagsEvent)
        assert isinstance(self.configFileTagsUpdated, FileTagsUpdated)
        assert isinstance(self.configFileTagsUpdated, ConfigFileEvent)
        assert isinstance(self.configFileTagsUpdated, ConfigFileTagsEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileTagsUpdated.set_target_from_file, self.configFileTagsUpdated.set_target_from_instance):
            self.configFileTagsUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileTagsUpdated.targetClassUuid == sourceFile.uuid
            assert self.configFileTagsUpdated.targetFilePath == sourceFile.filePath
            assert self.configFileTagsUpdated.targetConfigIsValid == True
            assert self.configFileTagsUpdated.targetConfigFormat == "toml"
            assert self.configFileTagsUpdated.targetConfigIsComplete == True

            checksum = self.configFileTagsUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.configFileTagsUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileTagsUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileTagsUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileTagsUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileTagsUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileTagsUpdated, attrName, newValue)
            assert getattr(self.configFileTagsUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileTagsUpdated, attrName, badValue)

            assert getattr(self.configFileTagsUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileTagsUpdated, attrName)
            assert getattr(self.configFileTagsUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.configFileTagsUpdated, f"_{attrName}", badValue)
            assert getattr(self.configFileTagsUpdated, f"check_{attrName}_conformity")() == False
            assert self.configFileTagsUpdated.check_attributes_conformity() == False
            assert self.configFileTagsUpdated.to_dict() == {}
            assert str(self.configFileTagsUpdated) == "class not conform"

            setattr(self.configFileTagsUpdated, f"_{attrName}", goodValue)
            assert self.configFileTagsUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileTagsUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileTagsUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileTagsUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileTagsUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileTagsUpdated.to_dict()
        checksum = self.configFileTagsUpdated.checksum

        assert self.configFileTagsUpdated.update("not_a_dict") == False
        assert self.configFileTagsUpdated.update({"unknownKey": 1}) == False
        assert self.configFileTagsUpdated.from_dict("not_a_dict") == False
        assert self.configFileTagsUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileTagsUpdated.checksum == checksum

        with mock.patch.object(FileTagsUpdated, "to_dict", return_value=False):
            assert self.configFileTagsUpdated.to_dict() == {}
        with mock.patch.object(FileTagsUpdated, "from_dict", return_value=False):
            assert self.configFileTagsUpdated.from_dict(data) == False
        with mock.patch.object(FileTagsUpdated, "check_attributes_conformity", return_value=False):
            assert self.configFileTagsUpdated.check_attributes_conformity() == False

        self.configFileTagsUpdated.lock()
        assert self.configFileTagsUpdated.update({"targetConfigIsValid": False}) == False
        assert self.configFileTagsUpdated.from_dict(data) == False