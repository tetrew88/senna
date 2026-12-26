"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileSerializationEvents.configFileSerializationEvent import *

class Test_configFileSerializationEvent_u(unittest.TestCase):
    """
        testing class of the ConfigFileSerializationEvent

            attribute:
                configFileSerializationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    serializationFormat

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_serializationFormat_conformity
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
        self.configFileSerializationEvent = ConfigFileSerializationEvent(
            id=1,
            serializationFormat="json",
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
            eventType="configFileSerializationEvent",
            event="config file serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileSerializationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileSerializationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileSerializationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.configFileSerializationEvent, ConfigFileSerializationEvent)
        assert isinstance(self.configFileSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.configFileSerializationEvent, ConfigFileEvent)
        assert isinstance(self.configFileSerializationEvent, ClassEvent)
        assert isinstance(self.configFileSerializationEvent, Event)
        assert isinstance(self.configFileSerializationEvent, MainClass)
        assert isinstance(self.configFileSerializationEvent, Exception)

        assert self.configFileSerializationEvent.id == 1
        assert self.configFileSerializationEvent.serializationFormat == "json"
        assert self.configFileSerializationEvent.targetFilePath == "data/report.toml"
        assert self.configFileSerializationEvent.targetFileName == "report.toml"
        assert self.configFileSerializationEvent.targetFileSize == 100
        assert self.configFileSerializationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileSerializationEvent.targetId == 42
        assert self.configFileSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.configFileSerializationEvent.eventType == "configFileSerializationEvent"
        assert self.configFileSerializationEvent.classType == "ConfigFileSerializationEvent"
        assert self.configFileSerializationEvent.className == "ConfigFileSerializationEvent"
        assert self.configFileSerializationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = ConfigFileSerializationEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.serializationFormat == "json"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "configFileSerializationEvent"
        assert defaultEvent.event == "config file serialization event"
        assert defaultEvent.classType == "ConfigFileSerializationEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(ConfigFileSerializationEvent):
            raise defaultEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultEvent
        with self.assertRaises(ConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            ConfigFileSerializationEvent(serializationFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileSerializationEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileSerializationEvent.to_dict()
        createdEvent = ConfigFileSerializationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ConfigFileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, ConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileSerializationEvent.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.configFileSerializationEvent.to_json()
        createdEvent = ConfigFileSerializationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, ConfigFileSerializationEvent)
        assert createdEvent.serializationFormat == self.configFileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ConfigFileSerializationEvent.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.configFileSerializationEvent.to_bytes()
        createdEvent = ConfigFileSerializationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ConfigFileSerializationEvent)
        assert createdEvent.serializationFormat == self.configFileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ConfigFileSerializationEvent.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_serializationFormat(self):
        assert self.configFileSerializationEvent.serializationFormat == "json"

    def test_serializationFormat_setter(self):
        self.configFileSerializationEvent.serializationFormat = "bytes"
        assert self.configFileSerializationEvent.serializationFormat == "bytes"

        self.configFileSerializationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.configFileSerializationEvent.serializationFormat = "dict"
        self.configFileSerializationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.configFileSerializationEvent.serializationFormat = 123


    ###methods###
    """check methods"""
    def test_check_serializationFormat_conformity(self):
        assert self.configFileSerializationEvent.check_serializationFormat_conformity() == True
        with mock.patch.object(self.configFileSerializationEvent, "_serializationFormat", new=123):
            assert self.configFileSerializationEvent.check_serializationFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.configFileSerializationEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileSerializationEvent.check_attributes_conformity() == False

        with patch.object(self.configFileSerializationEvent, 'check_serializationFormat_conformity', return_value=False):
            assert self.configFileSerializationEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "serializationFormat": "bytes",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.configFileSerializationEvent.update(updateData) == True
        assert self.configFileSerializationEvent.id == 99
        assert self.configFileSerializationEvent.serializationFormat == "bytes"
        assert self.configFileSerializationEvent.targetId == 88

        assert self.configFileSerializationEvent.update(False) == False
        assert self.configFileSerializationEvent.update({"unknownOnly": 123}) == False

        self.configFileSerializationEvent._readOnly = True
        assert self.configFileSerializationEvent.update(updateData) == False
        self.configFileSerializationEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.configFileSerializationEvent.to_dict()
        assert data["id"] == 1
        assert data["serializationFormat"] == "json"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.configFileSerializationEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.configFileSerializationEvent, 'check_conformity', return_value=False):
            assert self.configFileSerializationEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.configFileSerializationEvent.to_dict()
        data["serializationFormat"] = "dict"
        data["targetId"] = 77
        assert self.configFileSerializationEvent.from_dict(data) == True
        assert self.configFileSerializationEvent.serializationFormat == "dict"
        assert self.configFileSerializationEvent.targetId == 77

        assert self.configFileSerializationEvent.from_dict(False) == False
        assert self.configFileSerializationEvent.from_dict({"bad": "dict"}) == False

        self.configFileSerializationEvent._readOnly = True
        assert self.configFileSerializationEvent.from_dict(data) == False
        self.configFileSerializationEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.configFileSerializationEvent)
        assert "id: 1" in strOutput
        assert "serializationFormat: json" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.configFileSerializationEvent, 'check_conformity', return_value=False):
            assert str(self.configFileSerializationEvent) == "class not conform"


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

        for setTarget in (self.configFileSerializationEvent.set_target_from_file, self.configFileSerializationEvent.set_target_from_instance):
            self.configFileSerializationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.configFileSerializationEvent.targetId == 55
            assert self.configFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileSerializationEvent.targetClassName == "CustomFile"
            assert self.configFileSerializationEvent.targetClassId == 12
            assert self.configFileSerializationEvent.targetClassCode == 0x120
            assert self.configFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.configFileSerializationEvent.targetFileName == sourceFile.fileName
            assert self.configFileSerializationEvent.targetFileSize == sourceFile.fileSize
            assert self.configFileSerializationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.configFileSerializationEvent.targetId == 55
            assert self.configFileSerializationEvent.targetFileSize == sourceFile.fileSize

        self.configFileSerializationEvent.lock()
        assert self.configFileSerializationEvent.set_target_from_file(sourceFile) == False
        assert self.configFileSerializationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.configFileSerializationEvent.to_dict()
        assert data["targetFilePath"] == "data/report.toml"
        assert data["targetFileName"] == "report.toml"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = ConfigFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.toml"
        assert rebuilt.targetFileName == "report.toml"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.configFileSerializationEvent.update({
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
        assert self.configFileSerializationEvent.targetFilePath == "data/updated.toml"
        assert self.configFileSerializationEvent.targetFileName == "updated.toml"
        assert self.configFileSerializationEvent.targetFileSize == 88
        assert self.configFileSerializationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.configFileSerializationEvent.targetId == 43
        assert self.configFileSerializationEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            ConfigFileSerializationEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileSerializationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileSerializationEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            ConfigFileSerializationEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.configFileSerializationEvent, attrName, new=badValue):
                assert self.configFileSerializationEvent.check_attributes_conformity() == False
                assert self.configFileSerializationEvent.to_dict() == {}
                assert str(self.configFileSerializationEvent) == "class not conform"

        with patch.object(ClassSerializationEvent, 'check_attributes_conformity', return_value=False):
            assert self.configFileSerializationEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.configFileSerializationEvent)
        assert "targetFilePath: data/report.toml" in strOutput
        assert "targetFileName: report.toml" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return ConfigFileSerializationEvent(
            serializationFormat="json_identity",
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
            eventType="fileSerializationEvent_identity",
            event="config file serialization event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSerializationEvent_identity",
            description="instance of config file serialization event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerializationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a config file serialization event_identity",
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
                ConfigFileSerializationEvent.__init_from_dict__(instance.to_dict()),
                ConfigFileSerializationEvent.__init_from_json__(instance.to_json()),
                ConfigFileSerializationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.configFileSerializationEvent, FileEvent)
        assert isinstance(self.configFileSerializationEvent, FileSerializationEvent)
        assert isinstance(self.configFileSerializationEvent, ConfigFileEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileSerializationEvent.set_target_from_file, self.configFileSerializationEvent.set_target_from_instance):
            self.configFileSerializationEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.configFileSerializationEvent.targetConfigIsValid == True
            assert self.configFileSerializationEvent.targetConfigFormat == "toml"
            assert self.configFileSerializationEvent.targetConfigIsComplete == True

            checksum = self.configFileSerializationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.configFileSerializationEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileSerializationEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileSerializationEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileSerializationEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileSerializationEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileSerializationEvent, attrName, newValue)
            assert getattr(self.configFileSerializationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileSerializationEvent, attrName, badValue)

            assert getattr(self.configFileSerializationEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileSerializationEvent, attrName)
            assert getattr(self.configFileSerializationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.configFileSerializationEvent, f"_{attrName}", badValue)
            assert getattr(self.configFileSerializationEvent, f"check_{attrName}_conformity")() == False
            assert self.configFileSerializationEvent.check_attributes_conformity() == False
            assert self.configFileSerializationEvent.to_dict() == {}
            assert str(self.configFileSerializationEvent) == "class not conform"

            setattr(self.configFileSerializationEvent, f"_{attrName}", goodValue)
            assert self.configFileSerializationEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileSerializationEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileSerializationEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileSerializationEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileSerializationEvent.to_dict()
        checksum = self.configFileSerializationEvent.checksum

        assert self.configFileSerializationEvent.update("not_a_dict") == False
        assert self.configFileSerializationEvent.update({"unknownKey": 1}) == False
        assert self.configFileSerializationEvent.from_dict("not_a_dict") == False
        assert self.configFileSerializationEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileSerializationEvent.checksum == checksum

        with mock.patch.object(FileSerializationEvent, "to_dict", return_value=False):
            assert self.configFileSerializationEvent.to_dict() == {}
        with mock.patch.object(FileSerializationEvent, "from_dict", return_value=False):
            assert self.configFileSerializationEvent.from_dict(data) == False
        with mock.patch.object(FileSerializationEvent, "check_attributes_conformity", return_value=False):
            assert self.configFileSerializationEvent.check_attributes_conformity() == False

        self.configFileSerializationEvent.lock()
        assert self.configFileSerializationEvent.update({"targetConfigIsValid": False}) == False
        assert self.configFileSerializationEvent.from_dict(data) == False