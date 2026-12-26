"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileSerializationEvents.jsonFileSerializationEvent import *

class Test_jsonFileSerializationEvent_u(unittest.TestCase):
    """
        testing class of the JsonFileSerializationEvent

            attribute:
                jsonFileSerializationEvent: class to test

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
        self.jsonFileSerializationEvent = JsonFileSerializationEvent(
            id=1,
            serializationFormat="json",
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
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
            eventType="jsonFileSerializationEvent",
            event="json file serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileSerializationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileSerializationEvent",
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
        assert isinstance(self.jsonFileSerializationEvent, JsonFileSerializationEvent)
        assert isinstance(self.jsonFileSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.jsonFileSerializationEvent, JsonFileEvent)
        assert isinstance(self.jsonFileSerializationEvent, ClassEvent)
        assert isinstance(self.jsonFileSerializationEvent, Event)
        assert isinstance(self.jsonFileSerializationEvent, MainClass)
        assert isinstance(self.jsonFileSerializationEvent, Exception)

        assert self.jsonFileSerializationEvent.id == 1
        assert self.jsonFileSerializationEvent.serializationFormat == "json"
        assert self.jsonFileSerializationEvent.targetFilePath == "data/report.json"
        assert self.jsonFileSerializationEvent.targetFileName == "report.json"
        assert self.jsonFileSerializationEvent.targetFileSize == 100
        assert self.jsonFileSerializationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileSerializationEvent.targetId == 42
        assert self.jsonFileSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileSerializationEvent.eventType == "jsonFileSerializationEvent"
        assert self.jsonFileSerializationEvent.classType == "JsonFileSerializationEvent"
        assert self.jsonFileSerializationEvent.className == "JsonFileSerializationEvent"
        assert self.jsonFileSerializationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = JsonFileSerializationEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.serializationFormat == "json"
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "jsonFileSerializationEvent"
        assert defaultEvent.event == "json file serialization event"
        assert defaultEvent.classType == "JsonFileSerializationEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(JsonFileSerializationEvent):
            raise defaultEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultEvent
        with self.assertRaises(JsonFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            JsonFileSerializationEvent(serializationFormat=123)
        with self.assertRaises(TypeError):
            JsonFileSerializationEvent(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileSerializationEvent.to_dict()
        createdEvent = JsonFileSerializationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileSerializationEvent.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileSerializationEvent.to_json()
        createdEvent = JsonFileSerializationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileSerializationEvent)
        assert createdEvent.serializationFormat == self.jsonFileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileSerializationEvent.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileSerializationEvent.to_bytes()
        createdEvent = JsonFileSerializationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileSerializationEvent)
        assert createdEvent.serializationFormat == self.jsonFileSerializationEvent.serializationFormat
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileSerializationEvent.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_serializationFormat(self):
        assert self.jsonFileSerializationEvent.serializationFormat == "json"

    def test_serializationFormat_setter(self):
        self.jsonFileSerializationEvent.serializationFormat = "bytes"
        assert self.jsonFileSerializationEvent.serializationFormat == "bytes"

        self.jsonFileSerializationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileSerializationEvent.serializationFormat = "dict"
        self.jsonFileSerializationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileSerializationEvent.serializationFormat = 123


    ###methods###
    """check methods"""
    def test_check_serializationFormat_conformity(self):
        assert self.jsonFileSerializationEvent.check_serializationFormat_conformity() == True
        with mock.patch.object(self.jsonFileSerializationEvent, "_serializationFormat", new=123):
            assert self.jsonFileSerializationEvent.check_serializationFormat_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonFileSerializationEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileSerializationEvent.check_attributes_conformity() == False

        with patch.object(self.jsonFileSerializationEvent, 'check_serializationFormat_conformity', return_value=False):
            assert self.jsonFileSerializationEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "serializationFormat": "bytes",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonFileSerializationEvent.update(updateData) == True
        assert self.jsonFileSerializationEvent.id == 99
        assert self.jsonFileSerializationEvent.serializationFormat == "bytes"
        assert self.jsonFileSerializationEvent.targetId == 88

        assert self.jsonFileSerializationEvent.update(False) == False
        assert self.jsonFileSerializationEvent.update({"unknownOnly": 123}) == False

        self.jsonFileSerializationEvent._readOnly = True
        assert self.jsonFileSerializationEvent.update(updateData) == False
        self.jsonFileSerializationEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileSerializationEvent.to_dict()
        assert data["id"] == 1
        assert data["serializationFormat"] == "json"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.jsonFileSerializationEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonFileSerializationEvent, 'check_conformity', return_value=False):
            assert self.jsonFileSerializationEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonFileSerializationEvent.to_dict()
        data["serializationFormat"] = "dict"
        data["targetId"] = 77
        assert self.jsonFileSerializationEvent.from_dict(data) == True
        assert self.jsonFileSerializationEvent.serializationFormat == "dict"
        assert self.jsonFileSerializationEvent.targetId == 77

        assert self.jsonFileSerializationEvent.from_dict(False) == False
        assert self.jsonFileSerializationEvent.from_dict({"bad": "dict"}) == False

        self.jsonFileSerializationEvent._readOnly = True
        assert self.jsonFileSerializationEvent.from_dict(data) == False
        self.jsonFileSerializationEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileSerializationEvent)
        assert "id: 1" in strOutput
        assert "serializationFormat: json" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.jsonFileSerializationEvent, 'check_conformity', return_value=False):
            assert str(self.jsonFileSerializationEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonFileSerializationEvent.set_target_from_file, self.jsonFileSerializationEvent.set_target_from_instance):
            self.jsonFileSerializationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileSerializationEvent.targetId == 55
            assert self.jsonFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileSerializationEvent.targetClassName == "CustomFile"
            assert self.jsonFileSerializationEvent.targetClassId == 12
            assert self.jsonFileSerializationEvent.targetClassCode == 0x120
            assert self.jsonFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileSerializationEvent.targetFileName == sourceFile.fileName
            assert self.jsonFileSerializationEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonFileSerializationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileSerializationEvent.targetId == 55
            assert self.jsonFileSerializationEvent.targetFileSize == sourceFile.fileSize

        self.jsonFileSerializationEvent.lock()
        assert self.jsonFileSerializationEvent.set_target_from_file(sourceFile) == False
        assert self.jsonFileSerializationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileSerializationEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileSerializationEvent.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonFileSerializationEvent.targetFilePath == "data/updated.json"
        assert self.jsonFileSerializationEvent.targetFileName == "updated.json"
        assert self.jsonFileSerializationEvent.targetFileSize == 88
        assert self.jsonFileSerializationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileSerializationEvent.targetId == 43
        assert self.jsonFileSerializationEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            JsonFileSerializationEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileSerializationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileSerializationEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileSerializationEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.jsonFileSerializationEvent, attrName, new=badValue):
                assert self.jsonFileSerializationEvent.check_attributes_conformity() == False
                assert self.jsonFileSerializationEvent.to_dict() == {}
                assert str(self.jsonFileSerializationEvent) == "class not conform"

        with patch.object(ClassSerializationEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileSerializationEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.jsonFileSerializationEvent)
        assert "targetFilePath: data/report.json" in strOutput
        assert "targetFileName: report.json" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileSerializationEvent(
            serializationFormat="json_identity",
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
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
            event="json file serialization event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileSerializationEvent_identity",
            description="instance of json file serialization event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileSerializationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file serialization event_identity",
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
                JsonFileSerializationEvent.__init_from_dict__(instance.to_dict()),
                JsonFileSerializationEvent.__init_from_json__(instance.to_json()),
                JsonFileSerializationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileSerializationEvent, FileEvent)
        assert isinstance(self.jsonFileSerializationEvent, FileSerializationEvent)
        assert isinstance(self.jsonFileSerializationEvent, JsonFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileSerializationEvent.set_target_from_file, self.jsonFileSerializationEvent.set_target_from_instance):
            self.jsonFileSerializationEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileSerializationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileSerializationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileSerializationEvent.targetJsonIsValid == True
            assert self.jsonFileSerializationEvent.targetJsonRootType == "object"
            assert self.jsonFileSerializationEvent.targetJsonLength == 2

            checksum = self.jsonFileSerializationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileSerializationEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileSerializationEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileSerializationEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileSerializationEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileSerializationEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileSerializationEvent, attrName, newValue)
            assert getattr(self.jsonFileSerializationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileSerializationEvent, attrName, badValue)

            assert getattr(self.jsonFileSerializationEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileSerializationEvent, attrName)
            assert getattr(self.jsonFileSerializationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileSerializationEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonFileSerializationEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonFileSerializationEvent.check_attributes_conformity() == False
            assert self.jsonFileSerializationEvent.to_dict() == {}
            assert str(self.jsonFileSerializationEvent) == "class not conform"

            setattr(self.jsonFileSerializationEvent, f"_{attrName}", goodValue)
            assert self.jsonFileSerializationEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileSerializationEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileSerializationEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileSerializationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileSerializationEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileSerializationEvent.to_dict()
        checksum = self.jsonFileSerializationEvent.checksum

        assert self.jsonFileSerializationEvent.update("not_a_dict") == False
        assert self.jsonFileSerializationEvent.update({"unknownKey": 1}) == False
        assert self.jsonFileSerializationEvent.from_dict("not_a_dict") == False
        assert self.jsonFileSerializationEvent.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileSerializationEvent.checksum == checksum

        with mock.patch.object(FileSerializationEvent, "to_dict", return_value=False):
            assert self.jsonFileSerializationEvent.to_dict() == {}
        with mock.patch.object(FileSerializationEvent, "from_dict", return_value=False):
            assert self.jsonFileSerializationEvent.from_dict(data) == False
        with mock.patch.object(FileSerializationEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonFileSerializationEvent.check_attributes_conformity() == False

        self.jsonFileSerializationEvent.lock()
        assert self.jsonFileSerializationEvent.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileSerializationEvent.from_dict(data) == False
