"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileTimeToLiveResetted import *

class Test_jsonFileTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the JsonFileTimeToLiveResetted

            attribute:
                jsonFileTimeToLiveResetted: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    set methods:
                        set_target_from_instance

                target file:
                    set_target_from_file
                    transfer (to_dict -> from_dict)
                    update
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.jsonFileTimeToLiveResetted = JsonFileTimeToLiveResetted(
            id=1,
            oldTimeToLive=120,
            newTimeToLive=120,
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
            eventType="jsonFileLifeCycleEvent",
            event="json file time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileTimeToLiveResetted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileTimeToLiveResetted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTimeToLiveResettedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileTimeToLiveResetted, JsonFileTimeToLiveResetted)
        assert isinstance(self.jsonFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.jsonFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.jsonFileTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.jsonFileTimeToLiveResetted, JsonFileEvent)
        assert isinstance(self.jsonFileTimeToLiveResetted, ClassEvent)
        assert isinstance(self.jsonFileTimeToLiveResetted, Event)
        assert isinstance(self.jsonFileTimeToLiveResetted, MainClass)
        assert isinstance(self.jsonFileTimeToLiveResetted, Exception)

        assert self.jsonFileTimeToLiveResetted.id == 1
        assert self.jsonFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.jsonFileTimeToLiveResetted.newTimeToLive == 120
        assert self.jsonFileTimeToLiveResetted.targetFilePath == "data/report.json"
        assert self.jsonFileTimeToLiveResetted.targetFileName == "report.json"
        assert self.jsonFileTimeToLiveResetted.targetFileSize == 100
        assert self.jsonFileTimeToLiveResetted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileTimeToLiveResetted.targetId == 42
        assert self.jsonFileTimeToLiveResetted.eventType == "jsonFileLifeCycleEvent"
        assert self.jsonFileTimeToLiveResetted.event == "json file time to live resetted"
        assert self.jsonFileTimeToLiveResetted.classType == "JsonFileTimeToLiveResetted"
        assert self.jsonFileTimeToLiveResetted.className == "JsonFileTimeToLiveResetted"
        assert self.jsonFileTimeToLiveResetted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileTimeToLiveResetted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileLifeCycleEvent"
        assert defaultEvt.event == "json file time to live resetted"
        assert defaultEvt.classType == "JsonFileTimeToLiveResetted"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileTimeToLiveResetted):
            raise defaultEvt
        with self.assertRaises(FileTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(JsonFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonFileTimeToLiveResetted(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            JsonFileTimeToLiveResetted(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            JsonFileTimeToLiveResetted(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileTimeToLiveResetted.to_dict()
        createdEvent = JsonFileTimeToLiveResetted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileTimeToLiveResetted.__init_from_dict__({"oldTimeToLive": 120})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileTimeToLiveResetted.to_json()
        createdEvent = JsonFileTimeToLiveResetted.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileTimeToLiveResetted.__init_from_json__(json.dumps({"oldTimeToLive": 120}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileTimeToLiveResetted.to_bytes()
        createdEvent = JsonFileTimeToLiveResetted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileTimeToLiveResetted.__init_from_bytes__(json.dumps({"oldTimeToLive": 120}).encode(BYTES_ENCODING))

    ###methods###
    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = JsonFile(id=77, className="SessionToken", classId=14, classCode=0x140, timeToLive=3600)
        assert self.jsonFileTimeToLiveResetted.set_target_from_instance(targetObj) == True
        assert self.jsonFileTimeToLiveResetted.targetId == 77
        assert self.jsonFileTimeToLiveResetted.targetClassUuid == targetObj.uuid
        assert self.jsonFileTimeToLiveResetted.targetClassName == "SessionToken"
        assert self.jsonFileTimeToLiveResetted.oldTimeToLive == 3600
        assert self.jsonFileTimeToLiveResetted.newTimeToLive == 3600

        assert self.jsonFileTimeToLiveResetted.set_target_from_instance("not_a_mainclass") == False

        self.jsonFileTimeToLiveResetted._readOnly = True
        assert self.jsonFileTimeToLiveResetted.set_target_from_instance(targetObj) == False
        self.jsonFileTimeToLiveResetted._readOnly = False


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__,
            timeToLive=3600
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonFileTimeToLiveResetted.set_target_from_file, self.jsonFileTimeToLiveResetted.set_target_from_instance):
            self.jsonFileTimeToLiveResetted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTimeToLiveResetted.targetId == 55
            assert self.jsonFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTimeToLiveResetted.targetClassName == "CustomFile"
            assert self.jsonFileTimeToLiveResetted.targetClassId == 12
            assert self.jsonFileTimeToLiveResetted.targetClassCode == 0x120
            assert self.jsonFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.jsonFileTimeToLiveResetted.targetFileName == sourceFile.fileName
            assert self.jsonFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.jsonFileTimeToLiveResetted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileTimeToLiveResetted.targetId == 55
            assert self.jsonFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.jsonFileTimeToLiveResetted.oldTimeToLive == 3600
            assert self.jsonFileTimeToLiveResetted.newTimeToLive == 3600

        self.jsonFileTimeToLiveResetted.lock()
        assert self.jsonFileTimeToLiveResetted.set_target_from_file(sourceFile) == False
        assert self.jsonFileTimeToLiveResetted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileTimeToLiveResetted.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileTimeToLiveResetted.update({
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
        assert self.jsonFileTimeToLiveResetted.targetFilePath == "data/updated.json"
        assert self.jsonFileTimeToLiveResetted.targetFileName == "updated.json"
        assert self.jsonFileTimeToLiveResetted.targetFileSize == 88
        assert self.jsonFileTimeToLiveResetted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileTimeToLiveResetted.targetId == 43
        assert self.jsonFileTimeToLiveResetted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileTimeToLiveResetted(
            oldTimeToLive=1,
            newTimeToLive=1,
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
            eventType="fileLifeCycleEvent_identity",
            event="json file time to live resetted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveResetted_identity",
            description="instance of json file time to live resetted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveResetted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file time to live resetted event_identity",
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
                JsonFileTimeToLiveResetted.__init_from_dict__(instance.to_dict()),
                JsonFileTimeToLiveResetted.__init_from_json__(instance.to_json()),
                JsonFileTimeToLiveResetted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileTimeToLiveResetted, FileEvent)
        assert isinstance(self.jsonFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.jsonFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.jsonFileTimeToLiveResetted, FileTimeToLiveResetted)
        assert isinstance(self.jsonFileTimeToLiveResetted, JsonFileEvent)
        assert isinstance(self.jsonFileTimeToLiveResetted, JsonFileLifeCycleEvent)
        assert isinstance(self.jsonFileTimeToLiveResetted, JsonFileTimeToLiveUpdated)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileTimeToLiveResetted.set_target_from_file, self.jsonFileTimeToLiveResetted.set_target_from_instance):
            self.jsonFileTimeToLiveResetted.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.jsonFileTimeToLiveResetted.targetJsonIsValid == True
            assert self.jsonFileTimeToLiveResetted.targetJsonRootType == "object"
            assert self.jsonFileTimeToLiveResetted.targetJsonLength == 2

            checksum = self.jsonFileTimeToLiveResetted.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileTimeToLiveResetted.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileTimeToLiveResetted()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileTimeToLiveResetted(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileTimeToLiveResetted(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileTimeToLiveResetted(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileTimeToLiveResetted, attrName, newValue)
            assert getattr(self.jsonFileTimeToLiveResetted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileTimeToLiveResetted, attrName, badValue)

            assert getattr(self.jsonFileTimeToLiveResetted, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileTimeToLiveResetted, attrName)
            assert getattr(self.jsonFileTimeToLiveResetted, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileTimeToLiveResetted, f"_{attrName}", badValue)
            assert getattr(self.jsonFileTimeToLiveResetted, f"check_{attrName}_conformity")() == False
            assert self.jsonFileTimeToLiveResetted.check_attributes_conformity() == False
            assert self.jsonFileTimeToLiveResetted.to_dict() == {}
            assert str(self.jsonFileTimeToLiveResetted) == "class not conform"

            setattr(self.jsonFileTimeToLiveResetted, f"_{attrName}", goodValue)
            assert self.jsonFileTimeToLiveResetted.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileTimeToLiveResetted.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileTimeToLiveResetted.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileTimeToLiveResetted
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileTimeToLiveResetted.to_dict()
        checksum = self.jsonFileTimeToLiveResetted.checksum

        assert self.jsonFileTimeToLiveResetted.update("not_a_dict") == False
        assert self.jsonFileTimeToLiveResetted.update({"unknownKey": 1}) == False
        assert self.jsonFileTimeToLiveResetted.from_dict("not_a_dict") == False
        assert self.jsonFileTimeToLiveResetted.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileTimeToLiveResetted.checksum == checksum

        with mock.patch.object(FileTimeToLiveResetted, "to_dict", return_value=False):
            assert self.jsonFileTimeToLiveResetted.to_dict() == {}
        with mock.patch.object(FileTimeToLiveResetted, "from_dict", return_value=False):
            assert self.jsonFileTimeToLiveResetted.from_dict(data) == False
        with mock.patch.object(FileTimeToLiveResetted, "check_attributes_conformity", return_value=False):
            assert self.jsonFileTimeToLiveResetted.check_attributes_conformity() == False

        self.jsonFileTimeToLiveResetted.lock()
        assert self.jsonFileTimeToLiveResetted.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileTimeToLiveResetted.from_dict(data) == False


    def test_set_target_from_json_file_with_timeToLive(self):
        assert self.jsonFileTimeToLiveResetted.set_target_from_file(JsonFile(id=2, timeToLive=120)) == True
        assert self.jsonFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.jsonFileTimeToLiveResetted.newTimeToLive == 120
