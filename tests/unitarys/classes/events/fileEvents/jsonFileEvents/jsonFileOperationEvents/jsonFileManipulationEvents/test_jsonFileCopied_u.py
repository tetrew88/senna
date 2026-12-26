"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileCopied import *

class Test_jsonFileCopied_u(unittest.TestCase):
    """
        testing class of the JsonFileCopied

            attribute:
                jsonFileCopied: class to test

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
        self.jsonFileCopied = JsonFileCopied(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            fileAction="copy",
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
            event="json file copied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileCopied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileCopied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileCopiedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileCopied, JsonFileCopied)
        assert isinstance(self.jsonFileCopied, FileManipulationEvent)
        assert isinstance(self.jsonFileCopied, FileOperationEvent)
        assert isinstance(self.jsonFileCopied, JsonFileEvent)
        assert isinstance(self.jsonFileCopied, ClassEvent)
        assert isinstance(self.jsonFileCopied, Event)
        assert isinstance(self.jsonFileCopied, MainClass)
        assert isinstance(self.jsonFileCopied, Exception)

        assert self.jsonFileCopied.id == 1
        assert self.jsonFileCopied.targetFilePath == "data/report.json"
        assert self.jsonFileCopied.fileAction == "copy"
        assert self.jsonFileCopied.destinationPath == "data/archive/report.json"
        assert self.jsonFileCopied.targetFileSize == 100
        assert self.jsonFileCopied.targetFileName == "report.json"
        assert self.jsonFileCopied.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileCopied.targetId == 42
        assert self.jsonFileCopied.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileCopied.eventType == "jsonFileManipulationEvent"
        assert self.jsonFileCopied.event == "json file copied"
        assert self.jsonFileCopied.classType == "JsonFileCopied"
        assert self.jsonFileCopied.className == "JsonFileCopied"
        assert self.jsonFileCopied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileCopied(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "copy"
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileManipulationEvent"
        assert defaultEvt.event == "json file copied"
        assert defaultEvt.classType == "JsonFileCopied"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileCopied):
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
            JsonFileCopied(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileCopied(fileAction=123)
        with self.assertRaises(TypeError):
            JsonFileCopied(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonFileCopied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileCopied.to_dict()
        createdEvent = JsonFileCopied.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileCopied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileCopied.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileCopied.to_json()
        createdEvent = JsonFileCopied.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileCopied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileCopied.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileCopied.to_bytes()
        createdEvent = JsonFileCopied.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileCopied)
        assert isinstance(createdEvent, FileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "copy"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileCopied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileCopied.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileCopied.set_target_from_file, self.jsonFileCopied.set_target_from_instance):
            self.jsonFileCopied.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileCopied.targetId == 55
            assert self.jsonFileCopied.targetClassUuid == sourceFile.uuid
            assert self.jsonFileCopied.targetClassName == "CustomFile"
            assert self.jsonFileCopied.targetClassId == 12
            assert self.jsonFileCopied.targetClassCode == 0x120
            assert self.jsonFileCopied.targetFileSize == sourceFile.fileSize
            assert self.jsonFileCopied.targetFilePath == sourceFile.filePath
            assert self.jsonFileCopied.targetFileName == sourceFile.fileName
            assert self.jsonFileCopied.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonFileCopied.lock()
        assert self.jsonFileCopied.set_target_from_file(sourceFile) == False
        assert self.jsonFileCopied.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileCopied.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileCopied.update({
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
        assert self.jsonFileCopied.targetFileSize == 88
        assert self.jsonFileCopied.targetFilePath == "data/updated.json"
        assert self.jsonFileCopied.targetFileName == "updated.json"
        assert self.jsonFileCopied.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileCopied.targetId == 43
        assert self.jsonFileCopied.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileCopied(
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
            event="json file copied_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileCopied_identity",
            description="instance of json file copied event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileCopied_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file copied event_identity",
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
                JsonFileCopied.__init_from_dict__(instance.to_dict()),
                JsonFileCopied.__init_from_json__(instance.to_json()),
                JsonFileCopied.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileCopied, FileEvent)
        assert isinstance(self.jsonFileCopied, FileOperationEvent)
        assert isinstance(self.jsonFileCopied, FileManipulationEvent)
        assert isinstance(self.jsonFileCopied, FileCopied)
        assert isinstance(self.jsonFileCopied, JsonFileEvent)
        assert isinstance(self.jsonFileCopied, JsonFileOperationEvent)
        assert isinstance(self.jsonFileCopied, JsonFileManipulationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileCopied.set_target_from_file, self.jsonFileCopied.set_target_from_instance):
            self.jsonFileCopied.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileCopied.targetClassUuid == sourceFile.uuid
            assert self.jsonFileCopied.targetFilePath == sourceFile.filePath
            assert self.jsonFileCopied.targetJsonIsValid == True
            assert self.jsonFileCopied.targetJsonRootType == "object"
            assert self.jsonFileCopied.targetJsonLength == 2

            checksum = self.jsonFileCopied.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileCopied.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileCopied()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileCopied(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileCopied(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileCopied(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileCopied, attrName, newValue)
            assert getattr(self.jsonFileCopied, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileCopied, attrName, badValue)

            assert getattr(self.jsonFileCopied, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileCopied, attrName)
            assert getattr(self.jsonFileCopied, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileCopied, f"_{attrName}", badValue)
            assert getattr(self.jsonFileCopied, f"check_{attrName}_conformity")() == False
            assert self.jsonFileCopied.check_attributes_conformity() == False
            assert self.jsonFileCopied.to_dict() == {}
            assert str(self.jsonFileCopied) == "class not conform"

            setattr(self.jsonFileCopied, f"_{attrName}", goodValue)
            assert self.jsonFileCopied.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileCopied.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileCopied.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileCopied(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileCopied
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileCopied.to_dict()
        checksum = self.jsonFileCopied.checksum

        assert self.jsonFileCopied.update("not_a_dict") == False
        assert self.jsonFileCopied.update({"unknownKey": 1}) == False
        assert self.jsonFileCopied.from_dict("not_a_dict") == False
        assert self.jsonFileCopied.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileCopied.checksum == checksum

        with mock.patch.object(FileCopied, "to_dict", return_value=False):
            assert self.jsonFileCopied.to_dict() == {}
        with mock.patch.object(FileCopied, "from_dict", return_value=False):
            assert self.jsonFileCopied.from_dict(data) == False
        with mock.patch.object(FileCopied, "check_attributes_conformity", return_value=False):
            assert self.jsonFileCopied.check_attributes_conformity() == False

        self.jsonFileCopied.lock()
        assert self.jsonFileCopied.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileCopied.from_dict(data) == False
