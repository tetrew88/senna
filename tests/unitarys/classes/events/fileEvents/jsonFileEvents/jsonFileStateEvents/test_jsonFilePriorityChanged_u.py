"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFilePriorityChanged import *

class Test_jsonFilePriorityChanged_u(unittest.TestCase):
    """
        testing class of the JsonFilePriorityChanged

            attribute:
                jsonFilePriorityChanged: class to test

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
        self.jsonFilePriorityChanged = JsonFilePriorityChanged(
            id=1,
            stateName="priority",
            oldState="0",
            newState="3",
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
            eventType="jsonFileStateEvent",
            event="json file priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFilePriorityChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFilePriorityChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["filePriorityChangedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFilePriorityChanged, JsonFilePriorityChanged)
        assert isinstance(self.jsonFilePriorityChanged, FileStateChanged)
        assert isinstance(self.jsonFilePriorityChanged, FileStateEvent)
        assert isinstance(self.jsonFilePriorityChanged, ClassStateEvent)
        assert isinstance(self.jsonFilePriorityChanged, JsonFileEvent)
        assert isinstance(self.jsonFilePriorityChanged, ClassEvent)
        assert isinstance(self.jsonFilePriorityChanged, Event)
        assert isinstance(self.jsonFilePriorityChanged, MainClass)
        assert isinstance(self.jsonFilePriorityChanged, Exception)

        assert self.jsonFilePriorityChanged.id == 1
        assert self.jsonFilePriorityChanged.stateName == "priority"
        assert self.jsonFilePriorityChanged.oldState == "0"
        assert self.jsonFilePriorityChanged.newState == "3"
        assert self.jsonFilePriorityChanged.targetFilePath == "data/report.json"
        assert self.jsonFilePriorityChanged.targetFileName == "report.json"
        assert self.jsonFilePriorityChanged.targetFileSize == 100
        assert self.jsonFilePriorityChanged.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFilePriorityChanged.targetId == 42
        assert self.jsonFilePriorityChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonFilePriorityChanged.eventType == "jsonFileStateEvent"
        assert self.jsonFilePriorityChanged.event == "json file priority changed"
        assert self.jsonFilePriorityChanged.classType == "JsonFilePriorityChanged"
        assert self.jsonFilePriorityChanged.className == "JsonFilePriorityChanged"
        assert self.jsonFilePriorityChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFilePriorityChanged(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "priority"
        assert defaultEvt.oldState == "0"
        assert defaultEvt.newState == "1"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileStateEvent"
        assert defaultEvt.event == "json file priority changed"
        assert defaultEvt.classType == "JsonFilePriorityChanged"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFilePriorityChanged):
            raise defaultEvt
        with self.assertRaises(FileStateChanged):
            raise defaultEvt
        with self.assertRaises(FileStateEvent):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt
        with self.assertRaises(JsonFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonFilePriorityChanged(stateName=123)
        with self.assertRaises(TypeError):
            JsonFilePriorityChanged(oldState=123)
        with self.assertRaises(TypeError):
            JsonFilePriorityChanged(newState=123)
        with self.assertRaises(TypeError):
            JsonFilePriorityChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFilePriorityChanged.to_dict()
        createdEvent = JsonFilePriorityChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFilePriorityChanged)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "priority"
        assert createdEvent.oldState == "0"
        assert createdEvent.newState == "3"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFilePriorityChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFilePriorityChanged.__init_from_dict__({"stateName": "priority"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFilePriorityChanged.to_json()
        createdEvent = JsonFilePriorityChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFilePriorityChanged)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "priority"
        assert createdEvent.newState == "3"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFilePriorityChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFilePriorityChanged.__init_from_json__(json.dumps({"stateName": "priority"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFilePriorityChanged.to_bytes()
        createdEvent = JsonFilePriorityChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFilePriorityChanged)
        assert isinstance(createdEvent, FileStateChanged)
        assert createdEvent.stateName == "priority"
        assert createdEvent.newState == "3"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFilePriorityChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFilePriorityChanged.__init_from_bytes__(json.dumps({"stateName": "priority"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonFilePriorityChanged.set_target_from_file, self.jsonFilePriorityChanged.set_target_from_instance):
            self.jsonFilePriorityChanged.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFilePriorityChanged.targetId == 55
            assert self.jsonFilePriorityChanged.targetClassUuid == sourceFile.uuid
            assert self.jsonFilePriorityChanged.targetClassName == "CustomFile"
            assert self.jsonFilePriorityChanged.targetClassId == 12
            assert self.jsonFilePriorityChanged.targetClassCode == 0x120
            assert self.jsonFilePriorityChanged.targetFilePath == sourceFile.filePath
            assert self.jsonFilePriorityChanged.targetFileName == sourceFile.fileName
            assert self.jsonFilePriorityChanged.targetFileSize == sourceFile.fileSize
            assert self.jsonFilePriorityChanged.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFilePriorityChanged.targetId == 55
            assert self.jsonFilePriorityChanged.targetFileSize == sourceFile.fileSize

        self.jsonFilePriorityChanged.lock()
        assert self.jsonFilePriorityChanged.set_target_from_file(sourceFile) == False
        assert self.jsonFilePriorityChanged.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFilePriorityChanged.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFilePriorityChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFilePriorityChanged.update({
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
        assert self.jsonFilePriorityChanged.targetFilePath == "data/updated.json"
        assert self.jsonFilePriorityChanged.targetFileName == "updated.json"
        assert self.jsonFilePriorityChanged.targetFileSize == 88
        assert self.jsonFilePriorityChanged.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFilePriorityChanged.targetId == 43
        assert self.jsonFilePriorityChanged.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFilePriorityChanged(
            stateName="priority_identity",
            oldState="0_identity",
            newState="1_identity",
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
            event="json file priority changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FilePriorityChanged_identity",
            description="instance of json file priority changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FilePriorityChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file priority changed event_identity",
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
                JsonFilePriorityChanged.__init_from_dict__(instance.to_dict()),
                JsonFilePriorityChanged.__init_from_json__(instance.to_json()),
                JsonFilePriorityChanged.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFilePriorityChanged, FileEvent)
        assert isinstance(self.jsonFilePriorityChanged, FileStateEvent)
        assert isinstance(self.jsonFilePriorityChanged, FileStateChanged)
        assert isinstance(self.jsonFilePriorityChanged, FilePriorityChanged)
        assert isinstance(self.jsonFilePriorityChanged, JsonFileEvent)
        assert isinstance(self.jsonFilePriorityChanged, JsonFileStateEvent)
        assert isinstance(self.jsonFilePriorityChanged, JsonFileStateChanged)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFilePriorityChanged.set_target_from_file, self.jsonFilePriorityChanged.set_target_from_instance):
            self.jsonFilePriorityChanged.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFilePriorityChanged.targetClassUuid == sourceFile.uuid
            assert self.jsonFilePriorityChanged.targetFilePath == sourceFile.filePath
            assert self.jsonFilePriorityChanged.targetJsonIsValid == True
            assert self.jsonFilePriorityChanged.targetJsonRootType == "object"
            assert self.jsonFilePriorityChanged.targetJsonLength == 2

            checksum = self.jsonFilePriorityChanged.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFilePriorityChanged.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFilePriorityChanged()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFilePriorityChanged(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFilePriorityChanged(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFilePriorityChanged(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFilePriorityChanged, attrName, newValue)
            assert getattr(self.jsonFilePriorityChanged, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFilePriorityChanged, attrName, badValue)

            assert getattr(self.jsonFilePriorityChanged, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFilePriorityChanged, attrName)
            assert getattr(self.jsonFilePriorityChanged, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFilePriorityChanged, f"_{attrName}", badValue)
            assert getattr(self.jsonFilePriorityChanged, f"check_{attrName}_conformity")() == False
            assert self.jsonFilePriorityChanged.check_attributes_conformity() == False
            assert self.jsonFilePriorityChanged.to_dict() == {}
            assert str(self.jsonFilePriorityChanged) == "class not conform"

            setattr(self.jsonFilePriorityChanged, f"_{attrName}", goodValue)
            assert self.jsonFilePriorityChanged.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFilePriorityChanged.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFilePriorityChanged.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFilePriorityChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFilePriorityChanged
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFilePriorityChanged.to_dict()
        checksum = self.jsonFilePriorityChanged.checksum

        assert self.jsonFilePriorityChanged.update("not_a_dict") == False
        assert self.jsonFilePriorityChanged.update({"unknownKey": 1}) == False
        assert self.jsonFilePriorityChanged.from_dict("not_a_dict") == False
        assert self.jsonFilePriorityChanged.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFilePriorityChanged.checksum == checksum

        with mock.patch.object(FilePriorityChanged, "to_dict", return_value=False):
            assert self.jsonFilePriorityChanged.to_dict() == {}
        with mock.patch.object(FilePriorityChanged, "from_dict", return_value=False):
            assert self.jsonFilePriorityChanged.from_dict(data) == False
        with mock.patch.object(FilePriorityChanged, "check_attributes_conformity", return_value=False):
            assert self.jsonFilePriorityChanged.check_attributes_conformity() == False

        self.jsonFilePriorityChanged.lock()
        assert self.jsonFilePriorityChanged.update({"targetJsonIsValid": False}) == False
        assert self.jsonFilePriorityChanged.from_dict(data) == False
