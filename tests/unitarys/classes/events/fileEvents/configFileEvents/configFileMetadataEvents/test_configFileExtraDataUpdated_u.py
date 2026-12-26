"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileExtraDataUpdated import *

class Test_configFileExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the ConfigFileExtraDataUpdated

            attribute:
                configFileExtraDataUpdated: class to test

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
        self.configFileExtraDataUpdated = ConfigFileExtraDataUpdated(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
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
            event="config file extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileExtraDataUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileExtraDataUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileExtraDataUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileExtraDataUpdated, ConfigFileExtraDataUpdated)
        assert isinstance(self.configFileExtraDataUpdated, FileMetadataEvent)
        assert isinstance(self.configFileExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.configFileExtraDataUpdated, ConfigFileEvent)
        assert isinstance(self.configFileExtraDataUpdated, ClassEvent)
        assert isinstance(self.configFileExtraDataUpdated, Event)
        assert isinstance(self.configFileExtraDataUpdated, MainClass)
        assert isinstance(self.configFileExtraDataUpdated, Exception)

        assert self.configFileExtraDataUpdated.id == 1
        assert self.configFileExtraDataUpdated.metadataField == "extraData"
        assert self.configFileExtraDataUpdated.modifiedKeys == ["timeout", "retries"]
        assert self.configFileExtraDataUpdated.targetFilePath == "data/report.toml"
        assert self.configFileExtraDataUpdated.targetFileName == "report.toml"
        assert self.configFileExtraDataUpdated.targetFileSize == 100
        assert self.configFileExtraDataUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileExtraDataUpdated.targetId == 42
        assert self.configFileExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileExtraDataUpdated.targetClassName == "TestTargetFile"
        assert self.configFileExtraDataUpdated.targetClassId == 10
        assert self.configFileExtraDataUpdated.targetClassCode == 0x100
        assert self.configFileExtraDataUpdated.eventType == "configFileMetadataEvent"
        assert self.configFileExtraDataUpdated.event == "config file extra data updated"
        assert self.configFileExtraDataUpdated.classType == "ConfigFileExtraDataUpdated"
        assert self.configFileExtraDataUpdated.className == "ConfigFileExtraDataUpdated"
        assert self.configFileExtraDataUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileExtraDataUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "extraData"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "configFileMetadataEvent"
        assert defaultEvt.event == "config file extra data updated"
        assert defaultEvt.classType == "ConfigFileExtraDataUpdated"
        assert defaultEvt.className == "ConfigFileExtraDataUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileExtraDataUpdated):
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
            ConfigFileExtraDataUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            ConfigFileExtraDataUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ConfigFileExtraDataUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileExtraDataUpdated.to_dict()
        createdEvent = ConfigFileExtraDataUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileExtraDataUpdated)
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
            ConfigFileExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileExtraDataUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileExtraDataUpdated.to_json()
        createdEvent = ConfigFileExtraDataUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.configFileExtraDataUpdated.id
        assert createdEvent.metadataField == self.configFileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.configFileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileExtraDataUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileExtraDataUpdated.to_bytes()
        createdEvent = ConfigFileExtraDataUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileExtraDataUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.id == self.configFileExtraDataUpdated.id
        assert createdEvent.metadataField == self.configFileExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.configFileExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileExtraDataUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileExtraDataUpdated.set_target_from_file, self.configFileExtraDataUpdated.set_target_from_instance):
            self.configFileExtraDataUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileExtraDataUpdated.targetId == 55
            assert self.configFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.configFileExtraDataUpdated.targetClassName == "CustomFile"
            assert self.configFileExtraDataUpdated.targetClassId == 12
            assert self.configFileExtraDataUpdated.targetClassCode == 0x120
            assert self.configFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.configFileExtraDataUpdated.targetFileName == sourceFile.fileName
            assert self.configFileExtraDataUpdated.targetFileSize == sourceFile.fileSize
            assert self.configFileExtraDataUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileExtraDataUpdated.targetId == 55
            assert self.configFileExtraDataUpdated.targetFileSize == sourceFile.fileSize

        self.configFileExtraDataUpdated.lock()
        assert self.configFileExtraDataUpdated.set_target_from_file(sourceFile) == False
        assert self.configFileExtraDataUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileExtraDataUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileExtraDataUpdated.update({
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
        assert self.configFileExtraDataUpdated.targetFilePath == "data/updated.toml"
        assert self.configFileExtraDataUpdated.targetFileName == "updated.toml"
        assert self.configFileExtraDataUpdated.targetFileSize == 88
        assert self.configFileExtraDataUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileExtraDataUpdated.targetId == 43
        assert self.configFileExtraDataUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileExtraDataUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="extraData_identity",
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
            event="config file extra data updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileExtraDataUpdated_identity",
            description="instance of config file extra data updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileExtraDataUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file extra data updated event_identity",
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
                ConfigFileExtraDataUpdated.__init_from_dict__(instance.to_dict()),
                ConfigFileExtraDataUpdated.__init_from_json__(instance.to_json()),
                ConfigFileExtraDataUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileExtraDataUpdated, FileEvent)
        assert isinstance(self.configFileExtraDataUpdated, FileMetadataEvent)
        assert isinstance(self.configFileExtraDataUpdated, FileExtraDataUpdated)
        assert isinstance(self.configFileExtraDataUpdated, ConfigFileEvent)
        assert isinstance(self.configFileExtraDataUpdated, ConfigFileMetadataEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileExtraDataUpdated.set_target_from_file, self.configFileExtraDataUpdated.set_target_from_instance):
            self.configFileExtraDataUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileExtraDataUpdated.targetClassUuid == sourceFile.uuid
            assert self.configFileExtraDataUpdated.targetFilePath == sourceFile.filePath
            assert self.configFileExtraDataUpdated.targetConfigIsValid == True
            assert self.configFileExtraDataUpdated.targetConfigFormat == "toml"
            assert self.configFileExtraDataUpdated.targetConfigIsComplete == True

            checksum = self.configFileExtraDataUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.configFileExtraDataUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileExtraDataUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileExtraDataUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileExtraDataUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileExtraDataUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileExtraDataUpdated, attrName, newValue)
            assert getattr(self.configFileExtraDataUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileExtraDataUpdated, attrName, badValue)

            assert getattr(self.configFileExtraDataUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileExtraDataUpdated, attrName)
            assert getattr(self.configFileExtraDataUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.configFileExtraDataUpdated, f"_{attrName}", badValue)
            assert getattr(self.configFileExtraDataUpdated, f"check_{attrName}_conformity")() == False
            assert self.configFileExtraDataUpdated.check_attributes_conformity() == False
            assert self.configFileExtraDataUpdated.to_dict() == {}
            assert str(self.configFileExtraDataUpdated) == "class not conform"

            setattr(self.configFileExtraDataUpdated, f"_{attrName}", goodValue)
            assert self.configFileExtraDataUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileExtraDataUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileExtraDataUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileExtraDataUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileExtraDataUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileExtraDataUpdated.to_dict()
        checksum = self.configFileExtraDataUpdated.checksum

        assert self.configFileExtraDataUpdated.update("not_a_dict") == False
        assert self.configFileExtraDataUpdated.update({"unknownKey": 1}) == False
        assert self.configFileExtraDataUpdated.from_dict("not_a_dict") == False
        assert self.configFileExtraDataUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileExtraDataUpdated.checksum == checksum

        with mock.patch.object(FileExtraDataUpdated, "to_dict", return_value=False):
            assert self.configFileExtraDataUpdated.to_dict() == {}
        with mock.patch.object(FileExtraDataUpdated, "from_dict", return_value=False):
            assert self.configFileExtraDataUpdated.from_dict(data) == False
        with mock.patch.object(FileExtraDataUpdated, "check_attributes_conformity", return_value=False):
            assert self.configFileExtraDataUpdated.check_attributes_conformity() == False

        self.configFileExtraDataUpdated.lock()
        assert self.configFileExtraDataUpdated.update({"targetConfigIsValid": False}) == False
        assert self.configFileExtraDataUpdated.from_dict(data) == False