"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileMoved import *

class Test_jsonFileMoved_u(unittest.TestCase):
    """
        testing class of the JsonFileMoved

            attribute:
                jsonFileMoved: class to test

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
        self.jsonFileMoved = JsonFileMoved(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            fileAction="move",
            destinationPath="data/archive/report.json",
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
            event="json file moved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileMoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileMoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileMovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileMoved, JsonFileMoved)
        assert isinstance(self.jsonFileMoved, FileManipulationEvent)
        assert isinstance(self.jsonFileMoved, FileOperationEvent)
        assert isinstance(self.jsonFileMoved, JsonFileEvent)
        assert isinstance(self.jsonFileMoved, ClassEvent)
        assert isinstance(self.jsonFileMoved, Event)
        assert isinstance(self.jsonFileMoved, MainClass)
        assert isinstance(self.jsonFileMoved, Exception)

        assert self.jsonFileMoved.id == 1
        assert self.jsonFileMoved.targetFilePath == "data/report.json"
        assert self.jsonFileMoved.fileAction == "move"
        assert self.jsonFileMoved.destinationPath == "data/archive/report.json"
        assert self.jsonFileMoved.targetFileSize == 100
        assert self.jsonFileMoved.targetFileName == "report.json"
        assert self.jsonFileMoved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileMoved.targetId == 42
        assert self.jsonFileMoved.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileMoved.eventType == "jsonFileManipulationEvent"
        assert self.jsonFileMoved.event == "json file moved"
        assert self.jsonFileMoved.classType == "JsonFileMoved"
        assert self.jsonFileMoved.className == "JsonFileMoved"
        assert self.jsonFileMoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileMoved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "move"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileManipulationEvent"
        assert defaultEvt.event == "json file moved"
        assert defaultEvt.classType == "JsonFileMoved"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileMoved):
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
            JsonFileMoved(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileMoved(fileAction=123)
        with self.assertRaises(TypeError):
            JsonFileMoved(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonFileMoved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileMoved.to_dict()
        createdEvent = JsonFileMoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileMoved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileMoved.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileMoved.to_json()
        createdEvent = JsonFileMoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileMoved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileMoved.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileMoved.to_bytes()
        createdEvent = JsonFileMoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileMoved)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileMoved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileMoved.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileMoved.set_target_from_file, self.jsonFileMoved.set_target_from_instance):
            self.jsonFileMoved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileMoved.targetId == 55
            assert self.jsonFileMoved.targetClassUuid == sourceFile.uuid
            assert self.jsonFileMoved.targetClassName == "CustomFile"
            assert self.jsonFileMoved.targetClassId == 12
            assert self.jsonFileMoved.targetClassCode == 0x120
            assert self.jsonFileMoved.targetFileSize == sourceFile.fileSize
            assert self.jsonFileMoved.targetFilePath == sourceFile.filePath
            assert self.jsonFileMoved.targetFileName == sourceFile.fileName
            assert self.jsonFileMoved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonFileMoved.lock()
        assert self.jsonFileMoved.set_target_from_file(sourceFile) == False
        assert self.jsonFileMoved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileMoved.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileMoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileMoved.update({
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
        assert self.jsonFileMoved.targetFileSize == 88
        assert self.jsonFileMoved.targetFilePath == "data/updated.json"
        assert self.jsonFileMoved.targetFileName == "updated.json"
        assert self.jsonFileMoved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileMoved.targetId == 43
        assert self.jsonFileMoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileMoved(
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
            event="json file moved_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileMoved_identity",
            description="instance of json file moved event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileMoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file moved event_identity",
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
                JsonFileMoved.__init_from_dict__(instance.to_dict()),
                JsonFileMoved.__init_from_json__(instance.to_json()),
                JsonFileMoved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileMoved, FileEvent)
        assert isinstance(self.jsonFileMoved, FileOperationEvent)
        assert isinstance(self.jsonFileMoved, FileManipulationEvent)
        assert isinstance(self.jsonFileMoved, FileMoved)
        assert isinstance(self.jsonFileMoved, JsonFileEvent)
        assert isinstance(self.jsonFileMoved, JsonFileOperationEvent)
        assert isinstance(self.jsonFileMoved, JsonFileManipulationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileMoved.set_target_from_file, self.jsonFileMoved.set_target_from_instance):
            self.jsonFileMoved.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileMoved.targetClassUuid == sourceFile.uuid
            assert self.jsonFileMoved.targetFilePath == sourceFile.filePath
            assert self.jsonFileMoved.targetJsonIsValid == True
            assert self.jsonFileMoved.targetJsonRootType == "object"
            assert self.jsonFileMoved.targetJsonLength == 2

            checksum = self.jsonFileMoved.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileMoved.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileMoved()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileMoved(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileMoved(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileMoved(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileMoved, attrName, newValue)
            assert getattr(self.jsonFileMoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileMoved, attrName, badValue)

            assert getattr(self.jsonFileMoved, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileMoved, attrName)
            assert getattr(self.jsonFileMoved, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileMoved, f"_{attrName}", badValue)
            assert getattr(self.jsonFileMoved, f"check_{attrName}_conformity")() == False
            assert self.jsonFileMoved.check_attributes_conformity() == False
            assert self.jsonFileMoved.to_dict() == {}
            assert str(self.jsonFileMoved) == "class not conform"

            setattr(self.jsonFileMoved, f"_{attrName}", goodValue)
            assert self.jsonFileMoved.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileMoved.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileMoved.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileMoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileMoved
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileMoved.to_dict()
        checksum = self.jsonFileMoved.checksum

        assert self.jsonFileMoved.update("not_a_dict") == False
        assert self.jsonFileMoved.update({"unknownKey": 1}) == False
        assert self.jsonFileMoved.from_dict("not_a_dict") == False
        assert self.jsonFileMoved.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileMoved.checksum == checksum

        with mock.patch.object(FileMoved, "to_dict", return_value=False):
            assert self.jsonFileMoved.to_dict() == {}
        with mock.patch.object(FileMoved, "from_dict", return_value=False):
            assert self.jsonFileMoved.from_dict(data) == False
        with mock.patch.object(FileMoved, "check_attributes_conformity", return_value=False):
            assert self.jsonFileMoved.check_attributes_conformity() == False

        self.jsonFileMoved.lock()
        assert self.jsonFileMoved.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileMoved.from_dict(data) == False
