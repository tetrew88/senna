"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileRequiredKeysUpdated import *

class Test_configFileRequiredKeysUpdated_u(unittest.TestCase):
    """
        testing class of the ConfigFileRequiredKeysUpdated

            attribute:
                configFileRequiredKeysUpdated: class to test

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
        self.configFileRequiredKeysUpdated = ConfigFileRequiredKeysUpdated(
            id=1,
            metadataField="configRequiredKeys",
            modifiedKeys=["configRequiredKeys"],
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
            eventType="configFileMetadataEvent",
            event="config file required keys updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileRequiredKeysUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileRequiredKeysUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["filePathUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileRequiredKeysUpdated, ConfigFileRequiredKeysUpdated)
        assert isinstance(self.configFileRequiredKeysUpdated, FileMetadataEvent)
        assert isinstance(self.configFileRequiredKeysUpdated, ClassMetadataEvent)
        assert isinstance(self.configFileRequiredKeysUpdated, ConfigFileEvent)
        assert isinstance(self.configFileRequiredKeysUpdated, ClassEvent)
        assert isinstance(self.configFileRequiredKeysUpdated, Event)
        assert isinstance(self.configFileRequiredKeysUpdated, MainClass)
        assert isinstance(self.configFileRequiredKeysUpdated, Exception)

        assert self.configFileRequiredKeysUpdated.id == 1
        assert self.configFileRequiredKeysUpdated.metadataField == "configRequiredKeys"
        assert self.configFileRequiredKeysUpdated.modifiedKeys == ["configRequiredKeys"]
        assert self.configFileRequiredKeysUpdated.targetFilePath == "data/report.toml"
        assert self.configFileRequiredKeysUpdated.targetFileName == "report.toml"
        assert self.configFileRequiredKeysUpdated.targetFileSize == 100
        assert self.configFileRequiredKeysUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileRequiredKeysUpdated.targetId == 42
        assert self.configFileRequiredKeysUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileRequiredKeysUpdated.targetClassName == "TestTargetFile"
        assert self.configFileRequiredKeysUpdated.targetClassId == 10
        assert self.configFileRequiredKeysUpdated.targetClassCode == 0x100
        assert self.configFileRequiredKeysUpdated.eventType == "configFileMetadataEvent"
        assert self.configFileRequiredKeysUpdated.event == "config file required keys updated"
        assert self.configFileRequiredKeysUpdated.classType == "ConfigFileRequiredKeysUpdated"
        assert self.configFileRequiredKeysUpdated.className == "ConfigFileRequiredKeysUpdated"
        assert self.configFileRequiredKeysUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileRequiredKeysUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "configRequiredKeys"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "configFileMetadataEvent"
        assert defaultEvt.event == "config file required keys updated"
        assert defaultEvt.classType == "ConfigFileRequiredKeysUpdated"
        assert defaultEvt.className == "ConfigFileRequiredKeysUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileRequiredKeysUpdated):
            raise defaultEvt
        with self.assertRaises(FileMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ConfigFileRequiredKeysUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            ConfigFileRequiredKeysUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ConfigFileRequiredKeysUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileRequiredKeysUpdated.to_dict()
        createdEvent = ConfigFileRequiredKeysUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileRequiredKeysUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "configFileMetadataEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileRequiredKeysUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileRequiredKeysUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileRequiredKeysUpdated.to_json()
        createdEvent = ConfigFileRequiredKeysUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileRequiredKeysUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.configFileRequiredKeysUpdated.id
        assert createdEvent.metadataField == self.configFileRequiredKeysUpdated.metadataField
        assert createdEvent.modifiedKeys == self.configFileRequiredKeysUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileRequiredKeysUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileRequiredKeysUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileRequiredKeysUpdated.to_bytes()
        createdEvent = ConfigFileRequiredKeysUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileRequiredKeysUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.configFileRequiredKeysUpdated.id
        assert createdEvent.metadataField == self.configFileRequiredKeysUpdated.metadataField
        assert createdEvent.modifiedKeys == self.configFileRequiredKeysUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileRequiredKeysUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileRequiredKeysUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileRequiredKeysUpdated.set_target_from_file, self.configFileRequiredKeysUpdated.set_target_from_instance):
            self.configFileRequiredKeysUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileRequiredKeysUpdated.targetId == 55
            assert self.configFileRequiredKeysUpdated.targetClassUuid == sourceFile.uuid
            assert self.configFileRequiredKeysUpdated.targetClassName == "CustomFile"
            assert self.configFileRequiredKeysUpdated.targetClassId == 12
            assert self.configFileRequiredKeysUpdated.targetClassCode == 0x120
            assert self.configFileRequiredKeysUpdated.targetFilePath == sourceFile.filePath
            assert self.configFileRequiredKeysUpdated.targetFileName == sourceFile.fileName
            assert self.configFileRequiredKeysUpdated.targetFileSize == sourceFile.fileSize
            assert self.configFileRequiredKeysUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileRequiredKeysUpdated.targetId == 55
            assert self.configFileRequiredKeysUpdated.targetFileSize == sourceFile.fileSize

        self.configFileRequiredKeysUpdated.lock()
        assert self.configFileRequiredKeysUpdated.set_target_from_file(sourceFile) == False
        assert self.configFileRequiredKeysUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileRequiredKeysUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileRequiredKeysUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileRequiredKeysUpdated.update({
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
        assert self.configFileRequiredKeysUpdated.targetFilePath == "data/updated.toml"
        assert self.configFileRequiredKeysUpdated.targetFileName == "updated.toml"
        assert self.configFileRequiredKeysUpdated.targetFileSize == 88
        assert self.configFileRequiredKeysUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileRequiredKeysUpdated.targetId == 43
        assert self.configFileRequiredKeysUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileRequiredKeysUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="filePath_identity",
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
            eventType="fileMetadataEvent_identity",
            event="config file required keys updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FilePathUpdated_identity",
            description="instance of config file required keys updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePathUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file required keys updated event_identity",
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
                ConfigFileRequiredKeysUpdated.__init_from_dict__(instance.to_dict()),
                ConfigFileRequiredKeysUpdated.__init_from_json__(instance.to_json()),
                ConfigFileRequiredKeysUpdated.__init_from_bytes__(instance.to_bytes())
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

        assert instance.modifiedKeys is instance.modifiedKeys
        assert instance.extraData is instance.extraData
        assert instance.tags is instance.tags


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.configFileRequiredKeysUpdated, FileEvent)
        assert isinstance(self.configFileRequiredKeysUpdated, FileMetadataEvent)
        assert isinstance(self.configFileRequiredKeysUpdated, ConfigFileEvent)
        assert isinstance(self.configFileRequiredKeysUpdated, ConfigFileMetadataEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileRequiredKeysUpdated.set_target_from_file, self.configFileRequiredKeysUpdated.set_target_from_instance):
            self.configFileRequiredKeysUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileRequiredKeysUpdated.targetClassUuid == sourceFile.uuid
            assert self.configFileRequiredKeysUpdated.targetFilePath == sourceFile.filePath
            assert self.configFileRequiredKeysUpdated.targetConfigIsValid == True
            assert self.configFileRequiredKeysUpdated.targetConfigFormat == "toml"
            assert self.configFileRequiredKeysUpdated.targetConfigIsComplete == True

            checksum = self.configFileRequiredKeysUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.configFileRequiredKeysUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileRequiredKeysUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileRequiredKeysUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileRequiredKeysUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileRequiredKeysUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileRequiredKeysUpdated, attrName, newValue)
            assert getattr(self.configFileRequiredKeysUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileRequiredKeysUpdated, attrName, badValue)

            assert getattr(self.configFileRequiredKeysUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileRequiredKeysUpdated, attrName)
            assert getattr(self.configFileRequiredKeysUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.configFileRequiredKeysUpdated, f"_{attrName}", badValue)
            assert getattr(self.configFileRequiredKeysUpdated, f"check_{attrName}_conformity")() == False
            assert self.configFileRequiredKeysUpdated.check_attributes_conformity() == False
            assert self.configFileRequiredKeysUpdated.to_dict() == {}
            assert str(self.configFileRequiredKeysUpdated) == "class not conform"

            setattr(self.configFileRequiredKeysUpdated, f"_{attrName}", goodValue)
            assert self.configFileRequiredKeysUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileRequiredKeysUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileRequiredKeysUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileRequiredKeysUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileRequiredKeysUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)