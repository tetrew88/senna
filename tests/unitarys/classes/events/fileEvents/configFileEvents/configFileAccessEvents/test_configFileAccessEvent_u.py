"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileAccessEvent import *

class Test_configFileAccessEvent_u(unittest.TestCase):
    """
        testing class of the ConfigFileAccessEvent

            attribute:
                configFileAccessEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    accessorName
                    accessType

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_accessorName_conformity
                        check_accessType_conformity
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
        self.configFileAccessEvent = ConfigFileAccessEvent(
            id=1,
            accessorName="audit_service",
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
            event="config file access event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileAccessEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileAccessEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAccessEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileAccessEvent, ConfigFileAccessEvent)
        assert isinstance(self.configFileAccessEvent, ClassAccessEvent)
        assert isinstance(self.configFileAccessEvent, ConfigFileEvent)
        assert isinstance(self.configFileAccessEvent, ClassEvent)
        assert isinstance(self.configFileAccessEvent, Event)
        assert isinstance(self.configFileAccessEvent, MainClass)
        assert isinstance(self.configFileAccessEvent, Exception)

        assert self.configFileAccessEvent.id == 1
        assert self.configFileAccessEvent.accessorName == "audit_service"
        assert self.configFileAccessEvent.accessType == "inspect"
        assert self.configFileAccessEvent.targetFilePath == "data/report.toml"
        assert self.configFileAccessEvent.targetFileName == "report.toml"
        assert self.configFileAccessEvent.targetFileSize == 100
        assert self.configFileAccessEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileAccessEvent.targetId == 42
        assert self.configFileAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileAccessEvent.eventType == "configFileAccessEvent"
        assert self.configFileAccessEvent.classType == "ConfigFileAccessEvent"
        assert self.configFileAccessEvent.className == "ConfigFileAccessEvent"
        assert self.configFileAccessEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ConfigFileAccessEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.accessorName == ""
        assert defaultEvent.accessType == "read"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "configFileAccessEvent"
        assert defaultEvent.event == "config file access event"
        assert defaultEvent.classType == "ConfigFileAccessEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ConfigFileAccessEvent):
            raise defaultEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvent
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ConfigFileAccessEvent(accessorName=123)
        with self.assertRaises(TypeError):
            ConfigFileAccessEvent(accessType=123)
        with self.assertRaises(TypeError):
            ConfigFileAccessEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileAccessEvent.to_dict()
        createdEvent = ConfigFileAccessEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileAccessEvent)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == validDict["accessorName"]
        assert createdEvent.accessType == validDict["accessType"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileAccessEvent.__init_from_dict__({"accessorName": "audit_service"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileAccessEvent.to_json()
        createdEvent = ConfigFileAccessEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileAccessEvent)
        assert createdEvent.accessorName == self.configFileAccessEvent.accessorName
        assert createdEvent.accessType == self.configFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileAccessEvent.__init_from_json__(json.dumps({"accessorName": "audit_service"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileAccessEvent.to_bytes()
        createdEvent = ConfigFileAccessEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileAccessEvent)
        assert createdEvent.accessorName == self.configFileAccessEvent.accessorName
        assert createdEvent.accessType == self.configFileAccessEvent.accessType
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileAccessEvent.__init_from_bytes__(json.dumps({"accessorName": "audit_service"}).encode(BYTES_ENCODING))


    ###properties###
    def test_accessorName(self):
        assert self.configFileAccessEvent.accessorName == "audit_service"

    def test_accessorName_setter(self):
        self.configFileAccessEvent.accessorName = "monitor_node"
        assert self.configFileAccessEvent.accessorName == "monitor_node"

        self.configFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileAccessEvent.accessorName = "blocked"
        self.configFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileAccessEvent.accessorName = 123

    def test_accessType(self):
        assert self.configFileAccessEvent.accessType == "inspect"

    def test_accessType_setter(self):
        self.configFileAccessEvent.accessType = "verify"
        assert self.configFileAccessEvent.accessType == "verify"

        self.configFileAccessEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileAccessEvent.accessType = "blocked"
        self.configFileAccessEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileAccessEvent.accessType = 123


    ###methods###
    """check methods"""
    def test_check_accessorName_conformity(self):
        assert self.configFileAccessEvent.check_accessorName_conformity() == True
        with mock.patch.object(self.configFileAccessEvent, "_accessorName", new=123):
            assert self.configFileAccessEvent.check_accessorName_conformity() == False

    def test_check_accessType_conformity(self):
        assert self.configFileAccessEvent.check_accessType_conformity() == True
        with mock.patch.object(self.configFileAccessEvent, "_accessType", new=123):
            assert self.configFileAccessEvent.check_accessType_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.configFileAccessEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileAccessEvent.check_attributes_conformity() == False

        with patch.object(self.configFileAccessEvent, 'check_accessorName_conformity', return_value=False):
            assert self.configFileAccessEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "accessorName": "security_daemon",
            "accessType": "verify",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.configFileAccessEvent.update(updateData) == True
        assert self.configFileAccessEvent.id == 99
        assert self.configFileAccessEvent.accessorName == "security_daemon"
        assert self.configFileAccessEvent.accessType == "verify"
        assert self.configFileAccessEvent.targetId == 88

        assert self.configFileAccessEvent.update(False) == False
        assert self.configFileAccessEvent.update({"unknownOnly": 123}) == False

        self.configFileAccessEvent._readOnly = True
        assert self.configFileAccessEvent.update(updateData) == False
        self.configFileAccessEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.configFileAccessEvent.to_dict()
        assert data["id"] == 1
        assert data["accessorName"] == "audit_service"
        assert data["accessType"] == "inspect"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.configFileAccessEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.configFileAccessEvent, 'check_conformity', return_value=False):
            assert self.configFileAccessEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.configFileAccessEvent.to_dict()
        data["accessorName"] = "cli_inspector"
        data["accessType"] = "read"
        assert self.configFileAccessEvent.from_dict(data) == True
        assert self.configFileAccessEvent.accessorName == "cli_inspector"
        assert self.configFileAccessEvent.accessType == "read"

        assert self.configFileAccessEvent.from_dict(False) == False
        assert self.configFileAccessEvent.from_dict({"bad": "dict"}) == False

        self.configFileAccessEvent._readOnly = True
        assert self.configFileAccessEvent.from_dict(data) == False
        self.configFileAccessEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.configFileAccessEvent)
        assert "id: 1" in strOutput
        assert "accessorName: audit_service" in strOutput
        assert "accessType: inspect" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.configFileAccessEvent, 'check_conformity', return_value=False):
            assert str(self.configFileAccessEvent) == "class not conform"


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

        for setTarget in (self.configFileAccessEvent.set_target_from_file, self.configFileAccessEvent.set_target_from_instance):
            self.configFileAccessEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileAccessEvent.targetId == 55
            assert self.configFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileAccessEvent.targetClassName == "CustomFile"
            assert self.configFileAccessEvent.targetClassId == 12
            assert self.configFileAccessEvent.targetClassCode == 0x120
            assert self.configFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.configFileAccessEvent.targetFileName == sourceFile.fileName
            assert self.configFileAccessEvent.targetFileSize == sourceFile.fileSize
            assert self.configFileAccessEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileAccessEvent.targetId == 55
            assert self.configFileAccessEvent.targetFileSize == sourceFile.fileSize

        self.configFileAccessEvent.lock()
        assert self.configFileAccessEvent.set_target_from_file(sourceFile) == False
        assert self.configFileAccessEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileAccessEvent.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileAccessEvent.update({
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
        assert self.configFileAccessEvent.targetFilePath == "data/updated.toml"
        assert self.configFileAccessEvent.targetFileName == "updated.toml"
        assert self.configFileAccessEvent.targetFileSize == 88
        assert self.configFileAccessEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileAccessEvent.targetId == 43
        assert self.configFileAccessEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            ConfigFileAccessEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileAccessEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileAccessEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            ConfigFileAccessEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.configFileAccessEvent, attrName, new=badValue):
                assert self.configFileAccessEvent.check_attributes_conformity() == False
                assert self.configFileAccessEvent.to_dict() == {}
                assert str(self.configFileAccessEvent) == "class not conform"

        with patch.object(ClassAccessEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileAccessEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.configFileAccessEvent)
        assert "targetFilePath: data/report.toml" in strOutput
        assert "targetFileName: report.toml" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileAccessEvent(
            accessorName="_identity",
            accessType="read_identity",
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
            event="config file access event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAccessEvent_identity",
            description="instance of config file access event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAccessEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file access event_identity",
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
                ConfigFileAccessEvent.__init_from_dict__(instance.to_dict()),
                ConfigFileAccessEvent.__init_from_json__(instance.to_json()),
                ConfigFileAccessEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileAccessEvent, FileEvent)
        assert isinstance(self.configFileAccessEvent, FileAccessEvent)
        assert isinstance(self.configFileAccessEvent, ConfigFileEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileAccessEvent.set_target_from_file, self.configFileAccessEvent.set_target_from_instance):
            self.configFileAccessEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileAccessEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileAccessEvent.targetFilePath == sourceFile.filePath
            assert self.configFileAccessEvent.targetConfigIsValid == True
            assert self.configFileAccessEvent.targetConfigFormat == "toml"
            assert self.configFileAccessEvent.targetConfigIsComplete == True

            checksum = self.configFileAccessEvent.checksum
            assert setTarget(basicFile) == False
            assert self.configFileAccessEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileAccessEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileAccessEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileAccessEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileAccessEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileAccessEvent, attrName, newValue)
            assert getattr(self.configFileAccessEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileAccessEvent, attrName, badValue)

            assert getattr(self.configFileAccessEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileAccessEvent, attrName)
            assert getattr(self.configFileAccessEvent, f"check_{attrName}_conformity")() == True

            setattr(self.configFileAccessEvent, f"_{attrName}", badValue)
            assert getattr(self.configFileAccessEvent, f"check_{attrName}_conformity")() == False
            assert self.configFileAccessEvent.check_attributes_conformity() == False
            assert self.configFileAccessEvent.to_dict() == {}
            assert str(self.configFileAccessEvent) == "class not conform"

            setattr(self.configFileAccessEvent, f"_{attrName}", goodValue)
            assert self.configFileAccessEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileAccessEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileAccessEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileAccessEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileAccessEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileAccessEvent.to_dict()
        checksum = self.configFileAccessEvent.checksum

        assert self.configFileAccessEvent.update("not_a_dict") == False
        assert self.configFileAccessEvent.update({"unknownKey": 1}) == False
        assert self.configFileAccessEvent.from_dict("not_a_dict") == False
        assert self.configFileAccessEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileAccessEvent.checksum == checksum

        with mock.patch.object(FileAccessEvent, "to_dict", return_value=False):
            assert self.configFileAccessEvent.to_dict() == {}
        with mock.patch.object(FileAccessEvent, "from_dict", return_value=False):
            assert self.configFileAccessEvent.from_dict(data) == False
        with mock.patch.object(FileAccessEvent, "check_attributes_conformity", return_value=False):
            assert self.configFileAccessEvent.check_attributes_conformity() == False

        self.configFileAccessEvent.lock()
        assert self.configFileAccessEvent.update({"targetConfigIsValid": False}) == False
        assert self.configFileAccessEvent.from_dict(data) == False