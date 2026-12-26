"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileWriteEvents.jsonFileWritten import *

class Test_jsonFileWritten_u(unittest.TestCase):
    """
        testing class of the JsonFileWritten

            attribute:
                jsonFileWritten: class to test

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
        self.jsonFileWritten = JsonFileWritten(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            fileAction="write",
            targetFileSize=100,
            targetFileName="report.json",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonFileWriteEvent",
            event="json file written",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileWritten",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileWritten",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileWrittenTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileWritten, JsonFileWritten)
        assert isinstance(self.jsonFileWritten, FileWriteEvent)
        assert isinstance(self.jsonFileWritten, FileOperationEvent)
        assert isinstance(self.jsonFileWritten, JsonFileEvent)
        assert isinstance(self.jsonFileWritten, ClassEvent)
        assert isinstance(self.jsonFileWritten, Event)
        assert isinstance(self.jsonFileWritten, MainClass)
        assert isinstance(self.jsonFileWritten, Exception)

        assert self.jsonFileWritten.id == 1
        assert self.jsonFileWritten.targetFilePath == "data/report.json"
        assert self.jsonFileWritten.fileAction == "write"
        assert self.jsonFileWritten.targetFileSize == 100
        assert self.jsonFileWritten.targetFileName == "report.json"
        assert self.jsonFileWritten.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileWritten.targetId == 42
        assert self.jsonFileWritten.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileWritten.eventType == "jsonFileWriteEvent"
        assert self.jsonFileWritten.event == "json file written"
        assert self.jsonFileWritten.classType == "JsonFileWritten"
        assert self.jsonFileWritten.className == "JsonFileWritten"
        assert self.jsonFileWritten.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileWritten(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "write"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileWriteEvent"
        assert defaultEvt.event == "json file written"
        assert defaultEvt.classType == "JsonFileWritten"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileWritten):
            raise defaultEvt
        with self.assertRaises(FileWriteEvent):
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
            JsonFileWritten(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileWritten(fileAction=123)
        with self.assertRaises(TypeError):
            JsonFileWritten(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileWritten.to_dict()
        createdEvent = JsonFileWritten.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "write"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileWritten.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileWritten.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileWritten.to_json()
        createdEvent = JsonFileWritten.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileWritten.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileWritten.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileWritten.to_bytes()
        createdEvent = JsonFileWritten.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileWritten)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "write"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileWritten.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileWritten.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileWritten.set_target_from_file, self.jsonFileWritten.set_target_from_instance):
            self.jsonFileWritten.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileWritten.targetId == 55
            assert self.jsonFileWritten.targetClassUuid == sourceFile.uuid
            assert self.jsonFileWritten.targetClassName == "CustomFile"
            assert self.jsonFileWritten.targetClassId == 12
            assert self.jsonFileWritten.targetClassCode == 0x120
            assert self.jsonFileWritten.targetFileSize == sourceFile.fileSize
            assert self.jsonFileWritten.targetFilePath == sourceFile.filePath
            assert self.jsonFileWritten.targetFileName == sourceFile.fileName
            assert self.jsonFileWritten.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonFileWritten.lock()
        assert self.jsonFileWritten.set_target_from_file(sourceFile) == False
        assert self.jsonFileWritten.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileWritten.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileWritten(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileWritten.update({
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
        assert self.jsonFileWritten.targetFileSize == 88
        assert self.jsonFileWritten.targetFilePath == "data/updated.json"
        assert self.jsonFileWritten.targetFileName == "updated.json"
        assert self.jsonFileWritten.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileWritten.targetId == 43
        assert self.jsonFileWritten.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileWritten(
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetFilePath="_identity",
            fileAction="_identity",
            targetFileSize=1,
            targetFileName="_identity",
            targetFileChecksum="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="fileWriteEvent_identity",
            event="json file written_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileWritten_identity",
            description="instance of json file written event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileWritten_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file written event_identity",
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
                JsonFileWritten.__init_from_dict__(instance.to_dict()),
                JsonFileWritten.__init_from_json__(instance.to_json()),
                JsonFileWritten.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileWritten, FileEvent)
        assert isinstance(self.jsonFileWritten, FileOperationEvent)
        assert isinstance(self.jsonFileWritten, FileWriteEvent)
        assert isinstance(self.jsonFileWritten, FileWritten)
        assert isinstance(self.jsonFileWritten, JsonFileEvent)
        assert isinstance(self.jsonFileWritten, JsonFileOperationEvent)
        assert isinstance(self.jsonFileWritten, JsonFileWriteEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileWritten.set_target_from_file, self.jsonFileWritten.set_target_from_instance):
            self.jsonFileWritten.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileWritten.targetClassUuid == sourceFile.uuid
            assert self.jsonFileWritten.targetFilePath == sourceFile.filePath
            assert self.jsonFileWritten.targetJsonIsValid == True
            assert self.jsonFileWritten.targetJsonRootType == "object"
            assert self.jsonFileWritten.targetJsonLength == 2

            checksum = self.jsonFileWritten.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileWritten.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileWritten()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileWritten(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileWritten(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileWritten(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileWritten, attrName, newValue)
            assert getattr(self.jsonFileWritten, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileWritten, attrName, badValue)

            assert getattr(self.jsonFileWritten, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileWritten, attrName)
            assert getattr(self.jsonFileWritten, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileWritten, f"_{attrName}", badValue)
            assert getattr(self.jsonFileWritten, f"check_{attrName}_conformity")() == False
            assert self.jsonFileWritten.check_attributes_conformity() == False
            assert self.jsonFileWritten.to_dict() == {}
            assert str(self.jsonFileWritten) == "class not conform"

            setattr(self.jsonFileWritten, f"_{attrName}", goodValue)
            assert self.jsonFileWritten.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileWritten.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileWritten.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileWritten(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileWritten
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileWritten.to_dict()
        checksum = self.jsonFileWritten.checksum

        assert self.jsonFileWritten.update("not_a_dict") == False
        assert self.jsonFileWritten.update({"unknownKey": 1}) == False
        assert self.jsonFileWritten.from_dict("not_a_dict") == False
        assert self.jsonFileWritten.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileWritten.checksum == checksum

        with mock.patch.object(FileWritten, "to_dict", return_value=False):
            assert self.jsonFileWritten.to_dict() == {}
        with mock.patch.object(FileWritten, "from_dict", return_value=False):
            assert self.jsonFileWritten.from_dict(data) == False
        with mock.patch.object(FileWritten, "check_attributes_conformity", return_value=False):
            assert self.jsonFileWritten.check_attributes_conformity() == False

        self.jsonFileWritten.lock()
        assert self.jsonFileWritten.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileWritten.from_dict(data) == False
