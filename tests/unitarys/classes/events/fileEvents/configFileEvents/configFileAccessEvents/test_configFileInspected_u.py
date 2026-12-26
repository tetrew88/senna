"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileInspected import *

class Test_configFileInspected_u(unittest.TestCase):
    """
        testing class of the ConfigFileInspected

            attribute:
                configFileInspected: class to test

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
        self.configFileInspected = ConfigFileInspected(
            id=1,
            accessorName="debug_console",
            accessType="inspect",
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
            eventType="configFileAccessEvent",
            event="config file inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileInspected",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileInspected",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileInspectedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileInspected, ConfigFileInspected)
        assert isinstance(self.configFileInspected, FileAccessEvent)
        assert isinstance(self.configFileInspected, ClassAccessEvent)
        assert isinstance(self.configFileInspected, ConfigFileEvent)
        assert isinstance(self.configFileInspected, ClassEvent)
        assert isinstance(self.configFileInspected, Event)
        assert isinstance(self.configFileInspected, MainClass)
        assert isinstance(self.configFileInspected, Exception)

        assert self.configFileInspected.id == 1
        assert self.configFileInspected.accessorName == "debug_console"
        assert self.configFileInspected.accessType == "inspect"
        assert self.configFileInspected.targetFilePath == "data/report.toml"
        assert self.configFileInspected.targetFileName == "report.toml"
        assert self.configFileInspected.targetFileSize == 100
        assert self.configFileInspected.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileInspected.targetId == 42
        assert self.configFileInspected.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileInspected.eventType == "configFileAccessEvent"
        assert self.configFileInspected.event == "config file inspected"
        assert self.configFileInspected.classType == "ConfigFileInspected"
        assert self.configFileInspected.className == "ConfigFileInspected"
        assert self.configFileInspected.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileInspected(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "inspect"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileAccessEvent"
        assert defaultEvt.event == "config file inspected"
        assert defaultEvt.classType == "ConfigFileInspected"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileInspected):
            raise defaultEvt
        with self.assertRaises(FileAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ConfigFileInspected(accessorName=123)
        with self.assertRaises(TypeError):
            ConfigFileInspected(accessType=123)
        with self.assertRaises(TypeError):
            ConfigFileInspected(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileInspected.to_dict()
        createdEvent = ConfigFileInspected.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileInspected)
        assert isinstance(createdEvent, FileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileInspected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileInspected.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileInspected.to_json()
        createdEvent = ConfigFileInspected.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileInspected)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileInspected.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileInspected.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileInspected.to_bytes()
        createdEvent = ConfigFileInspected.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileInspected)
        assert isinstance(createdEvent, FileAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileInspected.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileInspected.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileInspected.set_target_from_file, self.configFileInspected.set_target_from_instance):
            self.configFileInspected.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileInspected.targetId == 55
            assert self.configFileInspected.targetClassUuid == sourceFile.uuid
            assert self.configFileInspected.targetClassName == "CustomFile"
            assert self.configFileInspected.targetClassId == 12
            assert self.configFileInspected.targetClassCode == 0x120
            assert self.configFileInspected.targetFilePath == sourceFile.filePath
            assert self.configFileInspected.targetFileName == sourceFile.fileName
            assert self.configFileInspected.targetFileSize == sourceFile.fileSize
            assert self.configFileInspected.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileInspected.targetId == 55
            assert self.configFileInspected.targetFileSize == sourceFile.fileSize

        self.configFileInspected.lock()
        assert self.configFileInspected.set_target_from_file(sourceFile) == False
        assert self.configFileInspected.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileInspected.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileInspected(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileInspected.update({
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
        assert self.configFileInspected.targetFilePath == "data/updated.toml"
        assert self.configFileInspected.targetFileName == "updated.toml"
        assert self.configFileInspected.targetFileSize == 88
        assert self.configFileInspected.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileInspected.targetId == 43
        assert self.configFileInspected.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileInspected(
            accessorName="_identity",
            accessType="inspect_identity",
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
            eventType="fileAccessEvent_identity",
            event="config file inspected_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileInspected_identity",
            description="instance of config file inspected event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileInspected_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file inspected event_identity",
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
                ConfigFileInspected.__init_from_dict__(instance.to_dict()),
                ConfigFileInspected.__init_from_json__(instance.to_json()),
                ConfigFileInspected.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileInspected, FileEvent)
        assert isinstance(self.configFileInspected, FileAccessEvent)
        assert isinstance(self.configFileInspected, FileInspected)
        assert isinstance(self.configFileInspected, ConfigFileEvent)
        assert isinstance(self.configFileInspected, ConfigFileAccessEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileInspected.set_target_from_file, self.configFileInspected.set_target_from_instance):
            self.configFileInspected.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileInspected.targetClassUuid == sourceFile.uuid
            assert self.configFileInspected.targetFilePath == sourceFile.filePath
            assert self.configFileInspected.targetConfigIsValid == True
            assert self.configFileInspected.targetConfigFormat == "toml"
            assert self.configFileInspected.targetConfigIsComplete == True

            checksum = self.configFileInspected.checksum
            assert setTarget(basicFile) == False
            assert self.configFileInspected.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileInspected()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileInspected(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileInspected(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileInspected(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileInspected, attrName, newValue)
            assert getattr(self.configFileInspected, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileInspected, attrName, badValue)

            assert getattr(self.configFileInspected, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileInspected, attrName)
            assert getattr(self.configFileInspected, f"check_{attrName}_conformity")() == True

            setattr(self.configFileInspected, f"_{attrName}", badValue)
            assert getattr(self.configFileInspected, f"check_{attrName}_conformity")() == False
            assert self.configFileInspected.check_attributes_conformity() == False
            assert self.configFileInspected.to_dict() == {}
            assert str(self.configFileInspected) == "class not conform"

            setattr(self.configFileInspected, f"_{attrName}", goodValue)
            assert self.configFileInspected.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileInspected.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileInspected.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileInspected(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileInspected
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileInspected.to_dict()
        checksum = self.configFileInspected.checksum

        assert self.configFileInspected.update("not_a_dict") == False
        assert self.configFileInspected.update({"unknownKey": 1}) == False
        assert self.configFileInspected.from_dict("not_a_dict") == False
        assert self.configFileInspected.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileInspected.checksum == checksum

        with mock.patch.object(FileInspected, "to_dict", return_value=False):
            assert self.configFileInspected.to_dict() == {}
        with mock.patch.object(FileInspected, "from_dict", return_value=False):
            assert self.configFileInspected.from_dict(data) == False
        with mock.patch.object(FileInspected, "check_attributes_conformity", return_value=False):
            assert self.configFileInspected.check_attributes_conformity() == False

        self.configFileInspected.lock()
        assert self.configFileInspected.update({"targetConfigIsValid": False}) == False
        assert self.configFileInspected.from_dict(data) == False