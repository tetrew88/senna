"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileRenamed import *

class Test_jsonFileRenamed_u(unittest.TestCase):
    """
        testing class of the JsonFileRenamed

            attribute:
                jsonFileRenamed: class to test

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
        self.jsonFileRenamed = JsonFileRenamed(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            fileAction="rename",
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
            event="json file renamed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileRenamed",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileRenamed",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileRenamedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileRenamed, JsonFileRenamed)
        assert isinstance(self.jsonFileRenamed, FileManipulationEvent)
        assert isinstance(self.jsonFileRenamed, FileOperationEvent)
        assert isinstance(self.jsonFileRenamed, JsonFileEvent)
        assert isinstance(self.jsonFileRenamed, ClassEvent)
        assert isinstance(self.jsonFileRenamed, Event)
        assert isinstance(self.jsonFileRenamed, MainClass)
        assert isinstance(self.jsonFileRenamed, Exception)

        assert self.jsonFileRenamed.id == 1
        assert self.jsonFileRenamed.targetFilePath == "data/report.json"
        assert self.jsonFileRenamed.fileAction == "rename"
        assert self.jsonFileRenamed.destinationPath == "data/archive/report.json"
        assert self.jsonFileRenamed.targetFileSize == 100
        assert self.jsonFileRenamed.targetFileName == "report.json"
        assert self.jsonFileRenamed.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileRenamed.targetId == 42
        assert self.jsonFileRenamed.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileRenamed.eventType == "jsonFileManipulationEvent"
        assert self.jsonFileRenamed.event == "json file renamed"
        assert self.jsonFileRenamed.classType == "JsonFileRenamed"
        assert self.jsonFileRenamed.className == "JsonFileRenamed"
        assert self.jsonFileRenamed.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileRenamed(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "rename"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileManipulationEvent"
        assert defaultEvt.event == "json file renamed"
        assert defaultEvt.classType == "JsonFileRenamed"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileRenamed):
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
            JsonFileRenamed(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileRenamed(fileAction=123)
        with self.assertRaises(TypeError):
            JsonFileRenamed(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonFileRenamed(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileRenamed.to_dict()
        createdEvent = JsonFileRenamed.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileRenamed)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "rename"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileRenamed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileRenamed.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileRenamed.to_json()
        createdEvent = JsonFileRenamed.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileRenamed)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "rename"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileRenamed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileRenamed.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileRenamed.to_bytes()
        createdEvent = JsonFileRenamed.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileRenamed)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "rename"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileRenamed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileRenamed.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileRenamed.set_target_from_file, self.jsonFileRenamed.set_target_from_instance):
            self.jsonFileRenamed.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileRenamed.targetId == 55
            assert self.jsonFileRenamed.targetClassUuid == sourceFile.uuid
            assert self.jsonFileRenamed.targetClassName == "CustomFile"
            assert self.jsonFileRenamed.targetClassId == 12
            assert self.jsonFileRenamed.targetClassCode == 0x120
            assert self.jsonFileRenamed.targetFileSize == sourceFile.fileSize
            assert self.jsonFileRenamed.targetFilePath == sourceFile.filePath
            assert self.jsonFileRenamed.targetFileName == sourceFile.fileName
            assert self.jsonFileRenamed.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonFileRenamed.lock()
        assert self.jsonFileRenamed.set_target_from_file(sourceFile) == False
        assert self.jsonFileRenamed.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileRenamed.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileRenamed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileRenamed.update({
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
        assert self.jsonFileRenamed.targetFileSize == 88
        assert self.jsonFileRenamed.targetFilePath == "data/updated.json"
        assert self.jsonFileRenamed.targetFileName == "updated.json"
        assert self.jsonFileRenamed.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileRenamed.targetId == 43
        assert self.jsonFileRenamed.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileRenamed(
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
            event="json file renamed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileRenamed_identity",
            description="instance of json file renamed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileRenamed_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file renamed event_identity",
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
                JsonFileRenamed.__init_from_dict__(instance.to_dict()),
                JsonFileRenamed.__init_from_json__(instance.to_json()),
                JsonFileRenamed.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileRenamed, FileEvent)
        assert isinstance(self.jsonFileRenamed, FileOperationEvent)
        assert isinstance(self.jsonFileRenamed, FileManipulationEvent)
        assert isinstance(self.jsonFileRenamed, FileRenamed)
        assert isinstance(self.jsonFileRenamed, JsonFileEvent)
        assert isinstance(self.jsonFileRenamed, JsonFileOperationEvent)
        assert isinstance(self.jsonFileRenamed, JsonFileManipulationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileRenamed.set_target_from_file, self.jsonFileRenamed.set_target_from_instance):
            self.jsonFileRenamed.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileRenamed.targetClassUuid == sourceFile.uuid
            assert self.jsonFileRenamed.targetFilePath == sourceFile.filePath
            assert self.jsonFileRenamed.targetJsonIsValid == True
            assert self.jsonFileRenamed.targetJsonRootType == "object"
            assert self.jsonFileRenamed.targetJsonLength == 2

            checksum = self.jsonFileRenamed.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileRenamed.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileRenamed()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileRenamed(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileRenamed(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileRenamed(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileRenamed, attrName, newValue)
            assert getattr(self.jsonFileRenamed, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileRenamed, attrName, badValue)

            assert getattr(self.jsonFileRenamed, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileRenamed, attrName)
            assert getattr(self.jsonFileRenamed, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileRenamed, f"_{attrName}", badValue)
            assert getattr(self.jsonFileRenamed, f"check_{attrName}_conformity")() == False
            assert self.jsonFileRenamed.check_attributes_conformity() == False
            assert self.jsonFileRenamed.to_dict() == {}
            assert str(self.jsonFileRenamed) == "class not conform"

            setattr(self.jsonFileRenamed, f"_{attrName}", goodValue)
            assert self.jsonFileRenamed.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileRenamed.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileRenamed.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileRenamed(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileRenamed
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileRenamed.to_dict()
        checksum = self.jsonFileRenamed.checksum

        assert self.jsonFileRenamed.update("not_a_dict") == False
        assert self.jsonFileRenamed.update({"unknownKey": 1}) == False
        assert self.jsonFileRenamed.from_dict("not_a_dict") == False
        assert self.jsonFileRenamed.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileRenamed.checksum == checksum

        with mock.patch.object(FileRenamed, "to_dict", return_value=False):
            assert self.jsonFileRenamed.to_dict() == {}
        with mock.patch.object(FileRenamed, "from_dict", return_value=False):
            assert self.jsonFileRenamed.from_dict(data) == False
        with mock.patch.object(FileRenamed, "check_attributes_conformity", return_value=False):
            assert self.jsonFileRenamed.check_attributes_conformity() == False

        self.jsonFileRenamed.lock()
        assert self.jsonFileRenamed.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileRenamed.from_dict(data) == False
