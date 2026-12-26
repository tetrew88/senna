"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileWriteEvents.jsonFileAppended import *

class Test_jsonFileAppended_u(unittest.TestCase):
    """
        testing class of the JsonFileAppended

            attribute:
                jsonFileAppended: class to test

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
        self.jsonFileAppended = JsonFileAppended(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            fileAction="append",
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
            event="json file appended",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileAppended",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileAppended",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileAppendedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileAppended, JsonFileAppended)
        assert isinstance(self.jsonFileAppended, FileWriteEvent)
        assert isinstance(self.jsonFileAppended, FileOperationEvent)
        assert isinstance(self.jsonFileAppended, JsonFileEvent)
        assert isinstance(self.jsonFileAppended, ClassEvent)
        assert isinstance(self.jsonFileAppended, Event)
        assert isinstance(self.jsonFileAppended, MainClass)
        assert isinstance(self.jsonFileAppended, Exception)

        assert self.jsonFileAppended.id == 1
        assert self.jsonFileAppended.targetFilePath == "data/report.json"
        assert self.jsonFileAppended.fileAction == "append"
        assert self.jsonFileAppended.targetFileSize == 100
        assert self.jsonFileAppended.targetFileName == "report.json"
        assert self.jsonFileAppended.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileAppended.targetId == 42
        assert self.jsonFileAppended.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileAppended.eventType == "jsonFileWriteEvent"
        assert self.jsonFileAppended.event == "json file appended"
        assert self.jsonFileAppended.classType == "JsonFileAppended"
        assert self.jsonFileAppended.className == "JsonFileAppended"
        assert self.jsonFileAppended.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileAppended(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == "append"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileWriteEvent"
        assert defaultEvt.event == "json file appended"
        assert defaultEvt.classType == "JsonFileAppended"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileAppended):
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
            JsonFileAppended(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileAppended(fileAction=123)
        with self.assertRaises(TypeError):
            JsonFileAppended(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileAppended.to_dict()
        createdEvent = JsonFileAppended.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "append"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileAppended.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileAppended.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileAppended.to_json()
        createdEvent = JsonFileAppended.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "append"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileAppended.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileAppended.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileAppended.to_bytes()
        createdEvent = JsonFileAppended.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileAppended)
        assert isinstance(createdEvent, FileWriteEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "append"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileAppended.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileAppended.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileAppended.set_target_from_file, self.jsonFileAppended.set_target_from_instance):
            self.jsonFileAppended.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileAppended.targetId == 55
            assert self.jsonFileAppended.targetClassUuid == sourceFile.uuid
            assert self.jsonFileAppended.targetClassName == "CustomFile"
            assert self.jsonFileAppended.targetClassId == 12
            assert self.jsonFileAppended.targetClassCode == 0x120
            assert self.jsonFileAppended.targetFileSize == sourceFile.fileSize
            assert self.jsonFileAppended.targetFilePath == sourceFile.filePath
            assert self.jsonFileAppended.targetFileName == sourceFile.fileName
            assert self.jsonFileAppended.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonFileAppended.lock()
        assert self.jsonFileAppended.set_target_from_file(sourceFile) == False
        assert self.jsonFileAppended.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileAppended.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileAppended.update({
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
        assert self.jsonFileAppended.targetFileSize == 88
        assert self.jsonFileAppended.targetFilePath == "data/updated.json"
        assert self.jsonFileAppended.targetFileName == "updated.json"
        assert self.jsonFileAppended.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileAppended.targetId == 43
        assert self.jsonFileAppended.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileAppended(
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
            event="json file appended_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileAppended_identity",
            description="instance of json file appended event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileAppended_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file appended event_identity",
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
                JsonFileAppended.__init_from_dict__(instance.to_dict()),
                JsonFileAppended.__init_from_json__(instance.to_json()),
                JsonFileAppended.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileAppended, FileEvent)
        assert isinstance(self.jsonFileAppended, FileOperationEvent)
        assert isinstance(self.jsonFileAppended, FileWriteEvent)
        assert isinstance(self.jsonFileAppended, FileAppended)
        assert isinstance(self.jsonFileAppended, JsonFileEvent)
        assert isinstance(self.jsonFileAppended, JsonFileOperationEvent)
        assert isinstance(self.jsonFileAppended, JsonFileWriteEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileAppended.set_target_from_file, self.jsonFileAppended.set_target_from_instance):
            self.jsonFileAppended.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileAppended.targetClassUuid == sourceFile.uuid
            assert self.jsonFileAppended.targetFilePath == sourceFile.filePath
            assert self.jsonFileAppended.targetJsonIsValid == True
            assert self.jsonFileAppended.targetJsonRootType == "object"
            assert self.jsonFileAppended.targetJsonLength == 2

            checksum = self.jsonFileAppended.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileAppended.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileAppended()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileAppended(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileAppended(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileAppended(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileAppended, attrName, newValue)
            assert getattr(self.jsonFileAppended, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileAppended, attrName, badValue)

            assert getattr(self.jsonFileAppended, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileAppended, attrName)
            assert getattr(self.jsonFileAppended, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileAppended, f"_{attrName}", badValue)
            assert getattr(self.jsonFileAppended, f"check_{attrName}_conformity")() == False
            assert self.jsonFileAppended.check_attributes_conformity() == False
            assert self.jsonFileAppended.to_dict() == {}
            assert str(self.jsonFileAppended) == "class not conform"

            setattr(self.jsonFileAppended, f"_{attrName}", goodValue)
            assert self.jsonFileAppended.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileAppended.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileAppended.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileAppended(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileAppended
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileAppended.to_dict()
        checksum = self.jsonFileAppended.checksum

        assert self.jsonFileAppended.update("not_a_dict") == False
        assert self.jsonFileAppended.update({"unknownKey": 1}) == False
        assert self.jsonFileAppended.from_dict("not_a_dict") == False
        assert self.jsonFileAppended.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileAppended.checksum == checksum

        with mock.patch.object(FileAppended, "to_dict", return_value=False):
            assert self.jsonFileAppended.to_dict() == {}
        with mock.patch.object(FileAppended, "from_dict", return_value=False):
            assert self.jsonFileAppended.from_dict(data) == False
        with mock.patch.object(FileAppended, "check_attributes_conformity", return_value=False):
            assert self.jsonFileAppended.check_attributes_conformity() == False

        self.jsonFileAppended.lock()
        assert self.jsonFileAppended.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileAppended.from_dict(data) == False
