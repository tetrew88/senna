"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileDeleted import *

class Test_jsonFileDeleted_u(unittest.TestCase):
    """
        testing class of the JsonFileDeleted

            attribute:
                jsonFileDeleted: class to test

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
        self.jsonFileDeleted = JsonFileDeleted(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            fileAction="delete",
            destinationPath="",
            targetFileSize=100,
            targetFileName="report.json",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonFileManipulationEvent",
            event="json file deleted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileDeleted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileDeleted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDeletedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileDeleted, JsonFileDeleted)
        assert isinstance(self.jsonFileDeleted, FileManipulationEvent)
        assert isinstance(self.jsonFileDeleted, FileOperationEvent)
        assert isinstance(self.jsonFileDeleted, JsonFileEvent)
        assert isinstance(self.jsonFileDeleted, ClassEvent)
        assert isinstance(self.jsonFileDeleted, Event)
        assert isinstance(self.jsonFileDeleted, MainClass)
        assert isinstance(self.jsonFileDeleted, Exception)

        assert self.jsonFileDeleted.id == 1
        assert self.jsonFileDeleted.targetFilePath == "data/report.json"
        assert self.jsonFileDeleted.fileAction == "delete"
        assert self.jsonFileDeleted.destinationPath == ""
        assert self.jsonFileDeleted.targetFileSize == 100
        assert self.jsonFileDeleted.targetFileName == "report.json"
        assert self.jsonFileDeleted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileDeleted.targetId == 42
        assert self.jsonFileDeleted.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileDeleted.eventType == "jsonFileManipulationEvent"
        assert self.jsonFileDeleted.event == "json file deleted"
        assert self.jsonFileDeleted.classType == "JsonFileDeleted"
        assert self.jsonFileDeleted.className == "JsonFileDeleted"
        assert self.jsonFileDeleted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileDeleted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "delete"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileManipulationEvent"
        assert defaultEvt.event == "json file deleted"
        assert defaultEvt.classType == "JsonFileDeleted"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileDeleted):
            raise defaultEvt
        with self.assertRaises(FileManipulationEvent):
            raise defaultEvt
        with self.assertRaises(FileOperationEvent):
            raise defaultEvt
        with self.assertRaises(JsonFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonFileDeleted(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileDeleted(fileAction=123)
        with self.assertRaises(TypeError):
            JsonFileDeleted(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonFileDeleted(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileDeleted.to_dict()
        createdEvent = JsonFileDeleted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDeleted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileDeleted.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileDeleted.to_json()
        createdEvent = JsonFileDeleted.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDeleted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileDeleted.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileDeleted.to_bytes()
        createdEvent = JsonFileDeleted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileDeleted)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "delete"
        assert createdEvent.destinationPath == ""
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDeleted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileDeleted.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileDeleted.set_target_from_file, self.jsonFileDeleted.set_target_from_instance):
            self.jsonFileDeleted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileDeleted.targetId == 55
            assert self.jsonFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.jsonFileDeleted.targetClassName == "CustomFile"
            assert self.jsonFileDeleted.targetClassId == 12
            assert self.jsonFileDeleted.targetClassCode == 0x120
            assert self.jsonFileDeleted.targetFileSize == sourceFile.fileSize
            assert self.jsonFileDeleted.targetFilePath == sourceFile.filePath
            assert self.jsonFileDeleted.targetFileName == sourceFile.fileName
            assert self.jsonFileDeleted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonFileDeleted.lock()
        assert self.jsonFileDeleted.set_target_from_file(sourceFile) == False
        assert self.jsonFileDeleted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileDeleted.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileDeleted.update({
            "targetFileSize": 88,
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonFileDeleted.targetFileSize == 88
        assert self.jsonFileDeleted.targetFilePath == "data/updated.json"
        assert self.jsonFileDeleted.targetFileName == "updated.json"
        assert self.jsonFileDeleted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileDeleted.targetId == 43
        assert self.jsonFileDeleted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileDeleted(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetFilePath="_identity",
            fileAction="_identity",
            destinationPath="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileManipulationEvent_identity",
            event="json file deleted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDeleted_identity",
            description="instance of json file deleted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDeleted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file deleted event_identity",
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
                JsonFileDeleted.__init_from_dict__(instance.to_dict()),
                JsonFileDeleted.__init_from_json__(instance.to_json()),
                JsonFileDeleted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileDeleted, FileEvent)
        assert isinstance(self.jsonFileDeleted, FileOperationEvent)
        assert isinstance(self.jsonFileDeleted, FileManipulationEvent)
        assert isinstance(self.jsonFileDeleted, FileDeleted)
        assert isinstance(self.jsonFileDeleted, JsonFileEvent)
        assert isinstance(self.jsonFileDeleted, JsonFileOperationEvent)
        assert isinstance(self.jsonFileDeleted, JsonFileManipulationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileDeleted.set_target_from_file, self.jsonFileDeleted.set_target_from_instance):
            self.jsonFileDeleted.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileDeleted.targetClassUuid == sourceFile.uuid
            assert self.jsonFileDeleted.targetFilePath == sourceFile.filePath
            assert self.jsonFileDeleted.targetJsonIsValid == True
            assert self.jsonFileDeleted.targetJsonRootType == "object"
            assert self.jsonFileDeleted.targetJsonLength == 2

            checksum = self.jsonFileDeleted.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileDeleted.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileDeleted()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileDeleted(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileDeleted(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileDeleted(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileDeleted, attrName, newValue)
            assert getattr(self.jsonFileDeleted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileDeleted, attrName, badValue)

            assert getattr(self.jsonFileDeleted, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileDeleted, attrName)
            assert getattr(self.jsonFileDeleted, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileDeleted, f"_{attrName}", badValue)
            assert getattr(self.jsonFileDeleted, f"check_{attrName}_conformity")() == False
            assert self.jsonFileDeleted.check_attributes_conformity() == False
            assert self.jsonFileDeleted.to_dict() == {}
            assert str(self.jsonFileDeleted) == "class not conform"

            setattr(self.jsonFileDeleted, f"_{attrName}", goodValue)
            assert self.jsonFileDeleted.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileDeleted.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileDeleted.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileDeleted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileDeleted
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileDeleted.to_dict()
        checksum = self.jsonFileDeleted.checksum

        assert self.jsonFileDeleted.update("not_a_dict") == False
        assert self.jsonFileDeleted.update({"unknownKey": 1}) == False
        assert self.jsonFileDeleted.from_dict("not_a_dict") == False
        assert self.jsonFileDeleted.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileDeleted.checksum == checksum

        with mock.patch.object(FileDeleted, "to_dict", return_value=False):
            assert self.jsonFileDeleted.to_dict() == {}
        with mock.patch.object(FileDeleted, "from_dict", return_value=False):
            assert self.jsonFileDeleted.from_dict(data) == False
        with mock.patch.object(FileDeleted, "check_attributes_conformity", return_value=False):
            assert self.jsonFileDeleted.check_attributes_conformity() == False

        self.jsonFileDeleted.lock()
        assert self.jsonFileDeleted.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileDeleted.from_dict(data) == False
