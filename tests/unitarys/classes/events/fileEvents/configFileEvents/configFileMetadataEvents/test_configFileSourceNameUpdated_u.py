"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileSourceNameUpdated import *

class Test_configFileSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the ConfigFileSourceNameUpdated

            attribute:
                configFileSourceNameUpdated: class to test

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
        self.configFileSourceNameUpdated = ConfigFileSourceNameUpdated(
            id=1,
            metadataField="sourceName",
            modifiedKeys=[],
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
            event="config file source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileSourceNameUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileSourceNameUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSourceNameUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileSourceNameUpdated, ConfigFileSourceNameUpdated)
        assert isinstance(self.configFileSourceNameUpdated, FileMetadataEvent)
        assert isinstance(self.configFileSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.configFileSourceNameUpdated, ConfigFileEvent)
        assert isinstance(self.configFileSourceNameUpdated, ClassEvent)
        assert isinstance(self.configFileSourceNameUpdated, Event)
        assert isinstance(self.configFileSourceNameUpdated, MainClass)
        assert isinstance(self.configFileSourceNameUpdated, Exception)

        assert self.configFileSourceNameUpdated.id == 1
        assert self.configFileSourceNameUpdated.metadataField == "sourceName"
        assert self.configFileSourceNameUpdated.modifiedKeys == []
        assert self.configFileSourceNameUpdated.targetFilePath == "data/report.toml"
        assert self.configFileSourceNameUpdated.targetFileName == "report.toml"
        assert self.configFileSourceNameUpdated.targetFileSize == 100
        assert self.configFileSourceNameUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileSourceNameUpdated.targetId == 42
        assert self.configFileSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileSourceNameUpdated.eventType == "configFileMetadataEvent"
        assert self.configFileSourceNameUpdated.event == "config file source name updated"
        assert self.configFileSourceNameUpdated.classType == "ConfigFileSourceNameUpdated"
        assert self.configFileSourceNameUpdated.className == "ConfigFileSourceNameUpdated"
        assert self.configFileSourceNameUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileSourceNameUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "sourceName"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileMetadataEvent"
        assert defaultEvt.event == "config file source name updated"
        assert defaultEvt.classType == "ConfigFileSourceNameUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileSourceNameUpdated):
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
            ConfigFileSourceNameUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            ConfigFileSourceNameUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ConfigFileSourceNameUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileSourceNameUpdated.to_dict()
        createdEvent = ConfigFileSourceNameUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileSourceNameUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileSourceNameUpdated.__init_from_dict__({"metadataField": "sourceName"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileSourceNameUpdated.to_json()
        createdEvent = ConfigFileSourceNameUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileSourceNameUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileSourceNameUpdated.__init_from_json__(json.dumps({"metadataField": "sourceName"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileSourceNameUpdated.to_bytes()
        createdEvent = ConfigFileSourceNameUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileSourceNameUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileSourceNameUpdated.__init_from_bytes__(json.dumps({"metadataField": "sourceName"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileSourceNameUpdated.set_target_from_file, self.configFileSourceNameUpdated.set_target_from_instance):
            self.configFileSourceNameUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileSourceNameUpdated.targetId == 55
            assert self.configFileSourceNameUpdated.targetClassUuid == sourceFile.uuid
            assert self.configFileSourceNameUpdated.targetClassName == "CustomFile"
            assert self.configFileSourceNameUpdated.targetClassId == 12
            assert self.configFileSourceNameUpdated.targetClassCode == 0x120
            assert self.configFileSourceNameUpdated.targetFilePath == sourceFile.filePath
            assert self.configFileSourceNameUpdated.targetFileName == sourceFile.fileName
            assert self.configFileSourceNameUpdated.targetFileSize == sourceFile.fileSize
            assert self.configFileSourceNameUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileSourceNameUpdated.targetId == 55
            assert self.configFileSourceNameUpdated.targetFileSize == sourceFile.fileSize

        self.configFileSourceNameUpdated.lock()
        assert self.configFileSourceNameUpdated.set_target_from_file(sourceFile) == False
        assert self.configFileSourceNameUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileSourceNameUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileSourceNameUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileSourceNameUpdated.update({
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
        assert self.configFileSourceNameUpdated.targetFilePath == "data/updated.toml"
        assert self.configFileSourceNameUpdated.targetFileName == "updated.toml"
        assert self.configFileSourceNameUpdated.targetFileSize == 88
        assert self.configFileSourceNameUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileSourceNameUpdated.targetId == 43
        assert self.configFileSourceNameUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileSourceNameUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="sourceName_identity",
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
            event="config file source name updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSourceNameUpdated_identity",
            description="instance of config file source name updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSourceNameUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file source name updated event_identity",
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
                ConfigFileSourceNameUpdated.__init_from_dict__(instance.to_dict()),
                ConfigFileSourceNameUpdated.__init_from_json__(instance.to_json()),
                ConfigFileSourceNameUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileSourceNameUpdated, FileEvent)
        assert isinstance(self.configFileSourceNameUpdated, FileMetadataEvent)
        assert isinstance(self.configFileSourceNameUpdated, FileSourceNameUpdated)
        assert isinstance(self.configFileSourceNameUpdated, ConfigFileEvent)
        assert isinstance(self.configFileSourceNameUpdated, ConfigFileMetadataEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileSourceNameUpdated.set_target_from_file, self.configFileSourceNameUpdated.set_target_from_instance):
            self.configFileSourceNameUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileSourceNameUpdated.targetClassUuid == sourceFile.uuid
            assert self.configFileSourceNameUpdated.targetFilePath == sourceFile.filePath
            assert self.configFileSourceNameUpdated.targetConfigIsValid == True
            assert self.configFileSourceNameUpdated.targetConfigFormat == "toml"
            assert self.configFileSourceNameUpdated.targetConfigIsComplete == True

            checksum = self.configFileSourceNameUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.configFileSourceNameUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileSourceNameUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileSourceNameUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileSourceNameUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileSourceNameUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileSourceNameUpdated, attrName, newValue)
            assert getattr(self.configFileSourceNameUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileSourceNameUpdated, attrName, badValue)

            assert getattr(self.configFileSourceNameUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileSourceNameUpdated, attrName)
            assert getattr(self.configFileSourceNameUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.configFileSourceNameUpdated, f"_{attrName}", badValue)
            assert getattr(self.configFileSourceNameUpdated, f"check_{attrName}_conformity")() == False
            assert self.configFileSourceNameUpdated.check_attributes_conformity() == False
            assert self.configFileSourceNameUpdated.to_dict() == {}
            assert str(self.configFileSourceNameUpdated) == "class not conform"

            setattr(self.configFileSourceNameUpdated, f"_{attrName}", goodValue)
            assert self.configFileSourceNameUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileSourceNameUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileSourceNameUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileSourceNameUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileSourceNameUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileSourceNameUpdated.to_dict()
        checksum = self.configFileSourceNameUpdated.checksum

        assert self.configFileSourceNameUpdated.update("not_a_dict") == False
        assert self.configFileSourceNameUpdated.update({"unknownKey": 1}) == False
        assert self.configFileSourceNameUpdated.from_dict("not_a_dict") == False
        assert self.configFileSourceNameUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileSourceNameUpdated.checksum == checksum

        with mock.patch.object(FileSourceNameUpdated, "to_dict", return_value=False):
            assert self.configFileSourceNameUpdated.to_dict() == {}
        with mock.patch.object(FileSourceNameUpdated, "from_dict", return_value=False):
            assert self.configFileSourceNameUpdated.from_dict(data) == False
        with mock.patch.object(FileSourceNameUpdated, "check_attributes_conformity", return_value=False):
            assert self.configFileSourceNameUpdated.check_attributes_conformity() == False

        self.configFileSourceNameUpdated.lock()
        assert self.configFileSourceNameUpdated.update({"targetConfigIsValid": False}) == False
        assert self.configFileSourceNameUpdated.from_dict(data) == False