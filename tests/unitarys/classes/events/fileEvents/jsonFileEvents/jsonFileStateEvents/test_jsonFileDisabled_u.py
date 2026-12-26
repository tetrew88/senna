"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileDisabled import *

class Test_jsonFileDisabled_u(unittest.TestCase):
    """
        testing class of the JsonFileDisabled

            attribute:
                jsonFileDisabled: class to test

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
        self.jsonFileDisabled = JsonFileDisabled(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            eventType="jsonFileDisabled",
            event="json file disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileDisabled",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileDisabled",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDisabledTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileDisabled, JsonFileDisabled)
        assert isinstance(self.jsonFileDisabled, FileStateChanged)
        assert isinstance(self.jsonFileDisabled, FileStateEvent)
        assert isinstance(self.jsonFileDisabled, ClassStateEvent)
        assert isinstance(self.jsonFileDisabled, JsonFileEvent)
        assert isinstance(self.jsonFileDisabled, ClassEvent)
        assert isinstance(self.jsonFileDisabled, Event)
        assert isinstance(self.jsonFileDisabled, MainClass)
        assert isinstance(self.jsonFileDisabled, Exception)

        assert self.jsonFileDisabled.id == 1
        assert self.jsonFileDisabled.stateName == "isActive"
        assert self.jsonFileDisabled.oldState == "True"
        assert self.jsonFileDisabled.newState == "False"
        assert self.jsonFileDisabled.targetFilePath == "data/report.json"
        assert self.jsonFileDisabled.targetFileName == "report.json"
        assert self.jsonFileDisabled.targetFileSize == 100
        assert self.jsonFileDisabled.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileDisabled.targetId == 42
        assert self.jsonFileDisabled.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileDisabled.targetClassName == "TestTargetFile"
        assert self.jsonFileDisabled.targetClassId == 10
        assert self.jsonFileDisabled.targetClassCode == 0x100
        assert self.jsonFileDisabled.eventType == "jsonFileDisabled"
        assert self.jsonFileDisabled.event == "json file disabled"
        assert self.jsonFileDisabled.classType == "JsonFileDisabled"
        assert self.jsonFileDisabled.className == "JsonFileDisabled"
        assert self.jsonFileDisabled.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileDisabled = JsonFileDisabled(readOnly=False)
        assert defaultFileDisabled.id == 0
        assert defaultFileDisabled.stateName == "isActive"
        assert defaultFileDisabled.oldState == "True"
        assert defaultFileDisabled.newState == "False"
        assert defaultFileDisabled.targetId == 0
        assert defaultFileDisabled.targetClassUuid == ""
        assert defaultFileDisabled.eventType == "jsonFileStateEvent"
        assert defaultFileDisabled.event == "json file disabled"
        assert defaultFileDisabled.classType == "JsonFileDisabled"
        assert defaultFileDisabled.className == "JsonFileDisabled"
        assert defaultFileDisabled.isConform == True

        with self.assertRaises(JsonFileDisabled):
            raise defaultFileDisabled
        with self.assertRaises(FileStateChanged):
            raise defaultFileDisabled
        with self.assertRaises(FileStateEvent):
            raise defaultFileDisabled
        with self.assertRaises(ClassStateEvent):
            raise defaultFileDisabled
        with self.assertRaises(JsonFileEvent):
            raise defaultFileDisabled
        with self.assertRaises(ClassEvent):
            raise defaultFileDisabled
        with self.assertRaises(Event):
            raise defaultFileDisabled

        with self.assertRaises(TypeError):
            JsonFileDisabled(stateName=123)
        with self.assertRaises(TypeError):
            JsonFileDisabled(oldState=123)
        with self.assertRaises(TypeError):
            JsonFileDisabled(newState=123)
        with self.assertRaises(TypeError):
            JsonFileDisabled(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileDisabled.to_dict()
        createdEvent = JsonFileDisabled.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileDisabled)
        assert isinstance(createdEvent, FileStateChanged)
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
        assert createdEvent.eventType == "jsonFileDisabled"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDisabled.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileDisabled.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileDisabled.to_json()
        createdEvent = JsonFileDisabled.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileDisabled)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonFileDisabled.id
        assert createdEvent.stateName == self.jsonFileDisabled.stateName
        assert createdEvent.oldState == self.jsonFileDisabled.oldState
        assert createdEvent.newState == self.jsonFileDisabled.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDisabled.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileDisabled.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileDisabled.to_bytes()
        createdEvent = JsonFileDisabled.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileDisabled)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonFileDisabled.id
        assert createdEvent.stateName == self.jsonFileDisabled.stateName
        assert createdEvent.oldState == self.jsonFileDisabled.oldState
        assert createdEvent.newState == self.jsonFileDisabled.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileDisabled.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileDisabled.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileDisabled.set_target_from_file, self.jsonFileDisabled.set_target_from_instance):
            self.jsonFileDisabled.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileDisabled.targetId == 55
            assert self.jsonFileDisabled.targetClassUuid == sourceFile.uuid
            assert self.jsonFileDisabled.targetClassName == "CustomFile"
            assert self.jsonFileDisabled.targetClassId == 12
            assert self.jsonFileDisabled.targetClassCode == 0x120
            assert self.jsonFileDisabled.targetFilePath == sourceFile.filePath
            assert self.jsonFileDisabled.targetFileName == sourceFile.fileName
            assert self.jsonFileDisabled.targetFileSize == sourceFile.fileSize
            assert self.jsonFileDisabled.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileDisabled.targetId == 55
            assert self.jsonFileDisabled.targetFileSize == sourceFile.fileSize

        self.jsonFileDisabled.lock()
        assert self.jsonFileDisabled.set_target_from_file(sourceFile) == False
        assert self.jsonFileDisabled.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileDisabled.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileDisabled(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileDisabled.update({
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
        assert self.jsonFileDisabled.targetFilePath == "data/updated.json"
        assert self.jsonFileDisabled.targetFileName == "updated.json"
        assert self.jsonFileDisabled.targetFileSize == 88
        assert self.jsonFileDisabled.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileDisabled.targetId == 43
        assert self.jsonFileDisabled.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileDisabled(
            stateName="isActive_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="json file disabled_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDisabled_identity",
            description="instance of json file disabled event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDisabled_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file disabled event_identity",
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
                JsonFileDisabled.__init_from_dict__(instance.to_dict()),
                JsonFileDisabled.__init_from_json__(instance.to_json()),
                JsonFileDisabled.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileDisabled, FileEvent)
        assert isinstance(self.jsonFileDisabled, FileStateEvent)
        assert isinstance(self.jsonFileDisabled, FileStateChanged)
        assert isinstance(self.jsonFileDisabled, FileDisabled)
        assert isinstance(self.jsonFileDisabled, JsonFileEvent)
        assert isinstance(self.jsonFileDisabled, JsonFileStateEvent)
        assert isinstance(self.jsonFileDisabled, JsonFileStateChanged)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileDisabled.set_target_from_file, self.jsonFileDisabled.set_target_from_instance):
            self.jsonFileDisabled.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileDisabled.targetClassUuid == sourceFile.uuid
            assert self.jsonFileDisabled.targetFilePath == sourceFile.filePath
            assert self.jsonFileDisabled.targetJsonIsValid == True
            assert self.jsonFileDisabled.targetJsonRootType == "object"
            assert self.jsonFileDisabled.targetJsonLength == 2

            checksum = self.jsonFileDisabled.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileDisabled.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileDisabled()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileDisabled(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileDisabled(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileDisabled(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileDisabled, attrName, newValue)
            assert getattr(self.jsonFileDisabled, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileDisabled, attrName, badValue)

            assert getattr(self.jsonFileDisabled, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileDisabled, attrName)
            assert getattr(self.jsonFileDisabled, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileDisabled, f"_{attrName}", badValue)
            assert getattr(self.jsonFileDisabled, f"check_{attrName}_conformity")() == False
            assert self.jsonFileDisabled.check_attributes_conformity() == False
            assert self.jsonFileDisabled.to_dict() == {}
            assert str(self.jsonFileDisabled) == "class not conform"

            setattr(self.jsonFileDisabled, f"_{attrName}", goodValue)
            assert self.jsonFileDisabled.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileDisabled.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileDisabled.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileDisabled(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileDisabled
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileDisabled.to_dict()
        checksum = self.jsonFileDisabled.checksum

        assert self.jsonFileDisabled.update("not_a_dict") == False
        assert self.jsonFileDisabled.update({"unknownKey": 1}) == False
        assert self.jsonFileDisabled.from_dict("not_a_dict") == False
        assert self.jsonFileDisabled.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileDisabled.checksum == checksum

        with mock.patch.object(FileDisabled, "to_dict", return_value=False):
            assert self.jsonFileDisabled.to_dict() == {}
        with mock.patch.object(FileDisabled, "from_dict", return_value=False):
            assert self.jsonFileDisabled.from_dict(data) == False
        with mock.patch.object(FileDisabled, "check_attributes_conformity", return_value=False):
            assert self.jsonFileDisabled.check_attributes_conformity() == False

        self.jsonFileDisabled.lock()
        assert self.jsonFileDisabled.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileDisabled.from_dict(data) == False
