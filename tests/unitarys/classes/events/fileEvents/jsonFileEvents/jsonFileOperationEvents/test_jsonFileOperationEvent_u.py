"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileOperationEvent import *

class Test_jsonFileOperationEvent_u(unittest.TestCase):
    """
        testing class of the JsonFileOperationEvent

            attribute:
                jsonFileOperationEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    targetFilePath
                    fileAction

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_targetFilePath_conformity
                        check_fileAction_conformity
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
        self.jsonFileOperationEvent = JsonFileOperationEvent(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/report.json",
            fileAction="read",
            targetFileSize=100,
            targetFileName="report.json",
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonFileOperationEvent",
            event="json file operation event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileOperationEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileOperationEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileOperationEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileOperationEvent, JsonFileOperationEvent)
        assert isinstance(self.jsonFileOperationEvent, JsonFileEvent)
        assert isinstance(self.jsonFileOperationEvent, ClassEvent)
        assert isinstance(self.jsonFileOperationEvent, Event)
        assert isinstance(self.jsonFileOperationEvent, MainClass)
        assert isinstance(self.jsonFileOperationEvent, Exception)

        assert self.jsonFileOperationEvent.id == 1
        assert self.jsonFileOperationEvent.targetFilePath == "data/report.json"
        assert self.jsonFileOperationEvent.fileAction == "read"
        assert self.jsonFileOperationEvent.targetFileSize == 100
        assert self.jsonFileOperationEvent.targetFileName == "report.json"
        assert self.jsonFileOperationEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileOperationEvent.targetId == 42
        assert self.jsonFileOperationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileOperationEvent.eventType == "jsonFileOperationEvent"
        assert self.jsonFileOperationEvent.event == "json file operation event"
        assert self.jsonFileOperationEvent.classType == "JsonFileOperationEvent"
        assert self.jsonFileOperationEvent.className == "JsonFileOperationEvent"
        assert self.jsonFileOperationEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileOperationEvent(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.fileAction == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileOperationEvent"
        assert defaultEvt.event == "json file operation event"
        assert defaultEvt.classType == "JsonFileOperationEvent"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileOperationEvent):
            raise defaultEvt
        with self.assertRaises(JsonFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonFileOperationEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileOperationEvent(fileAction=123)
        with self.assertRaises(TypeError):
            JsonFileOperationEvent(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileOperationEvent.to_dict()
        createdEvent = JsonFileOperationEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "read"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileOperationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileOperationEvent.__init_from_dict__({"targetFilePath": "data/report.json"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileOperationEvent.to_json()
        createdEvent = JsonFileOperationEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileOperationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileOperationEvent.__init_from_json__(json.dumps({"targetFilePath": "data/report.json"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileOperationEvent.to_bytes()
        createdEvent = JsonFileOperationEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileOperationEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.targetFilePath == "data/report.json"
        assert createdEvent.fileAction == "read"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileOperationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileOperationEvent.__init_from_bytes__(json.dumps({"targetFilePath": "data/report.json"}).encode(BYTES_ENCODING))


    ###properties###
    def test_targetFilePath(self):
        assert self.jsonFileOperationEvent.targetFilePath == "data/report.json"

    def test_targetFilePath_setter(self):
        self.jsonFileOperationEvent.targetFilePath = "updated"
        assert self.jsonFileOperationEvent.targetFilePath == "updated"

        self.jsonFileOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileOperationEvent.targetFilePath = "blocked"
        self.jsonFileOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileOperationEvent.targetFilePath = 123

    def test_fileAction(self):
        assert self.jsonFileOperationEvent.fileAction == "read"

    def test_fileAction_setter(self):
        self.jsonFileOperationEvent.fileAction = "updated"
        assert self.jsonFileOperationEvent.fileAction == "updated"

        self.jsonFileOperationEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileOperationEvent.fileAction = "blocked"
        self.jsonFileOperationEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileOperationEvent.fileAction = 123

    ###methods###
    """check methods"""
    def test_check_targetFilePath_conformity(self):
        assert self.jsonFileOperationEvent.check_targetFilePath_conformity() == True
        with mock.patch.object(self.jsonFileOperationEvent, "_targetFilePath", new=123):
            assert self.jsonFileOperationEvent.check_targetFilePath_conformity() == False
            assert self.jsonFileOperationEvent.check_attributes_conformity() == False
            assert self.jsonFileOperationEvent.to_dict() == {}
            assert str(self.jsonFileOperationEvent) == "class not conform"

    def test_check_fileAction_conformity(self):
        assert self.jsonFileOperationEvent.check_fileAction_conformity() == True
        with mock.patch.object(self.jsonFileOperationEvent, "_fileAction", new=123):
            assert self.jsonFileOperationEvent.check_fileAction_conformity() == False
            assert self.jsonFileOperationEvent.check_attributes_conformity() == False
            assert self.jsonFileOperationEvent.to_dict() == {}
            assert str(self.jsonFileOperationEvent) == "class not conform"

    def test_check_attributes_conformity(self):
        assert self.jsonFileOperationEvent.check_attributes_conformity() == True

        with patch.object(FileEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileOperationEvent.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetFilePath": "updated_path",
            "fileAction": "updated_fileAction",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonFileOperationEvent.update(updateData) == True
        assert self.jsonFileOperationEvent.id == 99
        assert self.jsonFileOperationEvent.targetFilePath == "updated_path"
        assert self.jsonFileOperationEvent.fileAction == "updated_fileAction"
        assert self.jsonFileOperationEvent.targetId == 88

        assert self.jsonFileOperationEvent.update(False) == False
        assert self.jsonFileOperationEvent.update({"unknownOnly": 123}) == False

        self.jsonFileOperationEvent._readOnly = True
        assert self.jsonFileOperationEvent.update(updateData) == False
        self.jsonFileOperationEvent._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileOperationEvent.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["fileAction"] == "read"
        assert "checksum" in data
        assert "checksum" not in self.jsonFileOperationEvent.to_dict(excludeChecksum=True)

    def test_from_dict(self):
        data = self.jsonFileOperationEvent.to_dict()
        data["targetFilePath"] = "loaded_path"
        data["fileAction"] = "loaded_fileAction"
        assert self.jsonFileOperationEvent.from_dict(data) == True
        assert self.jsonFileOperationEvent.targetFilePath == "loaded_path"
        assert self.jsonFileOperationEvent.fileAction == "loaded_fileAction"

        assert self.jsonFileOperationEvent.from_dict(False) == False
        assert self.jsonFileOperationEvent.from_dict({"bad": "dict"}) == False

        self.jsonFileOperationEvent._readOnly = True
        assert self.jsonFileOperationEvent.from_dict(data) == False
        self.jsonFileOperationEvent._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileOperationEvent)
        assert "id: 1" in strOutput
        assert "targetFilePath: data/report.json" in strOutput
        assert "fileAction: read" in strOutput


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

        for setTarget in (self.jsonFileOperationEvent.set_target_from_file, self.jsonFileOperationEvent.set_target_from_instance):
            self.jsonFileOperationEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileOperationEvent.targetId == 55
            assert self.jsonFileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileOperationEvent.targetClassName == "CustomFile"
            assert self.jsonFileOperationEvent.targetClassId == 12
            assert self.jsonFileOperationEvent.targetClassCode == 0x120
            assert self.jsonFileOperationEvent.targetFileSize == sourceFile.fileSize
            assert self.jsonFileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileOperationEvent.targetFileName == sourceFile.fileName
            assert self.jsonFileOperationEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget(FileTool(id=9)) == False
            assert setTarget("not_a_file") == False

        self.jsonFileOperationEvent.lock()
        assert self.jsonFileOperationEvent.set_target_from_file(sourceFile) == False
        assert self.jsonFileOperationEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileOperationEvent.to_dict()
        assert data["targetFileSize"] == 100
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileOperationEvent.update({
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
        assert self.jsonFileOperationEvent.targetFileSize == 88
        assert self.jsonFileOperationEvent.targetFilePath == "data/updated.json"
        assert self.jsonFileOperationEvent.targetFileName == "updated.json"
        assert self.jsonFileOperationEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileOperationEvent.targetId == 43
        assert self.jsonFileOperationEvent.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileOperationEvent(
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
            eventType="fileOperationEvent_identity",
            event="json file operation event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileOperationEvent_identity",
            description="instance of json file operation event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileOperationEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file operation event_identity",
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
                JsonFileOperationEvent.__init_from_dict__(instance.to_dict()),
                JsonFileOperationEvent.__init_from_json__(instance.to_json()),
                JsonFileOperationEvent.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileOperationEvent, FileEvent)
        assert isinstance(self.jsonFileOperationEvent, FileOperationEvent)
        assert isinstance(self.jsonFileOperationEvent, JsonFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileOperationEvent.set_target_from_file, self.jsonFileOperationEvent.set_target_from_instance):
            self.jsonFileOperationEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileOperationEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileOperationEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileOperationEvent.targetJsonIsValid == True
            assert self.jsonFileOperationEvent.targetJsonRootType == "object"
            assert self.jsonFileOperationEvent.targetJsonLength == 2

            checksum = self.jsonFileOperationEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileOperationEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileOperationEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileOperationEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileOperationEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileOperationEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileOperationEvent, attrName, newValue)
            assert getattr(self.jsonFileOperationEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileOperationEvent, attrName, badValue)

            assert getattr(self.jsonFileOperationEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileOperationEvent, attrName)
            assert getattr(self.jsonFileOperationEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileOperationEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonFileOperationEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonFileOperationEvent.check_attributes_conformity() == False
            assert self.jsonFileOperationEvent.to_dict() == {}
            assert str(self.jsonFileOperationEvent) == "class not conform"

            setattr(self.jsonFileOperationEvent, f"_{attrName}", goodValue)
            assert self.jsonFileOperationEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileOperationEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileOperationEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileOperationEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileOperationEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileOperationEvent.to_dict()
        checksum = self.jsonFileOperationEvent.checksum

        assert self.jsonFileOperationEvent.update("not_a_dict") == False
        assert self.jsonFileOperationEvent.update({"unknownKey": 1}) == False
        assert self.jsonFileOperationEvent.from_dict("not_a_dict") == False
        assert self.jsonFileOperationEvent.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileOperationEvent.checksum == checksum

        with mock.patch.object(FileOperationEvent, "to_dict", return_value=False):
            assert self.jsonFileOperationEvent.to_dict() == {}
        with mock.patch.object(FileOperationEvent, "from_dict", return_value=False):
            assert self.jsonFileOperationEvent.from_dict(data) == False
        with mock.patch.object(FileOperationEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonFileOperationEvent.check_attributes_conformity() == False

        self.jsonFileOperationEvent.lock()
        assert self.jsonFileOperationEvent.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileOperationEvent.from_dict(data) == False
