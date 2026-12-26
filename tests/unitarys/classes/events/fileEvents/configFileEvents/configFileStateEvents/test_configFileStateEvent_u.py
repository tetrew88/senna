"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileStateEvent import *

class Test_configFileStateEvent_u(unittest.TestCase):
    """
        testing class of the ConfigFileStateEvent

            attribute:
                configFileStateEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    stateName
                    oldState
                    newState

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_stateName_conformity
                        check_oldState_conformity
                        check_newState_conformity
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
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.configFileStateEvent = ConfigFileStateEvent(
            id=1,
            stateName="isActive",
            oldState="False",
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
            event="config file state event",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileStateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileStateEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileStateEvent, ConfigFileStateEvent)
        assert isinstance(self.configFileStateEvent, ClassStateEvent)
        assert isinstance(self.configFileStateEvent, ConfigFileEvent)
        assert isinstance(self.configFileStateEvent, ClassEvent)
        assert isinstance(self.configFileStateEvent, Event)
        assert isinstance(self.configFileStateEvent, MainClass)
        assert isinstance(self.configFileStateEvent, Exception)

        assert self.configFileStateEvent.id == 1
        assert self.configFileStateEvent.stateName == "isActive"
        assert self.configFileStateEvent.oldState == "False"
        assert self.configFileStateEvent.newState == "True"
        assert self.configFileStateEvent.targetFilePath == "data/report.toml"
        assert self.configFileStateEvent.targetFileName == "report.toml"
        assert self.configFileStateEvent.targetFileSize == 100
        assert self.configFileStateEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileStateEvent.targetId == 42
        assert self.configFileStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileStateEvent.eventType == "configFileStateEvent"
        assert self.configFileStateEvent.classType == "ConfigFileStateEvent"
        assert self.configFileStateEvent.className == "ConfigFileStateEvent"
        assert self.configFileStateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ConfigFileStateEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.stateName == ""
        assert defaultEvent.oldState == ""
        assert defaultEvent.newState == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "configFileStateEvent"
        assert defaultEvent.event == "config file state event"
        assert defaultEvent.classType == "ConfigFileStateEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ConfigFileStateEvent):
            raise defaultEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultEvent
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ConfigFileStateEvent(stateName=123)
        with self.assertRaises(TypeError):
            ConfigFileStateEvent(oldState=123)
        with self.assertRaises(TypeError):
            ConfigFileStateEvent(newState=123)
        with self.assertRaises(TypeError):
            ConfigFileStateEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileStateEvent.to_dict()
        createdEvent = ConfigFileStateEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileStateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileStateEvent.to_json()
        createdEvent = ConfigFileStateEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileStateEvent)
        assert createdEvent.stateName == self.configFileStateEvent.stateName
        assert createdEvent.oldState == self.configFileStateEvent.oldState
        assert createdEvent.newState == self.configFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileStateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileStateEvent.to_bytes()
        createdEvent = ConfigFileStateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileStateEvent)
        assert createdEvent.stateName == self.configFileStateEvent.stateName
        assert createdEvent.oldState == self.configFileStateEvent.oldState
        assert createdEvent.newState == self.configFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileStateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

    ###properties###
    def test_stateName(self):
        assert self.configFileStateEvent.stateName == "isActive"

    def test_stateName_setter(self):
        self.configFileStateEvent.stateName = "readOnly"
        assert self.configFileStateEvent.stateName == "readOnly"

        self.configFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileStateEvent.stateName = "blocked"
        self.configFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileStateEvent.stateName = 123

    def test_oldState(self):
        assert self.configFileStateEvent.oldState == "False"

    def test_oldState_setter(self):
        self.configFileStateEvent.oldState = "1"
        assert self.configFileStateEvent.oldState == "1"

        self.configFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileStateEvent.oldState = "blocked"
        self.configFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileStateEvent.oldState = 123

    def test_newState(self):
        assert self.configFileStateEvent.newState == "True"

    def test_newState_setter(self):
        self.configFileStateEvent.newState = "3"
        assert self.configFileStateEvent.newState == "3"

        self.configFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileStateEvent.newState = "blocked"
        self.configFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileStateEvent.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.configFileStateEvent.check_stateName_conformity() == True
        with mock.patch.object(self.configFileStateEvent, "_stateName", new=123):
            assert self.configFileStateEvent.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.configFileStateEvent.check_oldState_conformity() == True
        with mock.patch.object(self.configFileStateEvent, "_oldState", new=123):
            assert self.configFileStateEvent.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.configFileStateEvent.check_newState_conformity() == True
        with mock.patch.object(self.configFileStateEvent, "_newState", new=123):
            assert self.configFileStateEvent.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.configFileStateEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileStateEvent.check_attributes_conformity() == False

        with patch.object(self.configFileStateEvent, 'check_stateName_conformity', return_value=False):
            assert self.configFileStateEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "stateName": "classLevel",
            "oldState": "1",
            "newState": "3",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.configFileStateEvent.update(updateData) == True
        assert self.configFileStateEvent.id == 99
        assert self.configFileStateEvent.stateName == "classLevel"
        assert self.configFileStateEvent.oldState == "1"
        assert self.configFileStateEvent.newState == "3"
        assert self.configFileStateEvent.targetId == 88

        assert self.configFileStateEvent.update(False) == False
        assert self.configFileStateEvent.update({"unknownOnly": 123}) == False

        self.configFileStateEvent._readOnly = True
        assert self.configFileStateEvent.update(updateData) == False
        self.configFileStateEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.configFileStateEvent.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.configFileStateEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.configFileStateEvent, 'check_conformity', return_value=False):
            assert self.configFileStateEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.configFileStateEvent.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.configFileStateEvent.from_dict(data) == True
        assert self.configFileStateEvent.stateName == "priority"
        assert self.configFileStateEvent.oldState == "0"
        assert self.configFileStateEvent.newState == "2"

        assert self.configFileStateEvent.from_dict(False) == False
        assert self.configFileStateEvent.from_dict({"bad": "dict"}) == False

        self.configFileStateEvent._readOnly = True
        assert self.configFileStateEvent.from_dict(data) == False
        self.configFileStateEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.configFileStateEvent)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.configFileStateEvent, 'check_conformity', return_value=False):
            assert str(self.configFileStateEvent) == "class not conform"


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

        for setTarget in (self.configFileStateEvent.set_target_from_file, self.configFileStateEvent.set_target_from_instance):
            self.configFileStateEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileStateEvent.targetId == 55
            assert self.configFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileStateEvent.targetClassName == "CustomFile"
            assert self.configFileStateEvent.targetClassId == 12
            assert self.configFileStateEvent.targetClassCode == 0x120
            assert self.configFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.configFileStateEvent.targetFileName == sourceFile.fileName
            assert self.configFileStateEvent.targetFileSize == sourceFile.fileSize
            assert self.configFileStateEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileStateEvent.targetId == 55
            assert self.configFileStateEvent.targetFileSize == sourceFile.fileSize

        self.configFileStateEvent.lock()
        assert self.configFileStateEvent.set_target_from_file(sourceFile) == False
        assert self.configFileStateEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileStateEvent.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileStateEvent.update({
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
        assert self.configFileStateEvent.targetFilePath == "data/updated.toml"
        assert self.configFileStateEvent.targetFileName == "updated.toml"
        assert self.configFileStateEvent.targetFileSize == 88
        assert self.configFileStateEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileStateEvent.targetId == 43
        assert self.configFileStateEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            ConfigFileStateEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileStateEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileStateEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            ConfigFileStateEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.configFileStateEvent, attrName, new=badValue):
                assert self.configFileStateEvent.check_attributes_conformity() == False
                assert self.configFileStateEvent.to_dict() == {}
                assert str(self.configFileStateEvent) == "class not conform"

        with patch.object(ClassStateEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileStateEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.configFileStateEvent)
        assert "targetFilePath: data/report.toml" in strOutput
        assert "targetFileName: report.toml" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileStateEvent(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="config file state event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateEvent_identity",
            description="instance of config file state event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file state event_identity",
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
                ConfigFileStateEvent.__init_from_dict__(instance.to_dict()),
                ConfigFileStateEvent.__init_from_json__(instance.to_json()),
                ConfigFileStateEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileStateEvent, FileEvent)
        assert isinstance(self.configFileStateEvent, FileStateEvent)
        assert isinstance(self.configFileStateEvent, ConfigFileEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileStateEvent.set_target_from_file, self.configFileStateEvent.set_target_from_instance):
            self.configFileStateEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.configFileStateEvent.targetConfigIsValid == True
            assert self.configFileStateEvent.targetConfigFormat == "toml"
            assert self.configFileStateEvent.targetConfigIsComplete == True

            checksum = self.configFileStateEvent.checksum
            assert setTarget(basicFile) == False
            assert self.configFileStateEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileStateEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileStateEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileStateEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileStateEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileStateEvent, attrName, newValue)
            assert getattr(self.configFileStateEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileStateEvent, attrName, badValue)

            assert getattr(self.configFileStateEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileStateEvent, attrName)
            assert getattr(self.configFileStateEvent, f"check_{attrName}_conformity")() == True

            setattr(self.configFileStateEvent, f"_{attrName}", badValue)
            assert getattr(self.configFileStateEvent, f"check_{attrName}_conformity")() == False
            assert self.configFileStateEvent.check_attributes_conformity() == False
            assert self.configFileStateEvent.to_dict() == {}
            assert str(self.configFileStateEvent) == "class not conform"

            setattr(self.configFileStateEvent, f"_{attrName}", goodValue)
            assert self.configFileStateEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileStateEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileStateEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileStateEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileStateEvent.to_dict()
        checksum = self.configFileStateEvent.checksum

        assert self.configFileStateEvent.update("not_a_dict") == False
        assert self.configFileStateEvent.update({"unknownKey": 1}) == False
        assert self.configFileStateEvent.from_dict("not_a_dict") == False
        assert self.configFileStateEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileStateEvent.checksum == checksum

        with mock.patch.object(FileStateEvent, "to_dict", return_value=False):
            assert self.configFileStateEvent.to_dict() == {}
        with mock.patch.object(FileStateEvent, "from_dict", return_value=False):
            assert self.configFileStateEvent.from_dict(data) == False
        with mock.patch.object(FileStateEvent, "check_attributes_conformity", return_value=False):
            assert self.configFileStateEvent.check_attributes_conformity() == False

        self.configFileStateEvent.lock()
        assert self.configFileStateEvent.update({"targetConfigIsValid": False}) == False
        assert self.configFileStateEvent.from_dict(data) == False