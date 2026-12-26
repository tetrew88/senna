"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileIdentityUpdated import *

class Test_configFileIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the ConfigFileIdentityUpdated

            attribute:
                configFileIdentityUpdated: class to test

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
        self.configFileIdentityUpdated = ConfigFileIdentityUpdated(
            id=1,
            metadataField="identity",
            modifiedKeys=["className", "classCode"],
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
            event="config file identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileIdentityUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileIdentityUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileIdentityUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileIdentityUpdated, ConfigFileIdentityUpdated)
        assert isinstance(self.configFileIdentityUpdated, FileMetadataEvent)
        assert isinstance(self.configFileIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.configFileIdentityUpdated, ConfigFileEvent)
        assert isinstance(self.configFileIdentityUpdated, ClassEvent)
        assert isinstance(self.configFileIdentityUpdated, Event)
        assert isinstance(self.configFileIdentityUpdated, MainClass)
        assert isinstance(self.configFileIdentityUpdated, Exception)

        assert self.configFileIdentityUpdated.id == 1
        assert self.configFileIdentityUpdated.metadataField == "identity"
        assert self.configFileIdentityUpdated.modifiedKeys == ["className", "classCode"]
        assert self.configFileIdentityUpdated.targetFilePath == "data/report.toml"
        assert self.configFileIdentityUpdated.targetFileName == "report.toml"
        assert self.configFileIdentityUpdated.targetFileSize == 100
        assert self.configFileIdentityUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileIdentityUpdated.targetId == 42
        assert self.configFileIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileIdentityUpdated.eventType == "configFileMetadataEvent"
        assert self.configFileIdentityUpdated.event == "config file identity updated"
        assert self.configFileIdentityUpdated.classType == "ConfigFileIdentityUpdated"
        assert self.configFileIdentityUpdated.className == "ConfigFileIdentityUpdated"
        assert self.configFileIdentityUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileIdentityUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "identity"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileMetadataEvent"
        assert defaultEvt.event == "config file identity updated"
        assert defaultEvt.classType == "ConfigFileIdentityUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileIdentityUpdated):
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
            ConfigFileIdentityUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            ConfigFileIdentityUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ConfigFileIdentityUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileIdentityUpdated.to_dict()
        createdEvent = ConfigFileIdentityUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileIdentityUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileIdentityUpdated.__init_from_dict__({"metadataField": "identity"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileIdentityUpdated.to_json()
        createdEvent = ConfigFileIdentityUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileIdentityUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileIdentityUpdated.__init_from_json__(json.dumps({"metadataField": "identity"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileIdentityUpdated.to_bytes()
        createdEvent = ConfigFileIdentityUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileIdentityUpdated)
        assert isinstance(createdEvent, FileMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileIdentityUpdated.__init_from_bytes__(json.dumps({"metadataField": "identity"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileIdentityUpdated.set_target_from_file, self.configFileIdentityUpdated.set_target_from_instance):
            self.configFileIdentityUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileIdentityUpdated.targetId == 55
            assert self.configFileIdentityUpdated.targetClassUuid == sourceFile.uuid
            assert self.configFileIdentityUpdated.targetClassName == "CustomFile"
            assert self.configFileIdentityUpdated.targetClassId == 12
            assert self.configFileIdentityUpdated.targetClassCode == 0x120
            assert self.configFileIdentityUpdated.targetFilePath == sourceFile.filePath
            assert self.configFileIdentityUpdated.targetFileName == sourceFile.fileName
            assert self.configFileIdentityUpdated.targetFileSize == sourceFile.fileSize
            assert self.configFileIdentityUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileIdentityUpdated.targetId == 55
            assert self.configFileIdentityUpdated.targetFileSize == sourceFile.fileSize

        self.configFileIdentityUpdated.lock()
        assert self.configFileIdentityUpdated.set_target_from_file(sourceFile) == False
        assert self.configFileIdentityUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileIdentityUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileIdentityUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileIdentityUpdated.update({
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
        assert self.configFileIdentityUpdated.targetFilePath == "data/updated.toml"
        assert self.configFileIdentityUpdated.targetFileName == "updated.toml"
        assert self.configFileIdentityUpdated.targetFileSize == 88
        assert self.configFileIdentityUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileIdentityUpdated.targetId == 43
        assert self.configFileIdentityUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileIdentityUpdated(
            modifiedKeys=['description', 'tags'],
            metadataField="identity_identity",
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
            event="config file identity updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileIdentityUpdated_identity",
            description="instance of config file identity updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileIdentityUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file identity updated event_identity",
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
                ConfigFileIdentityUpdated.__init_from_dict__(instance.to_dict()),
                ConfigFileIdentityUpdated.__init_from_json__(instance.to_json()),
                ConfigFileIdentityUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileIdentityUpdated, FileEvent)
        assert isinstance(self.configFileIdentityUpdated, FileMetadataEvent)
        assert isinstance(self.configFileIdentityUpdated, FileIdentityUpdated)
        assert isinstance(self.configFileIdentityUpdated, ConfigFileEvent)
        assert isinstance(self.configFileIdentityUpdated, ConfigFileMetadataEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileIdentityUpdated.set_target_from_file, self.configFileIdentityUpdated.set_target_from_instance):
            self.configFileIdentityUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileIdentityUpdated.targetClassUuid == sourceFile.uuid
            assert self.configFileIdentityUpdated.targetFilePath == sourceFile.filePath
            assert self.configFileIdentityUpdated.targetConfigIsValid == True
            assert self.configFileIdentityUpdated.targetConfigFormat == "toml"
            assert self.configFileIdentityUpdated.targetConfigIsComplete == True

            checksum = self.configFileIdentityUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.configFileIdentityUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileIdentityUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileIdentityUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileIdentityUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileIdentityUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileIdentityUpdated, attrName, newValue)
            assert getattr(self.configFileIdentityUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileIdentityUpdated, attrName, badValue)

            assert getattr(self.configFileIdentityUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileIdentityUpdated, attrName)
            assert getattr(self.configFileIdentityUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.configFileIdentityUpdated, f"_{attrName}", badValue)
            assert getattr(self.configFileIdentityUpdated, f"check_{attrName}_conformity")() == False
            assert self.configFileIdentityUpdated.check_attributes_conformity() == False
            assert self.configFileIdentityUpdated.to_dict() == {}
            assert str(self.configFileIdentityUpdated) == "class not conform"

            setattr(self.configFileIdentityUpdated, f"_{attrName}", goodValue)
            assert self.configFileIdentityUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileIdentityUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileIdentityUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileIdentityUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileIdentityUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileIdentityUpdated.to_dict()
        checksum = self.configFileIdentityUpdated.checksum

        assert self.configFileIdentityUpdated.update("not_a_dict") == False
        assert self.configFileIdentityUpdated.update({"unknownKey": 1}) == False
        assert self.configFileIdentityUpdated.from_dict("not_a_dict") == False
        assert self.configFileIdentityUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileIdentityUpdated.checksum == checksum

        with mock.patch.object(FileIdentityUpdated, "to_dict", return_value=False):
            assert self.configFileIdentityUpdated.to_dict() == {}
        with mock.patch.object(FileIdentityUpdated, "from_dict", return_value=False):
            assert self.configFileIdentityUpdated.from_dict(data) == False
        with mock.patch.object(FileIdentityUpdated, "check_attributes_conformity", return_value=False):
            assert self.configFileIdentityUpdated.check_attributes_conformity() == False

        self.configFileIdentityUpdated.lock()
        assert self.configFileIdentityUpdated.update({"targetConfigIsValid": False}) == False
        assert self.configFileIdentityUpdated.from_dict(data) == False