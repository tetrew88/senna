"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileSerializationEvents.jsonFileDeserialized import *

class Test_jsonFileDeserialized_u(unittest.TestCase):
    """
        testing class of the JsonFileDeserialized

            attribute:
                jsonFileDeserialized: class to test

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
        self.jsonFileDeserialized = JsonFileDeserialized(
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
            eventType="jsonFileDeserialized",
            event="json file deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileDeserialized",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileDeserialized",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDeserializedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileDeserialized, JsonFileDeserialized)
        assert isinstance(self.jsonFileDeserialized, FileSerializationEvent)
        assert isinstance(self.jsonFileDeserialized, ClassSerializationEvent)
        assert isinstance(self.jsonFileDeserialized, JsonFileEvent)
        assert isinstance(self.jsonFileDeserialized, ClassEvent)
        assert isinstance(self.jsonFileDeserialized, Event)
        assert isinstance(self.jsonFileDeserialized, MainClass)
        assert isinstance(self.jsonFileDeserialized, Exception)

        assert self.jsonFileDeserialized.id == 1
        assert self.jsonFileDeserialized.serializationFormat == "json"
        assert self.jsonFileDeserialized.targetFilePath == "data/report.json"
        assert self.jsonFileDeserialized.targetFileName == "report.json"
        assert self.jsonFileDeserialized.targetFileSize == 100
        assert self.jsonFileDeserialized.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileDeserialized.targetId == 42
        assert self.jsonFileDeserialized.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileDeserialized.targetClassName == "TestTargetFile"
        assert self.jsonFileDeserialized.targetClassId == 10
        assert self.jsonFileDeserialized.targetClassCode == 0x100
        assert self.jsonFileDeserialized.eventType == "jsonFileDeserialized"
        assert self.jsonFileDeserialized.event == "json file deserialized"
        assert self.jsonFileDeserialized.classType == "JsonFileDeserialized"
        assert self.jsonFileDeserialized.className == "JsonFileDeserialized"
        assert self.jsonFileDeserialized.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileDeserialized = JsonFileDeserialized(readOnly=False)
        assert defaultFileDeserialized.id == 0
        assert defaultFileDeserialized.serializationFormat == "json"
        assert defaultFileDeserialized.targetId == 0
        assert defaultFileDeserialized.targetClassUuid == ""
        assert defaultFileDeserialized.eventType == "jsonFileSerializationEvent"
        assert defaultFileDeserialized.event == "json file deserialized"
        assert defaultFileDeserialized.classType == "JsonFileDeserialized"
        assert defaultFileDeserialized.className == "JsonFileDeserialized"
        assert defaultFileDeserialized.isConform == True

        with self.assertRaises(JsonFileDeserialized):
            raise defaultFileDeserialized
        with self.assertRaises(FileSerializationEvent):
            raise defaultFileDeserialized
        with self.assertRaises(ClassSerializationEvent):
            raise defaultFileDeserialized
        with self.assertRaises(JsonFileEvent):
            raise defaultFileDeserialized
        with self.assertRaises(ClassEvent):
            raise defaultFileDeserialized
        with self.assertRaises(Event):
            raise defaultFileDeserialized

        with self.assertRaises(TypeError):
            JsonFileDeserialized(serializationFormat=123)
        with self.assertRaises(TypeError):
            JsonFileDeserialized(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileDeserialized.to_dict()
        createdEvent = JsonFileDeserialized.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert isinstance(createdEvent, ClassSerializationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.serializationFormat == validDict["serializationFormat"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "jsonFileDeserialized"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDeserialized.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileDeserialized.__init_from_dict__({"serializationFormat": "json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileDeserialized.to_json()
        createdEvent = JsonFileDeserialized.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.jsonFileDeserialized.id
        assert createdEvent.serializationFormat == self.jsonFileDeserialized.serializationFormat
        assert createdEvent.targetId == self.jsonFileDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDeserialized.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileDeserialized.__init_from_json__(json.dumps({"serializationFormat": "json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileDeserialized.to_bytes()
        createdEvent = JsonFileDeserialized.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileDeserialized)
        assert isinstance(createdEvent, FileSerializationEvent)
        assert createdEvent.id == self.jsonFileDeserialized.id
        assert createdEvent.serializationFormat == self.jsonFileDeserialized.serializationFormat
        assert createdEvent.targetId == self.jsonFileDeserialized.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDeserialized.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileDeserialized.__init_from_bytes__(json.dumps({"serializationFormat": "json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileDeserialized.set_target_from_file, self.jsonFileDeserialized.set_target_from_instance):
            self.jsonFileDeserialized.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileDeserialized.targetId == 55
            assert self.jsonFileDeserialized.targetClassUuid == sourceFile.uuid
            assert self.jsonFileDeserialized.targetClassName == "CustomFile"
            assert self.jsonFileDeserialized.targetClassId == 12
            assert self.jsonFileDeserialized.targetClassCode == 0x120
            assert self.jsonFileDeserialized.targetFilePath == sourceFile.filePath
            assert self.jsonFileDeserialized.targetFileName == sourceFile.fileName
            assert self.jsonFileDeserialized.targetFileSize == sourceFile.fileSize
            assert self.jsonFileDeserialized.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileDeserialized.targetId == 55
            assert self.jsonFileDeserialized.targetFileSize == sourceFile.fileSize

        self.jsonFileDeserialized.lock()
        assert self.jsonFileDeserialized.set_target_from_file(sourceFile) == False
        assert self.jsonFileDeserialized.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileDeserialized.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileDeserialized.update({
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
        assert self.jsonFileDeserialized.targetFilePath == "data/updated.json"
        assert self.jsonFileDeserialized.targetFileName == "updated.json"
        assert self.jsonFileDeserialized.targetFileSize == 88
        assert self.jsonFileDeserialized.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileDeserialized.targetId == 43
        assert self.jsonFileDeserialized.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileDeserialized(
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
            event="json file deserialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeserialized_identity",
            description="instance of json file deserialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeserialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file deserialized event_identity",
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
                JsonFileDeserialized.__init_from_dict__(instance.to_dict()),
                JsonFileDeserialized.__init_from_json__(instance.to_json()),
                JsonFileDeserialized.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileDeserialized, FileEvent)
        assert isinstance(self.jsonFileDeserialized, FileSerializationEvent)
        assert isinstance(self.jsonFileDeserialized, FileDeserialized)
        assert isinstance(self.jsonFileDeserialized, JsonFileEvent)
        assert isinstance(self.jsonFileDeserialized, JsonFileSerializationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileDeserialized.set_target_from_file, self.jsonFileDeserialized.set_target_from_instance):
            self.jsonFileDeserialized.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileDeserialized.targetClassUuid == sourceFile.uuid
            assert self.jsonFileDeserialized.targetFilePath == sourceFile.filePath
            assert self.jsonFileDeserialized.targetJsonIsValid == True
            assert self.jsonFileDeserialized.targetJsonRootType == "object"
            assert self.jsonFileDeserialized.targetJsonLength == 2

            checksum = self.jsonFileDeserialized.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileDeserialized.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileDeserialized()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileDeserialized(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileDeserialized(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileDeserialized(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileDeserialized, attrName, newValue)
            assert getattr(self.jsonFileDeserialized, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileDeserialized, attrName, badValue)

            assert getattr(self.jsonFileDeserialized, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileDeserialized, attrName)
            assert getattr(self.jsonFileDeserialized, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileDeserialized, f"_{attrName}", badValue)
            assert getattr(self.jsonFileDeserialized, f"check_{attrName}_conformity")() == False
            assert self.jsonFileDeserialized.check_attributes_conformity() == False
            assert self.jsonFileDeserialized.to_dict() == {}
            assert str(self.jsonFileDeserialized) == "class not conform"

            setattr(self.jsonFileDeserialized, f"_{attrName}", goodValue)
            assert self.jsonFileDeserialized.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileDeserialized.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileDeserialized.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileDeserialized(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileDeserialized
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileDeserialized.to_dict()
        checksum = self.jsonFileDeserialized.checksum

        assert self.jsonFileDeserialized.update("not_a_dict") == False
        assert self.jsonFileDeserialized.update({"unknownKey": 1}) == False
        assert self.jsonFileDeserialized.from_dict("not_a_dict") == False
        assert self.jsonFileDeserialized.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileDeserialized.checksum == checksum

        with mock.patch.object(FileDeserialized, "to_dict", return_value=False):
            assert self.jsonFileDeserialized.to_dict() == {}
        with mock.patch.object(FileDeserialized, "from_dict", return_value=False):
            assert self.jsonFileDeserialized.from_dict(data) == False
        with mock.patch.object(FileDeserialized, "check_attributes_conformity", return_value=False):
            assert self.jsonFileDeserialized.check_attributes_conformity() == False

        self.jsonFileDeserialized.lock()
        assert self.jsonFileDeserialized.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileDeserialized.from_dict(data) == False
