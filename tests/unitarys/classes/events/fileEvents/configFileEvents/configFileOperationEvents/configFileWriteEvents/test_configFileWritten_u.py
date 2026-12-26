"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileWriteEvents.configFileWritten import *

class Test_configFileWritten_u(unittest.TestCase):
    """
        testing class of the ConfigFileWritten

            attribute:
                configFileWritten: class to test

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
        self.configFileWritten = ConfigFileWritten(
            id=1,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.toml",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileWriteEvent",
            event="config file written",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileWritten",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileWritten",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWrittenTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileWritten, ConfigFileWritten)
        assert isinstance(self.configFileWritten, FileWriteEvent)
        assert isinstance(self.configFileWritten, FileOperationEvent)
        assert isinstance(self.configFileWritten, ConfigFileEvent)
        assert isinstance(self.configFileWritten, ClassEvent)
        assert isinstance(self.configFileWritten, Event)
        assert isinstance(self.configFileWritten, MainClass)
        assert isinstance(self.configFileWritten, Exception)

        assert self.configFileWritten.id == 1
        assert self.configFileWritten.targetFilePath == "data/report.toml"
        assert self.configFileWritten.fileAction == "write"
        assert self.configFileWritten.targetFileSize == 100
        assert self.configFileWritten.targetFileName == "report.toml"
        assert self.configFileWritten.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileWritten.targetId == 42
        assert self.configFileWritten.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileWritten.eventType == "configFileWriteEvent"
        assert self.configFileWritten.event == "config file written"
        assert self.configFileWritten.classType == "ConfigFileWritten"
        assert self.configFileWritten.className == "ConfigFileWritten"
        assert self.configFileWritten.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileWritten(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "write"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileWriteEvent"
        assert defaultEvt.event == "config file written"
        assert defaultEvt.classType == "ConfigFileWritten"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileWritten):
            raise defaultEvt
        with self.assertRaises(FileWriteEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ConfigFileWritten(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileWritten(fileAction=123)
        with self.assertRaises(TypeError):
            ConfigFileWritten(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileWritten.to_dict()
        createdEvent = ConfigFileWritten.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "write"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileWritten.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileWritten.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileWritten.to_json()
        createdEvent = ConfigFileWritten.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileWritten.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileWritten.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileWritten.to_bytes()
        createdEvent = ConfigFileWritten.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileWritten.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileWritten.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileWritten.set_target_from_file, self.configFileWritten.set_target_from_instance):
            self.configFileWritten.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileWritten.targetId == 55
            assert self.configFileWritten.targetClassUuid == sourceFile.uuid
            assert self.configFileWritten.targetClassName == "CustomFile"
            assert self.configFileWritten.targetClassId == 12
            assert self.configFileWritten.targetClassCode == 0x120
            assert self.configFileWritten.targetFileSize == sourceFile.fileSize
            assert self.configFileWritten.targetFilePath == sourceFile.filePath
            assert self.configFileWritten.targetFileName == sourceFile.fileName
            assert self.configFileWritten.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.configFileWritten.lock()
        assert self.configFileWritten.set_target_from_file(sourceFile) == False
        assert self.configFileWritten.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileWritten.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileWritten(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileWritten.update({
            "targetFileSize": 88,
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.toml",
            "targetFileName": "updated.toml",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.configFileWritten.targetFileSize == 88
        assert self.configFileWritten.targetFilePath == "data/updated.toml"
        assert self.configFileWritten.targetFileName == "updated.toml"
        assert self.configFileWritten.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileWritten.targetId == 43
        assert self.configFileWritten.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileWritten(
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteEvent_identity",
            event="config file written_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileWritten_identity",
            description="instance of config file written event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWritten_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file written event_identity",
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
                ConfigFileWritten.__init_from_dict__(instance.to_dict()),
                ConfigFileWritten.__init_from_json__(instance.to_json()),
                ConfigFileWritten.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileWritten, FileEvent)
        assert isinstance(self.configFileWritten, FileOperationEvent)
        assert isinstance(self.configFileWritten, FileWriteEvent)
        assert isinstance(self.configFileWritten, FileWritten)
        assert isinstance(self.configFileWritten, ConfigFileEvent)
        assert isinstance(self.configFileWritten, ConfigFileOperationEvent)
        assert isinstance(self.configFileWritten, ConfigFileWriteEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileWritten.set_target_from_file, self.configFileWritten.set_target_from_instance):
            self.configFileWritten.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileWritten.targetClassUuid == sourceFile.uuid
            assert self.configFileWritten.targetFilePath == sourceFile.filePath
            assert self.configFileWritten.targetConfigIsValid == True
            assert self.configFileWritten.targetConfigFormat == "toml"
            assert self.configFileWritten.targetConfigIsComplete == True

            checksum = self.configFileWritten.checksum
            assert setTarget(basicFile) == False
            assert self.configFileWritten.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileWritten()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileWritten(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileWritten(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileWritten(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileWritten, attrName, newValue)
            assert getattr(self.configFileWritten, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileWritten, attrName, badValue)

            assert getattr(self.configFileWritten, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileWritten, attrName)
            assert getattr(self.configFileWritten, f"check_{attrName}_conformity")() == True

            setattr(self.configFileWritten, f"_{attrName}", badValue)
            assert getattr(self.configFileWritten, f"check_{attrName}_conformity")() == False
            assert self.configFileWritten.check_attributes_conformity() == False
            assert self.configFileWritten.to_dict() == {}
            assert str(self.configFileWritten) == "class not conform"

            setattr(self.configFileWritten, f"_{attrName}", goodValue)
            assert self.configFileWritten.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileWritten.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileWritten.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileWritten(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileWritten
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileWritten.to_dict()
        checksum = self.configFileWritten.checksum

        assert self.configFileWritten.update("not_a_dict") == False
        assert self.configFileWritten.update({"unknownKey": 1}) == False
        assert self.configFileWritten.from_dict("not_a_dict") == False
        assert self.configFileWritten.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileWritten.checksum == checksum

        with mock.patch.object(FileWritten, "to_dict", return_value=False):
            assert self.configFileWritten.to_dict() == {}
        with mock.patch.object(FileWritten, "from_dict", return_value=False):
            assert self.configFileWritten.from_dict(data) == False
        with mock.patch.object(FileWritten, "check_attributes_conformity", return_value=False):
            assert self.configFileWritten.check_attributes_conformity() == False

        self.configFileWritten.lock()
        assert self.configFileWritten.update({"targetConfigIsValid": False}) == False
        assert self.configFileWritten.from_dict(data) == False