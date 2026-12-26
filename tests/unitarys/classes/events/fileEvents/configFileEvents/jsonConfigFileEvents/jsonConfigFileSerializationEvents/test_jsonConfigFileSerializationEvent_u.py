"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileSerializationEvents.jsonConfigFileSerializationEvent import *

class Test_jsonConfigFileSerializationEvent_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileSerializationEvent

            attribute:
                jsonConfigFileSerializationEvent: class to test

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
        self.jsonConfigFileSerializationEvent = JsonConfigFileSerializationEvent(
            id=1,
            serializationFormat="json",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
            targetFilePath="data/report.json",
            targetFileName="report.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonConfigFileSerializationEvent",
            event="json config file serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileSerializationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileSerializationEvent",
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
        assert isinstance(self.jsonConfigFileSerializationEvent, JsonConfigFileSerializationEvent)
        assert isinstance(self.jsonConfigFileSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.jsonConfigFileSerializationEvent, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileSerializationEvent, ClassEvent)
        assert isinstance(self.jsonConfigFileSerializationEvent, Event)
        assert isinstance(self.jsonConfigFileSerializationEvent, MainClass)
        assert isinstance(self.jsonConfigFileSerializationEvent, Exception)

        assert self.jsonConfigFileSerializationEvent.id == 1
        assert self.jsonConfigFileSerializationEvent.serializationFormat == "json"
        assert self.jsonConfigFileSerializationEvent.targetFilePath == "data/report.json"
        assert self.jsonConfigFileSerializationEvent.targetFileName == "report.json"
        assert self.jsonConfigFileSerializationEvent.targetFileSize == 100
        assert self.jsonConfigFileSerializationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileSerializationEvent.targetId == 42
        assert self.jsonConfigFileSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonConfigFileSerializationEvent.eventType == "jsonConfigFileSerializationEvent"
        assert self.jsonConfigFileSerializationEvent.classType == "JsonConfigFileSerializationEvent"
        assert self.jsonConfigFileSerializationEvent.className == "JsonConfigFileSerializationEvent"
        assert self.jsonConfigFileSerializationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonConfigFileSerializationEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.serializationFormat == "json"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonConfigFileSerializationEvent"
        assert defaultEvent.event == "json config file serialization event"
        assert defaultEvent.classType == "JsonConfigFileSerializationEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonConfigFileSerializationEvent):
            raise defaultEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultEvent
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent(serializationFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileSerializationEvent.to_dict()
        createdEvent = JsonConfigFileSerializationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileSerializationEvent.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileSerializationEvent.to_json()
        createdEvent = JsonConfigFileSerializationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileSerializationEvent)
        assert createdEvent.serializationFormat == self.jsonConfigFileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileSerializationEvent.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileSerializationEvent.to_bytes()
        createdEvent = JsonConfigFileSerializationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileSerializationEvent)
        assert createdEvent.serializationFormat == self.jsonConfigFileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileSerializationEvent.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_serializationFormat(self):
        assert self.jsonConfigFileSerializationEvent.serializationFormat == "json"

    def test_serializationFormat_setter(self):
        self.jsonConfigFileSerializationEvent.serializationFormat = "bytes"
        assert self.jsonConfigFileSerializationEvent.serializationFormat == "bytes"

        self.jsonConfigFileSerializationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileSerializationEvent.serializationFormat = "dict"
        self.jsonConfigFileSerializationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileSerializationEvent.serializationFormat = 123


    ###methods###
    """check methods"""
    def test_check_serializationFormat_conformity(self):
        assert self.jsonConfigFileSerializationEvent.check_serializationFormat_conformity() == True
        with mock.patch.object(self.jsonConfigFileSerializationEvent, "_serializationFormat", new=123):
            assert self.jsonConfigFileSerializationEvent.check_serializationFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonConfigFileSerializationEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileSerializationEvent.check_attributes_conformity() == False

        with patch.object(self.jsonConfigFileSerializationEvent, 'check_serializationFormat_conformity', return_value=False):
            assert self.jsonConfigFileSerializationEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "serializationFormat": "bytes",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonConfigFileSerializationEvent.update(updateData) == True
        assert self.jsonConfigFileSerializationEvent.id == 99
        assert self.jsonConfigFileSerializationEvent.serializationFormat == "bytes"
        assert self.jsonConfigFileSerializationEvent.targetId == 88

        assert self.jsonConfigFileSerializationEvent.update(False) == False
        assert self.jsonConfigFileSerializationEvent.update({"unknownOnly": 123}) == False

        self.jsonConfigFileSerializationEvent._readOnly = True
        assert self.jsonConfigFileSerializationEvent.update(updateData) == False
        self.jsonConfigFileSerializationEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonConfigFileSerializationEvent.to_dict()
        assert data["id"] == 1
        assert data["serializationFormat"] == "json"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonConfigFileSerializationEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonConfigFileSerializationEvent, 'check_conformity', return_value=False):
            assert self.jsonConfigFileSerializationEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonConfigFileSerializationEvent.to_dict()
        data["serializationFormat"] = "dict"
        data["targetId"] = 77
        assert self.jsonConfigFileSerializationEvent.from_dict(data) == True
        assert self.jsonConfigFileSerializationEvent.serializationFormat == "dict"
        assert self.jsonConfigFileSerializationEvent.targetId == 77

        assert self.jsonConfigFileSerializationEvent.from_dict(False) == False
        assert self.jsonConfigFileSerializationEvent.from_dict({"bad": "dict"}) == False

        self.jsonConfigFileSerializationEvent._readOnly = True
        assert self.jsonConfigFileSerializationEvent.from_dict(data) == False
        self.jsonConfigFileSerializationEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonConfigFileSerializationEvent)
        assert "id: 1" in strOutput
        assert "serializationFormat: json" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonConfigFileSerializationEvent, 'check_conformity', return_value=False):
            assert str(self.jsonConfigFileSerializationEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonConfigFileSerializationEvent.set_target_from_file, self.jsonConfigFileSerializationEvent.set_target_from_instance):
            self.jsonConfigFileSerializationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileSerializationEvent.targetId == 55
            assert self.jsonConfigFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileSerializationEvent.targetClassName == "CustomFile"
            assert self.jsonConfigFileSerializationEvent.targetClassId == 12
            assert self.jsonConfigFileSerializationEvent.targetClassCode == 0x120
            assert self.jsonConfigFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileSerializationEvent.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileSerializationEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileSerializationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileSerializationEvent.targetId == 55
            assert self.jsonConfigFileSerializationEvent.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileSerializationEvent.lock()
        assert self.jsonConfigFileSerializationEvent.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileSerializationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileSerializationEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileSerializationEvent.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonConfigFileSerializationEvent.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileSerializationEvent.targetFileName == "updated.json"
        assert self.jsonConfigFileSerializationEvent.targetFileSize == 88
        assert self.jsonConfigFileSerializationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileSerializationEvent.targetId == 43
        assert self.jsonConfigFileSerializationEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonConfigFileSerializationEvent, attrName, new=badValue):
                assert self.jsonConfigFileSerializationEvent.check_attributes_conformity() == False
                assert self.jsonConfigFileSerializationEvent.to_dict() == {}
                assert str(self.jsonConfigFileSerializationEvent) == "class not conform"

        with patch.object(ClassSerializationEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileSerializationEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonConfigFileSerializationEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileSerializationEvent(
            serializationFormat="json_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json config file serialization event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSerializationEvent_identity",
            description="instance of json config file serialization event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerializationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file serialization event_identity",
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
                JsonConfigFileSerializationEvent.__init_from_dict__(instance.to_dict()),
                JsonConfigFileSerializationEvent.__init_from_json__(instance.to_json()),
                JsonConfigFileSerializationEvent.__init_from_bytes__(instance.to_bytes())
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


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonConfigFileSerializationEvent, FileEvent)
        assert isinstance(self.jsonConfigFileSerializationEvent, FileSerializationEvent)
        assert isinstance(self.jsonConfigFileSerializationEvent, JsonFileEvent)
        assert isinstance(self.jsonConfigFileSerializationEvent, JsonFileSerializationEvent)
        assert isinstance(self.jsonConfigFileSerializationEvent, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileSerializationEvent, ConfigFileSerializationEvent)
        assert isinstance(self.jsonConfigFileSerializationEvent, JsonConfigFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileSerializationEvent.set_target_from_file, self.jsonConfigFileSerializationEvent.set_target_from_instance):
            self.jsonConfigFileSerializationEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileSerializationEvent.targetJsonIsValid == True
            assert self.jsonConfigFileSerializationEvent.targetJsonRootType == "object"
            assert self.jsonConfigFileSerializationEvent.targetJsonLength == 2

            checksum = self.jsonConfigFileSerializationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileSerializationEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileSerializationEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileSerializationEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileSerializationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileSerializationEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileSerializationEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileSerializationEvent, attrName)
            assert getattr(self.jsonConfigFileSerializationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileSerializationEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileSerializationEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileSerializationEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileSerializationEvent.to_dict() == {}
            assert str(self.jsonConfigFileSerializationEvent) == "class not conform"

            setattr(self.jsonConfigFileSerializationEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileSerializationEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileSerializationEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileSerializationEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileSerializationEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileSerializationEvent.set_target_from_file, self.jsonConfigFileSerializationEvent.set_target_from_instance):
            self.jsonConfigFileSerializationEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileSerializationEvent.targetConfigIsValid == True
            assert self.jsonConfigFileSerializationEvent.targetConfigFormat == "json"
            assert self.jsonConfigFileSerializationEvent.targetConfigIsComplete == True

            checksum = self.jsonConfigFileSerializationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileSerializationEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileSerializationEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileSerializationEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileSerializationEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileSerializationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileSerializationEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileSerializationEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileSerializationEvent, attrName)
            assert getattr(self.jsonConfigFileSerializationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileSerializationEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileSerializationEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileSerializationEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileSerializationEvent.to_dict() == {}
            assert str(self.jsonConfigFileSerializationEvent) == "class not conform"

            setattr(self.jsonConfigFileSerializationEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileSerializationEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileSerializationEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileSerializationEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileSerializationEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileSerializationEvent.to_dict()
        checksum = self.jsonConfigFileSerializationEvent.checksum

        assert self.jsonConfigFileSerializationEvent.update("not_a_dict") == False
        assert self.jsonConfigFileSerializationEvent.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileSerializationEvent.from_dict("not_a_dict") == False
        assert self.jsonConfigFileSerializationEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileSerializationEvent.checksum == checksum

        with mock.patch.object(JsonFileSerializationEvent, "to_dict", return_value=False):
            assert self.jsonConfigFileSerializationEvent.to_dict() == {}
        with mock.patch.object(JsonFileSerializationEvent, "from_dict", return_value=False):
            assert self.jsonConfigFileSerializationEvent.from_dict(data) == False
        with mock.patch.object(JsonFileSerializationEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileSerializationEvent.check_attributes_conformity() == False

        self.jsonConfigFileSerializationEvent.lock()
        assert self.jsonConfigFileSerializationEvent.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileSerializationEvent.from_dict(data) == False