"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileOperationEvent import *

class Test_configFileOperationEvent_u(unittest.TestCase):
    """
        testing class of the ConfigFileOperationEvent

            attribute:
                configFileOperationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    targetFilePath
                    fileAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_targetFilePath_conformity
                        check_fileAction_conformity
                        check_attributes_conformity

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.configFileOperationEvent = ConfigFileOperationEvent(
            id=1,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
            targetConfigIsComplete=True,
            targetFilePath="data/report.toml",
            fileAction="read",
            targetFileSize=100,
            targetFileName="report.toml",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="configFileOperationEvent",
            event="config file operation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileOperationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileOperationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileOperationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileOperationEvent, ConfigFileOperationEvent)
        assert isinstance(self.configFileOperationEvent, ConfigFileEvent)
        assert isinstance(self.configFileOperationEvent, ClassEvent)
        assert isinstance(self.configFileOperationEvent, Event)
        assert isinstance(self.configFileOperationEvent, MainClass)
        assert isinstance(self.configFileOperationEvent, Exception)

        assert self.configFileOperationEvent.id == 1
        assert self.configFileOperationEvent.targetFilePath == "data/report.toml"
        assert self.configFileOperationEvent.fileAction == "read"
        assert self.configFileOperationEvent.targetFileSize == 100
        assert self.configFileOperationEvent.targetFileName == "report.toml"
        assert self.configFileOperationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileOperationEvent.targetId == 42
        assert self.configFileOperationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileOperationEvent.eventType == "configFileOperationEvent"
        assert self.configFileOperationEvent.event == "config file operation event"
        assert self.configFileOperationEvent.classType == "ConfigFileOperationEvent"
        assert self.configFileOperationEvent.className == "ConfigFileOperationEvent"
        assert self.configFileOperationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileOperationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "configFileOperationEvent"
        assert defaultEvt.event == "config file operation event"
        assert defaultEvt.classType == "ConfigFileOperationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileOperationEvent):
            raise defaultEvt
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ConfigFileOperationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileOperationEvent(fileAction=123)
        with self.assertRaises(TypeError):
            ConfigFileOperationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileOperationEvent.to_dict()
        createdEvent = ConfigFileOperationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileOperationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileOperationEvent.__init_from_dict__({"targetFilePath": "data/report.toml"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileOperationEvent.to_json()
        createdEvent = ConfigFileOperationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileOperationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileOperationEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.toml"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileOperationEvent.to_bytes()
        createdEvent = ConfigFileOperationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileOperationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.toml"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileOperationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileOperationEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.toml"}).encode(BYTES_ENCODING))


    ###properties###
    def test_targetFilePath(self):
        assert self.configFileOperationEvent.targetFilePath == "data/report.toml"

    def test_targetFilePath_setter(self):
        self.configFileOperationEvent.targetFilePath = "updated"
        assert self.configFileOperationEvent.targetFilePath == "updated"

        self.configFileOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileOperationEvent.targetFilePath = "blocked"
        self.configFileOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileOperationEvent.targetFilePath = 123

    def test_fileAction(self):
        assert self.configFileOperationEvent.fileAction == "read"

    def test_fileAction_setter(self):
        self.configFileOperationEvent.fileAction = "updated"
        assert self.configFileOperationEvent.fileAction == "updated"

        self.configFileOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileOperationEvent.fileAction = "blocked"
        self.configFileOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileOperationEvent.fileAction = 123

    ###methods###
    """check methods"""
    def test_check_targetFilePath_conformity(self):
        assert self.configFileOperationEvent.check_targetFilePath_conformity() == True
        with mock.patch.object(self.configFileOperationEvent, "_targetFilePath", new=123):
            assert self.configFileOperationEvent.check_targetFilePath_conformity() == False
            assert self.configFileOperationEvent.check_attributes_conformity() == False
            assert self.configFileOperationEvent.to_dict() == {}
            assert str(self.configFileOperationEvent) == "class not conform"

    def test_check_fileAction_conformity(self):
        assert self.configFileOperationEvent.check_fileAction_conformity() == True
        with mock.patch.object(self.configFileOperationEvent, "_fileAction", new=123):
            assert self.configFileOperationEvent.check_fileAction_conformity() == False
            assert self.configFileOperationEvent.check_attributes_conformity() == False
            assert self.configFileOperationEvent.to_dict() == {}
            assert str(self.configFileOperationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.configFileOperationEvent.check_attributes_conformity() == True

        with patch.object(FileEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileOperationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "targetConfigIsValid": True,
            "targetConfigFormat": "toml",
            "targetConfigIsComplete": True,
            "targetFilePath": "updated_path",
            "fileAction": "updated_fileAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.configFileOperationEvent.update(updateData) == True
        assert self.configFileOperationEvent.id == 99
        assert self.configFileOperationEvent.targetFilePath == "updated_path"
        assert self.configFileOperationEvent.fileAction == "updated_fileAction"
        assert self.configFileOperationEvent.targetId == 88

        assert self.configFileOperationEvent.update(False) == False
        assert self.configFileOperationEvent.update({"unknownOnly": 123}) == False

        self.configFileOperationEvent._readOnly = True
        assert self.configFileOperationEvent.update(updateData) == False
        self.configFileOperationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.configFileOperationEvent.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["fileAction"] == "read"
        assert "checksum" in data
        assert "checksum" not in self.configFileOperationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.configFileOperationEvent.to_dict()
        data["targetFilePath"] = "loaded_path"
        data["fileAction"] = "loaded_fileAction"
        assert self.configFileOperationEvent.from_dict(data) == True
        assert self.configFileOperationEvent.targetFilePath == "loaded_path"
        assert self.configFileOperationEvent.fileAction == "loaded_fileAction"

        assert self.configFileOperationEvent.from_dict(False) == False
        assert self.configFileOperationEvent.from_dict({"bad": "dict"}) == False

        self.configFileOperationEvent._readOnly = True
        assert self.configFileOperationEvent.from_dict(data) == False
        self.configFileOperationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.configFileOperationEvent)
        assert "id: 1" in strOutput
        assert "targetFilePath: data/report.toml" in strOutput
        assert "fileAction: read" in strOutput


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

        for setTarget in (self.configFileOperationEvent.set_target_from_file, self.configFileOperationEvent.set_target_from_instance):
            self.configFileOperationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileOperationEvent.targetId == 55
            assert self.configFileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileOperationEvent.targetClassName == "CustomFile"
            assert self.configFileOperationEvent.targetClassId == 12
            assert self.configFileOperationEvent.targetClassCode == 0x120
            assert self.configFileOperationEvent.targetFileSize == sourceFile.fileSize
            assert self.configFileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.configFileOperationEvent.targetFileName == sourceFile.fileName
            assert self.configFileOperationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.configFileOperationEvent.lock()
        assert self.configFileOperationEvent.set_target_from_file(sourceFile) == False
        assert self.configFileOperationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileOperationEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileOperationEvent.update({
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
        assert self.configFileOperationEvent.targetFileSize == 88
        assert self.configFileOperationEvent.targetFilePath == "data/updated.toml"
        assert self.configFileOperationEvent.targetFileName == "updated.toml"
        assert self.configFileOperationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileOperationEvent.targetId == 43
        assert self.configFileOperationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileOperationEvent(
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
            eventType="fileOperationEvent_identity",
            event="config file operation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileOperationEvent_identity",
            description="instance of config file operation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileOperationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file operation event_identity",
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
                ConfigFileOperationEvent.__init_from_dict__(instance.to_dict()),
                ConfigFileOperationEvent.__init_from_json__(instance.to_json()),
                ConfigFileOperationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileOperationEvent, FileEvent)
        assert isinstance(self.configFileOperationEvent, FileOperationEvent)
        assert isinstance(self.configFileOperationEvent, ConfigFileEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileOperationEvent.set_target_from_file, self.configFileOperationEvent.set_target_from_instance):
            self.configFileOperationEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.configFileOperationEvent.targetConfigIsValid == True
            assert self.configFileOperationEvent.targetConfigFormat == "toml"
            assert self.configFileOperationEvent.targetConfigIsComplete == True

            checksum = self.configFileOperationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.configFileOperationEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileOperationEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileOperationEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileOperationEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileOperationEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileOperationEvent, attrName, newValue)
            assert getattr(self.configFileOperationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileOperationEvent, attrName, badValue)

            assert getattr(self.configFileOperationEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileOperationEvent, attrName)
            assert getattr(self.configFileOperationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.configFileOperationEvent, f"_{attrName}", badValue)
            assert getattr(self.configFileOperationEvent, f"check_{attrName}_conformity")() == False
            assert self.configFileOperationEvent.check_attributes_conformity() == False
            assert self.configFileOperationEvent.to_dict() == {}
            assert str(self.configFileOperationEvent) == "class not conform"

            setattr(self.configFileOperationEvent, f"_{attrName}", goodValue)
            assert self.configFileOperationEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileOperationEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileOperationEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileOperationEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileOperationEvent.to_dict()
        checksum = self.configFileOperationEvent.checksum

        assert self.configFileOperationEvent.update("not_a_dict") == False
        assert self.configFileOperationEvent.update({"unknownKey": 1}) == False
        assert self.configFileOperationEvent.from_dict("not_a_dict") == False
        assert self.configFileOperationEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileOperationEvent.checksum == checksum

        with mock.patch.object(FileOperationEvent, "to_dict", return_value=False):
            assert self.configFileOperationEvent.to_dict() == {}
        with mock.patch.object(FileOperationEvent, "from_dict", return_value=False):
            assert self.configFileOperationEvent.from_dict(data) == False
        with mock.patch.object(FileOperationEvent, "check_attributes_conformity", return_value=False):
            assert self.configFileOperationEvent.check_attributes_conformity() == False

        self.configFileOperationEvent.lock()
        assert self.configFileOperationEvent.update({"targetConfigIsValid": False}) == False
        assert self.configFileOperationEvent.from_dict(data) == False