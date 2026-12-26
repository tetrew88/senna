"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileModificationDenied import *

class Test_configFileModificationDenied_u(unittest.TestCase):
    """
        testing class of the ConfigFileModificationDenied

            attribute:
                configFileModificationDenied: class to test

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
        self.configFileModificationDenied = ConfigFileModificationDenied(
            id=1,
            stateName="readOnly",
            oldState="True",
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
            event="config file modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ConfigFileModificationDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileModificationDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileModificationDeniedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileModificationDenied, ConfigFileModificationDenied)
        assert isinstance(self.configFileModificationDenied, FileStateEvent)
        assert isinstance(self.configFileModificationDenied, ClassStateEvent)
        assert isinstance(self.configFileModificationDenied, ConfigFileEvent)
        assert isinstance(self.configFileModificationDenied, ClassEvent)
        assert isinstance(self.configFileModificationDenied, Event)
        assert isinstance(self.configFileModificationDenied, MainClass)
        assert isinstance(self.configFileModificationDenied, Exception)

        assert self.configFileModificationDenied.id == 1
        assert self.configFileModificationDenied.stateName == "readOnly"
        assert self.configFileModificationDenied.oldState == "True"
        assert self.configFileModificationDenied.newState == "True"
        assert self.configFileModificationDenied.targetFilePath == "data/report.toml"
        assert self.configFileModificationDenied.targetFileName == "report.toml"
        assert self.configFileModificationDenied.targetFileSize == 100
        assert self.configFileModificationDenied.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileModificationDenied.targetId == 42
        assert self.configFileModificationDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileModificationDenied.eventType == "configFileStateEvent"
        assert self.configFileModificationDenied.event == "config file modification denied"
        assert self.configFileModificationDenied.classType == "ConfigFileModificationDenied"
        assert self.configFileModificationDenied.className == "ConfigFileModificationDenied"
        assert self.configFileModificationDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileModificationDenied(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "readOnly"
        assert defaultEvt.oldState == "True"
        assert defaultEvt.newState == "True"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileStateEvent"
        assert defaultEvt.event == "config file modification denied"
        assert defaultEvt.eventLevel == 2
        assert defaultEvt.classType == "ConfigFileModificationDenied"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileModificationDenied):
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
            ConfigFileModificationDenied(stateName=123)
        with self.assertRaises(TypeError):
            ConfigFileModificationDenied(oldState=123)
        with self.assertRaises(TypeError):
            ConfigFileModificationDenied(newState=123)
        with self.assertRaises(TypeError):
            ConfigFileModificationDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileModificationDenied.to_dict()
        createdEvent = ConfigFileModificationDenied.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileModificationDenied)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.oldState == "True"
        assert createdEvent.newState == "True"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileModificationDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileModificationDenied.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileModificationDenied.to_json()
        createdEvent = ConfigFileModificationDenied.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileModificationDenied)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileModificationDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileModificationDenied.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileModificationDenied.to_bytes()
        createdEvent = ConfigFileModificationDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileModificationDenied)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileModificationDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileModificationDenied.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.configFileModificationDenied.set_target_from_file, self.configFileModificationDenied.set_target_from_instance):
            self.configFileModificationDenied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileModificationDenied.targetId == 55
            assert self.configFileModificationDenied.targetClassUuid == sourceFile.uuid
            assert self.configFileModificationDenied.targetClassName == "CustomFile"
            assert self.configFileModificationDenied.targetClassId == 12
            assert self.configFileModificationDenied.targetClassCode == 0x120
            assert self.configFileModificationDenied.targetFilePath == sourceFile.filePath
            assert self.configFileModificationDenied.targetFileName == sourceFile.fileName
            assert self.configFileModificationDenied.targetFileSize == sourceFile.fileSize
            assert self.configFileModificationDenied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileModificationDenied.targetId == 55
            assert self.configFileModificationDenied.targetFileSize == sourceFile.fileSize

        self.configFileModificationDenied.lock()
        assert self.configFileModificationDenied.set_target_from_file(sourceFile) == False
        assert self.configFileModificationDenied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileModificationDenied.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileModificationDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileModificationDenied.update({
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
        assert self.configFileModificationDenied.targetFilePath == "data/updated.toml"
        assert self.configFileModificationDenied.targetFileName == "updated.toml"
        assert self.configFileModificationDenied.targetFileSize == 88
        assert self.configFileModificationDenied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileModificationDenied.targetId == 43
        assert self.configFileModificationDenied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileModificationDenied(
            stateName="readOnly_identity",
            oldState="True_identity",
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
            event="config file modification denied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=3,
            processed=True,
            id=1,
            classType="FileModificationDenied_identity",
            description="instance of config file modification denied event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileModificationDenied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file modification denied event_identity",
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
                ConfigFileModificationDenied.__init_from_dict__(instance.to_dict()),
                ConfigFileModificationDenied.__init_from_json__(instance.to_json()),
                ConfigFileModificationDenied.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileModificationDenied, FileEvent)
        assert isinstance(self.configFileModificationDenied, FileStateEvent)
        assert isinstance(self.configFileModificationDenied, FileModificationDenied)
        assert isinstance(self.configFileModificationDenied, ConfigFileEvent)
        assert isinstance(self.configFileModificationDenied, ConfigFileStateEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileModificationDenied.set_target_from_file, self.configFileModificationDenied.set_target_from_instance):
            self.configFileModificationDenied.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileModificationDenied.targetClassUuid == sourceFile.uuid
            assert self.configFileModificationDenied.targetFilePath == sourceFile.filePath
            assert self.configFileModificationDenied.targetConfigIsValid == True
            assert self.configFileModificationDenied.targetConfigFormat == "toml"
            assert self.configFileModificationDenied.targetConfigIsComplete == True

            checksum = self.configFileModificationDenied.checksum
            assert setTarget(basicFile) == False
            assert self.configFileModificationDenied.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileModificationDenied()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileModificationDenied(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileModificationDenied(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileModificationDenied(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileModificationDenied, attrName, newValue)
            assert getattr(self.configFileModificationDenied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileModificationDenied, attrName, badValue)

            assert getattr(self.configFileModificationDenied, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileModificationDenied, attrName)
            assert getattr(self.configFileModificationDenied, f"check_{attrName}_conformity")() == True

            setattr(self.configFileModificationDenied, f"_{attrName}", badValue)
            assert getattr(self.configFileModificationDenied, f"check_{attrName}_conformity")() == False
            assert self.configFileModificationDenied.check_attributes_conformity() == False
            assert self.configFileModificationDenied.to_dict() == {}
            assert str(self.configFileModificationDenied) == "class not conform"

            setattr(self.configFileModificationDenied, f"_{attrName}", goodValue)
            assert self.configFileModificationDenied.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileModificationDenied.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileModificationDenied.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileModificationDenied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileModificationDenied
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileModificationDenied.to_dict()
        checksum = self.configFileModificationDenied.checksum

        assert self.configFileModificationDenied.update("not_a_dict") == False
        assert self.configFileModificationDenied.update({"unknownKey": 1}) == False
        assert self.configFileModificationDenied.from_dict("not_a_dict") == False
        assert self.configFileModificationDenied.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileModificationDenied.checksum == checksum

        with mock.patch.object(FileModificationDenied, "to_dict", return_value=False):
            assert self.configFileModificationDenied.to_dict() == {}
        with mock.patch.object(FileModificationDenied, "from_dict", return_value=False):
            assert self.configFileModificationDenied.from_dict(data) == False
        with mock.patch.object(FileModificationDenied, "check_attributes_conformity", return_value=False):
            assert self.configFileModificationDenied.check_attributes_conformity() == False

        self.configFileModificationDenied.lock()
        assert self.configFileModificationDenied.update({"targetConfigIsValid": False}) == False
        assert self.configFileModificationDenied.from_dict(data) == False