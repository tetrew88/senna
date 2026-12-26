"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileActivated import *

class Test_jsonFileActivated_u(unittest.TestCase):
    """
        testing class of the JsonFileActivated

            attribute:
                jsonFileActivated: class to test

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
        self.jsonFileActivated = JsonFileActivated(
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
            eventType="jsonFileActivated",
            event="json file activated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileActivated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileActivated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileActivatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileActivated, JsonFileActivated)
        assert isinstance(self.jsonFileActivated, FileStateChanged)
        assert isinstance(self.jsonFileActivated, FileStateEvent)
        assert isinstance(self.jsonFileActivated, ClassStateEvent)
        assert isinstance(self.jsonFileActivated, JsonFileEvent)
        assert isinstance(self.jsonFileActivated, ClassEvent)
        assert isinstance(self.jsonFileActivated, Event)
        assert isinstance(self.jsonFileActivated, MainClass)
        assert isinstance(self.jsonFileActivated, Exception)

        assert self.jsonFileActivated.id == 1
        assert self.jsonFileActivated.stateName == "isActive"
        assert self.jsonFileActivated.oldState == "False"
        assert self.jsonFileActivated.newState == "True"
        assert self.jsonFileActivated.targetFilePath == "data/report.json"
        assert self.jsonFileActivated.targetFileName == "report.json"
        assert self.jsonFileActivated.targetFileSize == 100
        assert self.jsonFileActivated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileActivated.targetId == 42
        assert self.jsonFileActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileActivated.targetClassName == "TestTargetFile"
        assert self.jsonFileActivated.targetClassId == 10
        assert self.jsonFileActivated.targetClassCode == 0x100
        assert self.jsonFileActivated.eventType == "jsonFileActivated"
        assert self.jsonFileActivated.event == "json file activated"
        assert self.jsonFileActivated.classType == "JsonFileActivated"
        assert self.jsonFileActivated.className == "JsonFileActivated"
        assert self.jsonFileActivated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileActivated = JsonFileActivated(readOnly=False)
        assert defaultFileActivated.id == 0
        assert defaultFileActivated.stateName == "isActive"
        assert defaultFileActivated.oldState == "False"
        assert defaultFileActivated.newState == "True"
        assert defaultFileActivated.targetId == 0
        assert defaultFileActivated.targetClassUuid == ""
        assert defaultFileActivated.eventType == "jsonFileStateEvent"
        assert defaultFileActivated.event == "json file activated"
        assert defaultFileActivated.classType == "JsonFileActivated"
        assert defaultFileActivated.className == "JsonFileActivated"
        assert defaultFileActivated.isConform == True

        with self.assertRaises(JsonFileActivated):
            raise defaultFileActivated
        with self.assertRaises(FileStateChanged):
            raise defaultFileActivated
        with self.assertRaises(FileStateEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultFileActivated
        with self.assertRaises(JsonFileEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassEvent):
            raise defaultFileActivated
        with self.assertRaises(Event):
            raise defaultFileActivated

        with self.assertRaises(TypeError):
            JsonFileActivated(stateName=123)
        with self.assertRaises(TypeError):
            JsonFileActivated(oldState=123)
        with self.assertRaises(TypeError):
            JsonFileActivated(newState=123)
        with self.assertRaises(TypeError):
            JsonFileActivated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileActivated.to_dict()
        createdEvent = JsonFileActivated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileActivated)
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
        assert createdEvent.eventType == "jsonFileActivated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileActivated.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileActivated.to_json()
        createdEvent = JsonFileActivated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonFileActivated.id
        assert createdEvent.stateName == self.jsonFileActivated.stateName
        assert createdEvent.oldState == self.jsonFileActivated.oldState
        assert createdEvent.newState == self.jsonFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileActivated.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileActivated.to_bytes()
        createdEvent = JsonFileActivated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonFileActivated.id
        assert createdEvent.stateName == self.jsonFileActivated.stateName
        assert createdEvent.oldState == self.jsonFileActivated.oldState
        assert createdEvent.newState == self.jsonFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileActivated.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileActivated.set_target_from_file, self.jsonFileActivated.set_target_from_instance):
            self.jsonFileActivated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileActivated.targetId == 55
            assert self.jsonFileActivated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileActivated.targetClassName == "CustomFile"
            assert self.jsonFileActivated.targetClassId == 12
            assert self.jsonFileActivated.targetClassCode == 0x120
            assert self.jsonFileActivated.targetFilePath == sourceFile.filePath
            assert self.jsonFileActivated.targetFileName == sourceFile.fileName
            assert self.jsonFileActivated.targetFileSize == sourceFile.fileSize
            assert self.jsonFileActivated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileActivated.targetId == 55
            assert self.jsonFileActivated.targetFileSize == sourceFile.fileSize

        self.jsonFileActivated.lock()
        assert self.jsonFileActivated.set_target_from_file(sourceFile) == False
        assert self.jsonFileActivated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileActivated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileActivated.update({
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
        assert self.jsonFileActivated.targetFilePath == "data/updated.json"
        assert self.jsonFileActivated.targetFileName == "updated.json"
        assert self.jsonFileActivated.targetFileSize == 88
        assert self.jsonFileActivated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileActivated.targetId == 43
        assert self.jsonFileActivated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileActivated(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="json file activated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileActivated_identity",
            description="instance of json file activated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileActivated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file activated event_identity",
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
                JsonFileActivated.__init_from_dict__(instance.to_dict()),
                JsonFileActivated.__init_from_json__(instance.to_json()),
                JsonFileActivated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileActivated, FileEvent)
        assert isinstance(self.jsonFileActivated, FileStateEvent)
        assert isinstance(self.jsonFileActivated, FileStateChanged)
        assert isinstance(self.jsonFileActivated, FileActivated)
        assert isinstance(self.jsonFileActivated, JsonFileEvent)
        assert isinstance(self.jsonFileActivated, JsonFileStateEvent)
        assert isinstance(self.jsonFileActivated, JsonFileStateChanged)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileActivated.set_target_from_file, self.jsonFileActivated.set_target_from_instance):
            self.jsonFileActivated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileActivated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileActivated.targetFilePath == sourceFile.filePath
            assert self.jsonFileActivated.targetJsonIsValid == True
            assert self.jsonFileActivated.targetJsonRootType == "object"
            assert self.jsonFileActivated.targetJsonLength == 2

            checksum = self.jsonFileActivated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileActivated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileActivated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileActivated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileActivated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileActivated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileActivated, attrName, newValue)
            assert getattr(self.jsonFileActivated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileActivated, attrName, badValue)

            assert getattr(self.jsonFileActivated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileActivated, attrName)
            assert getattr(self.jsonFileActivated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileActivated, f"_{attrName}", badValue)
            assert getattr(self.jsonFileActivated, f"check_{attrName}_conformity")() == False
            assert self.jsonFileActivated.check_attributes_conformity() == False
            assert self.jsonFileActivated.to_dict() == {}
            assert str(self.jsonFileActivated) == "class not conform"

            setattr(self.jsonFileActivated, f"_{attrName}", goodValue)
            assert self.jsonFileActivated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileActivated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileActivated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileActivated
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileActivated.to_dict()
        checksum = self.jsonFileActivated.checksum

        assert self.jsonFileActivated.update("not_a_dict") == False
        assert self.jsonFileActivated.update({"unknownKey": 1}) == False
        assert self.jsonFileActivated.from_dict("not_a_dict") == False
        assert self.jsonFileActivated.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileActivated.checksum == checksum

        with mock.patch.object(FileActivated, "to_dict", return_value=False):
            assert self.jsonFileActivated.to_dict() == {}
        with mock.patch.object(FileActivated, "from_dict", return_value=False):
            assert self.jsonFileActivated.from_dict(data) == False
        with mock.patch.object(FileActivated, "check_attributes_conformity", return_value=False):
            assert self.jsonFileActivated.check_attributes_conformity() == False

        self.jsonFileActivated.lock()
        assert self.jsonFileActivated.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileActivated.from_dict(data) == False
