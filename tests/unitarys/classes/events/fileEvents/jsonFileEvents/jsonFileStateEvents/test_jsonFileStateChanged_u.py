"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileStateChanged import *

class Test_jsonFileStateChanged_u(unittest.TestCase):
    """
        testing class of the JsonFileStateChanged

            attribute:
                jsonFileStateChanged: class to test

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
        self.jsonFileStateChanged = JsonFileStateChanged(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="jsonFileStateChanged",
            event="json file state changed",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileStateChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileStateChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateChangedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileStateChanged, JsonFileStateChanged)
        assert isinstance(self.jsonFileStateChanged, FileStateEvent)
        assert isinstance(self.jsonFileStateChanged, ClassStateEvent)
        assert isinstance(self.jsonFileStateChanged, JsonFileEvent)
        assert isinstance(self.jsonFileStateChanged, ClassEvent)
        assert isinstance(self.jsonFileStateChanged, Event)
        assert isinstance(self.jsonFileStateChanged, MainClass)
        assert isinstance(self.jsonFileStateChanged, Exception)

        assert self.jsonFileStateChanged.id == 1
        assert self.jsonFileStateChanged.stateName == "isActive"
        assert self.jsonFileStateChanged.oldState == "False"
        assert self.jsonFileStateChanged.newState == "True"
        assert self.jsonFileStateChanged.targetFilePath == "data/report.json"
        assert self.jsonFileStateChanged.targetFileName == "report.json"
        assert self.jsonFileStateChanged.targetFileSize == 100
        assert self.jsonFileStateChanged.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileStateChanged.targetId == 42
        assert self.jsonFileStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileStateChanged.targetClassName == "TestTargetFile"
        assert self.jsonFileStateChanged.targetClassId == 10
        assert self.jsonFileStateChanged.targetClassCode == 0x100
        assert self.jsonFileStateChanged.eventType == "jsonFileStateChanged"
        assert self.jsonFileStateChanged.event == "json file state changed"
        assert self.jsonFileStateChanged.classType == "JsonFileStateChanged"
        assert self.jsonFileStateChanged.className == "JsonFileStateChanged"
        assert self.jsonFileStateChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileStateChanged = JsonFileStateChanged(readOnly=False)
        assert defaultFileStateChanged.id == 0
        assert defaultFileStateChanged.stateName == ""
        assert defaultFileStateChanged.oldState == ""
        assert defaultFileStateChanged.newState == ""
        assert defaultFileStateChanged.targetId == 0
        assert defaultFileStateChanged.targetClassUuid == ""
        assert defaultFileStateChanged.eventType == "jsonFileStateEvent"
        assert defaultFileStateChanged.event == "json file state changed"
        assert defaultFileStateChanged.classType == "JsonFileStateChanged"
        assert defaultFileStateChanged.className == "JsonFileStateChanged"
        assert defaultFileStateChanged.isConform == True

        with self.assertRaises(JsonFileStateChanged):
            raise defaultFileStateChanged
        with self.assertRaises(FileStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(JsonFileEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultFileStateChanged
        with self.assertRaises(Event):
            raise defaultFileStateChanged

        with self.assertRaises(TypeError):
            JsonFileStateChanged(stateName=123)
        with self.assertRaises(TypeError):
            JsonFileStateChanged(oldState=123)
        with self.assertRaises(TypeError):
            JsonFileStateChanged(newState=123)
        with self.assertRaises(TypeError):
            JsonFileStateChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileStateChanged.to_dict()
        createdEvent = JsonFileStateChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "jsonFileStateChanged"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileStateChanged.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileStateChanged.to_json()
        createdEvent = JsonFileStateChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonFileStateChanged.id
        assert createdEvent.stateName == self.jsonFileStateChanged.stateName
        assert createdEvent.oldState == self.jsonFileStateChanged.oldState
        assert createdEvent.newState == self.jsonFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileStateChanged.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileStateChanged.to_bytes()
        createdEvent = JsonFileStateChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonFileStateChanged.id
        assert createdEvent.stateName == self.jsonFileStateChanged.stateName
        assert createdEvent.oldState == self.jsonFileStateChanged.oldState
        assert createdEvent.newState == self.jsonFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileStateChanged.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileStateChanged.set_target_from_file, self.jsonFileStateChanged.set_target_from_instance):
            self.jsonFileStateChanged.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileStateChanged.targetId == 55
            assert self.jsonFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.jsonFileStateChanged.targetClassName == "CustomFile"
            assert self.jsonFileStateChanged.targetClassId == 12
            assert self.jsonFileStateChanged.targetClassCode == 0x120
            assert self.jsonFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.jsonFileStateChanged.targetFileName == sourceFile.fileName
            assert self.jsonFileStateChanged.targetFileSize == sourceFile.fileSize
            assert self.jsonFileStateChanged.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileStateChanged.targetId == 55
            assert self.jsonFileStateChanged.targetFileSize == sourceFile.fileSize

        self.jsonFileStateChanged.lock()
        assert self.jsonFileStateChanged.set_target_from_file(sourceFile) == False
        assert self.jsonFileStateChanged.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileStateChanged.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileStateChanged.update({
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
        assert self.jsonFileStateChanged.targetFilePath == "data/updated.json"
        assert self.jsonFileStateChanged.targetFileName == "updated.json"
        assert self.jsonFileStateChanged.targetFileSize == 88
        assert self.jsonFileStateChanged.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileStateChanged.targetId == 43
        assert self.jsonFileStateChanged.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileStateChanged(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            eventType="fileStateEvent_identity",
            event="json file state changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateChanged_identity",
            description="instance of json file state changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file state changed event_identity",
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
                JsonFileStateChanged.__init_from_dict__(instance.to_dict()),
                JsonFileStateChanged.__init_from_json__(instance.to_json()),
                JsonFileStateChanged.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileStateChanged, FileEvent)
        assert isinstance(self.jsonFileStateChanged, FileStateEvent)
        assert isinstance(self.jsonFileStateChanged, FileStateChanged)
        assert isinstance(self.jsonFileStateChanged, JsonFileEvent)
        assert isinstance(self.jsonFileStateChanged, JsonFileStateEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileStateChanged.set_target_from_file, self.jsonFileStateChanged.set_target_from_instance):
            self.jsonFileStateChanged.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.jsonFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.jsonFileStateChanged.targetJsonIsValid == True
            assert self.jsonFileStateChanged.targetJsonRootType == "object"
            assert self.jsonFileStateChanged.targetJsonLength == 2

            checksum = self.jsonFileStateChanged.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileStateChanged.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileStateChanged()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileStateChanged(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileStateChanged(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileStateChanged(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileStateChanged, attrName, newValue)
            assert getattr(self.jsonFileStateChanged, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileStateChanged, attrName, badValue)

            assert getattr(self.jsonFileStateChanged, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileStateChanged, attrName)
            assert getattr(self.jsonFileStateChanged, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileStateChanged, f"_{attrName}", badValue)
            assert getattr(self.jsonFileStateChanged, f"check_{attrName}_conformity")() == False
            assert self.jsonFileStateChanged.check_attributes_conformity() == False
            assert self.jsonFileStateChanged.to_dict() == {}
            assert str(self.jsonFileStateChanged) == "class not conform"

            setattr(self.jsonFileStateChanged, f"_{attrName}", goodValue)
            assert self.jsonFileStateChanged.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileStateChanged.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileStateChanged.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileStateChanged
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileStateChanged.to_dict()
        checksum = self.jsonFileStateChanged.checksum

        assert self.jsonFileStateChanged.update("not_a_dict") == False
        assert self.jsonFileStateChanged.update({"unknownKey": 1}) == False
        assert self.jsonFileStateChanged.from_dict("not_a_dict") == False
        assert self.jsonFileStateChanged.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileStateChanged.checksum == checksum

        with mock.patch.object(FileStateChanged, "to_dict", return_value=False):
            assert self.jsonFileStateChanged.to_dict() == {}
        with mock.patch.object(FileStateChanged, "from_dict", return_value=False):
            assert self.jsonFileStateChanged.from_dict(data) == False
        with mock.patch.object(FileStateChanged, "check_attributes_conformity", return_value=False):
            assert self.jsonFileStateChanged.check_attributes_conformity() == False

        self.jsonFileStateChanged.lock()
        assert self.jsonFileStateChanged.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileStateChanged.from_dict(data) == False
