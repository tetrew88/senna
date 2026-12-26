"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileManipulationEvent import *

class Test_jsonFileManipulationEvent_u(unittest.TestCase):
    """
        testing class of the JsonFileManipulationEvent

            attribute:
                jsonFileManipulationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    destinationPath

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_destinationPath_conformity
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
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonFileManipulationEvent = JsonFileManipulationEvent(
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
            event="json file manipulation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileManipulationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileManipulationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileManipulationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileManipulationEvent, JsonFileManipulationEvent)
        assert isinstance(self.jsonFileManipulationEvent, FileOperationEvent)
        assert isinstance(self.jsonFileManipulationEvent, JsonFileEvent)
        assert isinstance(self.jsonFileManipulationEvent, ClassEvent)
        assert isinstance(self.jsonFileManipulationEvent, Event)
        assert isinstance(self.jsonFileManipulationEvent, MainClass)
        assert isinstance(self.jsonFileManipulationEvent, Exception)

        assert self.jsonFileManipulationEvent.id == 1
        assert self.jsonFileManipulationEvent.targetFilePath == "data/report.json"
        assert self.jsonFileManipulationEvent.fileAction == "move"
        assert self.jsonFileManipulationEvent.destinationPath == "data/archive/report.json"
        assert self.jsonFileManipulationEvent.targetFileSize == 100
        assert self.jsonFileManipulationEvent.targetFileName == "report.json"
        assert self.jsonFileManipulationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileManipulationEvent.targetId == 42
        assert self.jsonFileManipulationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileManipulationEvent.eventType == "jsonFileManipulationEvent"
        assert self.jsonFileManipulationEvent.event == "json file manipulation event"
        assert self.jsonFileManipulationEvent.classType == "JsonFileManipulationEvent"
        assert self.jsonFileManipulationEvent.className == "JsonFileManipulationEvent"
        assert self.jsonFileManipulationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileManipulationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.destinationPath == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileManipulationEvent"
        assert defaultEvt.event == "json file manipulation event"
        assert defaultEvt.classType == "JsonFileManipulationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileManipulationEvent):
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
            JsonFileManipulationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileManipulationEvent(fileAction=123)
        with self.assertRaises(TypeError):
            JsonFileManipulationEvent(destinationPath=123)
        with self.assertRaises(TypeError):
            JsonFileManipulationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileManipulationEvent.to_dict()
        createdEvent = JsonFileManipulationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileManipulationEvent)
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
            JsonFileManipulationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileManipulationEvent.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileManipulationEvent.to_json()
        createdEvent = JsonFileManipulationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileManipulationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileManipulationEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileManipulationEvent.to_bytes()
        createdEvent = JsonFileManipulationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileManipulationEvent)
        assert isinstance(createdEvent, FileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "move"
        assert createdEvent.destinationPath == "data/archive/report.json"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileManipulationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileManipulationEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_destinationPath(self):
        assert self.jsonFileManipulationEvent.destinationPath == "data/archive/report.json"

    def test_destinationPath_setter(self):
        self.jsonFileManipulationEvent.destinationPath = "updated"
        assert self.jsonFileManipulationEvent.destinationPath == "updated"

        self.jsonFileManipulationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileManipulationEvent.destinationPath = "blocked"
        self.jsonFileManipulationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileManipulationEvent.destinationPath = 123

    ###methods###
    """check methods"""
    def test_check_destinationPath_conformity(self):
        assert self.jsonFileManipulationEvent.check_destinationPath_conformity() == True
        with mock.patch.object(self.jsonFileManipulationEvent, "_destinationPath", new=123):
            assert self.jsonFileManipulationEvent.check_destinationPath_conformity() == False
            assert self.jsonFileManipulationEvent.check_attributes_conformity() == False
            assert self.jsonFileManipulationEvent.to_dict() == {}
            assert str(self.jsonFileManipulationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.jsonFileManipulationEvent.check_attributes_conformity() == True

        with patch.object(FileOperationEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileManipulationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "destinationPath": "updated_destinationPath",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonFileManipulationEvent.update(updateData) == True
        assert self.jsonFileManipulationEvent.id == 99
        assert self.jsonFileManipulationEvent.destinationPath == "updated_destinationPath"
        assert self.jsonFileManipulationEvent.targetId == 88

        assert self.jsonFileManipulationEvent.update(False) == False
        assert self.jsonFileManipulationEvent.update({"unknownOnly": 123}) == False

        self.jsonFileManipulationEvent._readOnly = True
        assert self.jsonFileManipulationEvent.update(updateData) == False
        self.jsonFileManipulationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileManipulationEvent.to_dict()
        assert data["destinationPath"] == "data/archive/report.json"
        assert "checksum" in data
        assert "checksum" not in self.jsonFileManipulationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.jsonFileManipulationEvent.to_dict()
        data["destinationPath"] = "loaded_destinationPath"
        assert self.jsonFileManipulationEvent.from_dict(data) == True
        assert self.jsonFileManipulationEvent.destinationPath == "loaded_destinationPath"

        assert self.jsonFileManipulationEvent.from_dict(False) == False
        assert self.jsonFileManipulationEvent.from_dict({"bad": "dict"}) == False

        self.jsonFileManipulationEvent._readOnly = True
        assert self.jsonFileManipulationEvent.from_dict(data) == False
        self.jsonFileManipulationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileManipulationEvent)
        assert "id: 1" in strOutput
        assert "destinationPath: data/archive/report.json" in strOutput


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

        for setTarget in (self.jsonFileManipulationEvent.set_target_from_file, self.jsonFileManipulationEvent.set_target_from_instance):
            self.jsonFileManipulationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileManipulationEvent.targetId == 55
            assert self.jsonFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileManipulationEvent.targetClassName == "CustomFile"
            assert self.jsonFileManipulationEvent.targetClassId == 12
            assert self.jsonFileManipulationEvent.targetClassCode == 0x120
            assert self.jsonFileManipulationEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileManipulationEvent.targetFileName == sourceFile.fileName
            assert self.jsonFileManipulationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonFileManipulationEvent.lock()
        assert self.jsonFileManipulationEvent.set_target_from_file(sourceFile) == False
        assert self.jsonFileManipulationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileManipulationEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileManipulationEvent.update({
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
        assert self.jsonFileManipulationEvent.targetFileSize == 88
        assert self.jsonFileManipulationEvent.targetFilePath == "data/updated.json"
        assert self.jsonFileManipulationEvent.targetFileName == "updated.json"
        assert self.jsonFileManipulationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileManipulationEvent.targetId == 43
        assert self.jsonFileManipulationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileManipulationEvent(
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
            event="json file manipulation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileManipulationEvent_identity",
            description="instance of json file manipulation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileManipulationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file manipulation event_identity",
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
                JsonFileManipulationEvent.__init_from_dict__(instance.to_dict()),
                JsonFileManipulationEvent.__init_from_json__(instance.to_json()),
                JsonFileManipulationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileManipulationEvent, FileEvent)
        assert isinstance(self.jsonFileManipulationEvent, FileOperationEvent)
        assert isinstance(self.jsonFileManipulationEvent, FileManipulationEvent)
        assert isinstance(self.jsonFileManipulationEvent, JsonFileEvent)
        assert isinstance(self.jsonFileManipulationEvent, JsonFileOperationEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileManipulationEvent.set_target_from_file, self.jsonFileManipulationEvent.set_target_from_instance):
            self.jsonFileManipulationEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileManipulationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileManipulationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileManipulationEvent.targetJsonIsValid == True
            assert self.jsonFileManipulationEvent.targetJsonRootType == "object"
            assert self.jsonFileManipulationEvent.targetJsonLength == 2

            checksum = self.jsonFileManipulationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileManipulationEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileManipulationEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileManipulationEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileManipulationEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileManipulationEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileManipulationEvent, attrName, newValue)
            assert getattr(self.jsonFileManipulationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileManipulationEvent, attrName, badValue)

            assert getattr(self.jsonFileManipulationEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileManipulationEvent, attrName)
            assert getattr(self.jsonFileManipulationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileManipulationEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonFileManipulationEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonFileManipulationEvent.check_attributes_conformity() == False
            assert self.jsonFileManipulationEvent.to_dict() == {}
            assert str(self.jsonFileManipulationEvent) == "class not conform"

            setattr(self.jsonFileManipulationEvent, f"_{attrName}", goodValue)
            assert self.jsonFileManipulationEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileManipulationEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileManipulationEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileManipulationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileManipulationEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileManipulationEvent.to_dict()
        checksum = self.jsonFileManipulationEvent.checksum

        assert self.jsonFileManipulationEvent.update("not_a_dict") == False
        assert self.jsonFileManipulationEvent.update({"unknownKey": 1}) == False
        assert self.jsonFileManipulationEvent.from_dict("not_a_dict") == False
        assert self.jsonFileManipulationEvent.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileManipulationEvent.checksum == checksum

        with mock.patch.object(FileManipulationEvent, "to_dict", return_value=False):
            assert self.jsonFileManipulationEvent.to_dict() == {}
        with mock.patch.object(FileManipulationEvent, "from_dict", return_value=False):
            assert self.jsonFileManipulationEvent.from_dict(data) == False
        with mock.patch.object(FileManipulationEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonFileManipulationEvent.check_attributes_conformity() == False

        self.jsonFileManipulationEvent.lock()
        assert self.jsonFileManipulationEvent.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileManipulationEvent.from_dict(data) == False
