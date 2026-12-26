"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileUnlocked import *

class Test_jsonFileUnlocked_u(unittest.TestCase):
    """
        testing class of the JsonFileUnlocked

            attribute:
                jsonFileUnlocked: class to test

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
        self.jsonFileUnlocked = JsonFileUnlocked(
            id=1,
            stateName="readOnly",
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
            eventType="jsonFileUnlocked",
            event="json file unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileUnlocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileUnlocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileUnlockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileUnlocked, JsonFileUnlocked)
        assert isinstance(self.jsonFileUnlocked, FileStateChanged)
        assert isinstance(self.jsonFileUnlocked, FileStateEvent)
        assert isinstance(self.jsonFileUnlocked, ClassStateEvent)
        assert isinstance(self.jsonFileUnlocked, JsonFileEvent)
        assert isinstance(self.jsonFileUnlocked, ClassEvent)
        assert isinstance(self.jsonFileUnlocked, Event)
        assert isinstance(self.jsonFileUnlocked, MainClass)
        assert isinstance(self.jsonFileUnlocked, Exception)

        assert self.jsonFileUnlocked.id == 1
        assert self.jsonFileUnlocked.stateName == "readOnly"
        assert self.jsonFileUnlocked.oldState == "True"
        assert self.jsonFileUnlocked.newState == "False"
        assert self.jsonFileUnlocked.targetFilePath == "data/report.json"
        assert self.jsonFileUnlocked.targetFileName == "report.json"
        assert self.jsonFileUnlocked.targetFileSize == 100
        assert self.jsonFileUnlocked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileUnlocked.targetId == 42
        assert self.jsonFileUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFileUnlocked.targetClassName == "TestTargetFile"
        assert self.jsonFileUnlocked.targetClassId == 10
        assert self.jsonFileUnlocked.targetClassCode == 0x100
        assert self.jsonFileUnlocked.eventType == "jsonFileUnlocked"
        assert self.jsonFileUnlocked.event == "json file unlocked"
        assert self.jsonFileUnlocked.classType == "JsonFileUnlocked"
        assert self.jsonFileUnlocked.className == "JsonFileUnlocked"
        assert self.jsonFileUnlocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileUnlocked = JsonFileUnlocked(readOnly=False)
        assert defaultFileUnlocked.id == 0
        assert defaultFileUnlocked.stateName == "readOnly"
        assert defaultFileUnlocked.oldState == "True"
        assert defaultFileUnlocked.newState == "False"
        assert defaultFileUnlocked.targetId == 0
        assert defaultFileUnlocked.targetClassUuid == ""
        assert defaultFileUnlocked.eventType == "jsonFileStateEvent"
        assert defaultFileUnlocked.event == "json file unlocked"
        assert defaultFileUnlocked.classType == "JsonFileUnlocked"
        assert defaultFileUnlocked.className == "JsonFileUnlocked"
        assert defaultFileUnlocked.isConform == True

        with self.assertRaises(JsonFileUnlocked):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateChanged):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(JsonFileEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultFileUnlocked
        with self.assertRaises(Event):
            raise defaultFileUnlocked

        with self.assertRaises(TypeError):
            JsonFileUnlocked(stateName=123)
        with self.assertRaises(TypeError):
            JsonFileUnlocked(oldState=123)
        with self.assertRaises(TypeError):
            JsonFileUnlocked(newState=123)
        with self.assertRaises(TypeError):
            JsonFileUnlocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileUnlocked.to_dict()
        createdEvent = JsonFileUnlocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileUnlocked)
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
        assert createdEvent.eventType == "jsonFileUnlocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileUnlocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileUnlocked.to_json()
        createdEvent = JsonFileUnlocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonFileUnlocked.id
        assert createdEvent.stateName == self.jsonFileUnlocked.stateName
        assert createdEvent.oldState == self.jsonFileUnlocked.oldState
        assert createdEvent.newState == self.jsonFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileUnlocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileUnlocked.to_bytes()
        createdEvent = JsonFileUnlocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonFileUnlocked.id
        assert createdEvent.stateName == self.jsonFileUnlocked.stateName
        assert createdEvent.oldState == self.jsonFileUnlocked.oldState
        assert createdEvent.newState == self.jsonFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileUnlocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFileUnlocked.set_target_from_file, self.jsonFileUnlocked.set_target_from_instance):
            self.jsonFileUnlocked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileUnlocked.targetId == 55
            assert self.jsonFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.jsonFileUnlocked.targetClassName == "CustomFile"
            assert self.jsonFileUnlocked.targetClassId == 12
            assert self.jsonFileUnlocked.targetClassCode == 0x120
            assert self.jsonFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.jsonFileUnlocked.targetFileName == sourceFile.fileName
            assert self.jsonFileUnlocked.targetFileSize == sourceFile.fileSize
            assert self.jsonFileUnlocked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileUnlocked.targetId == 55
            assert self.jsonFileUnlocked.targetFileSize == sourceFile.fileSize

        self.jsonFileUnlocked.lock()
        assert self.jsonFileUnlocked.set_target_from_file(sourceFile) == False
        assert self.jsonFileUnlocked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileUnlocked.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileUnlocked.update({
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
        assert self.jsonFileUnlocked.targetFilePath == "data/updated.json"
        assert self.jsonFileUnlocked.targetFileName == "updated.json"
        assert self.jsonFileUnlocked.targetFileSize == 88
        assert self.jsonFileUnlocked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileUnlocked.targetId == 43
        assert self.jsonFileUnlocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileUnlocked(
            stateName="readOnly_identity",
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
            event="json file unlocked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUnlocked_identity",
            description="instance of json file unlocked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file unlocked event_identity",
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
                JsonFileUnlocked.__init_from_dict__(instance.to_dict()),
                JsonFileUnlocked.__init_from_json__(instance.to_json()),
                JsonFileUnlocked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileUnlocked, FileEvent)
        assert isinstance(self.jsonFileUnlocked, FileStateEvent)
        assert isinstance(self.jsonFileUnlocked, FileStateChanged)
        assert isinstance(self.jsonFileUnlocked, FileUnlocked)
        assert isinstance(self.jsonFileUnlocked, JsonFileEvent)
        assert isinstance(self.jsonFileUnlocked, JsonFileStateEvent)
        assert isinstance(self.jsonFileUnlocked, JsonFileStateChanged)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileUnlocked.set_target_from_file, self.jsonFileUnlocked.set_target_from_instance):
            self.jsonFileUnlocked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.jsonFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.jsonFileUnlocked.targetJsonIsValid == True
            assert self.jsonFileUnlocked.targetJsonRootType == "object"
            assert self.jsonFileUnlocked.targetJsonLength == 2

            checksum = self.jsonFileUnlocked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileUnlocked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileUnlocked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileUnlocked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileUnlocked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileUnlocked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileUnlocked, attrName, newValue)
            assert getattr(self.jsonFileUnlocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileUnlocked, attrName, badValue)

            assert getattr(self.jsonFileUnlocked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileUnlocked, attrName)
            assert getattr(self.jsonFileUnlocked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileUnlocked, f"_{attrName}", badValue)
            assert getattr(self.jsonFileUnlocked, f"check_{attrName}_conformity")() == False
            assert self.jsonFileUnlocked.check_attributes_conformity() == False
            assert self.jsonFileUnlocked.to_dict() == {}
            assert str(self.jsonFileUnlocked) == "class not conform"

            setattr(self.jsonFileUnlocked, f"_{attrName}", goodValue)
            assert self.jsonFileUnlocked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileUnlocked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileUnlocked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileUnlocked
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileUnlocked.to_dict()
        checksum = self.jsonFileUnlocked.checksum

        assert self.jsonFileUnlocked.update("not_a_dict") == False
        assert self.jsonFileUnlocked.update({"unknownKey": 1}) == False
        assert self.jsonFileUnlocked.from_dict("not_a_dict") == False
        assert self.jsonFileUnlocked.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileUnlocked.checksum == checksum

        with mock.patch.object(FileUnlocked, "to_dict", return_value=False):
            assert self.jsonFileUnlocked.to_dict() == {}
        with mock.patch.object(FileUnlocked, "from_dict", return_value=False):
            assert self.jsonFileUnlocked.from_dict(data) == False
        with mock.patch.object(FileUnlocked, "check_attributes_conformity", return_value=False):
            assert self.jsonFileUnlocked.check_attributes_conformity() == False

        self.jsonFileUnlocked.lock()
        assert self.jsonFileUnlocked.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileUnlocked.from_dict(data) == False
