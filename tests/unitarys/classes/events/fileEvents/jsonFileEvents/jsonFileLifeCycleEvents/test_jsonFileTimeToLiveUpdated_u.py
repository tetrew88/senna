"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileTimeToLiveUpdated import *

class Test_jsonFileTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the JsonFileTimeToLiveUpdated

            attribute:
                jsonFileTimeToLiveUpdated: class to test

            test list:
                class conformity
                creation

                properties:
                    oldTimeToLive
                    newTimeToLive

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_oldTimeToLive_conformity
                        check_newTimeToLive_conformity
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
        self.jsonFileTimeToLiveUpdated = JsonFileTimeToLiveUpdated(
            id=1,
            oldTimeToLive=60,
            newTimeToLive=300,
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
            event="json file time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileTimeToLiveUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileTimeToLiveUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTimeToLiveUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileTimeToLiveUpdated, JsonFileTimeToLiveUpdated)
        assert isinstance(self.jsonFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.jsonFileTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.jsonFileTimeToLiveUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.jsonFileTimeToLiveUpdated, Event)
        assert isinstance(self.jsonFileTimeToLiveUpdated, MainClass)
        assert isinstance(self.jsonFileTimeToLiveUpdated, Exception)

        assert self.jsonFileTimeToLiveUpdated.id == 1
        assert self.jsonFileTimeToLiveUpdated.oldTimeToLive == 60
        assert self.jsonFileTimeToLiveUpdated.newTimeToLive == 300
        assert self.jsonFileTimeToLiveUpdated.targetFilePath == "data/report.json"
        assert self.jsonFileTimeToLiveUpdated.targetFileName == "report.json"
        assert self.jsonFileTimeToLiveUpdated.targetFileSize == 100
        assert self.jsonFileTimeToLiveUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileTimeToLiveUpdated.targetId == 42
        assert self.jsonFileTimeToLiveUpdated.eventType == "jsonFileLifeCycleEvent"
        assert self.jsonFileTimeToLiveUpdated.classType == "JsonFileTimeToLiveUpdated"
        assert self.jsonFileTimeToLiveUpdated.className == "JsonFileTimeToLiveUpdated"
        assert self.jsonFileTimeToLiveUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileTimeToLiveUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonFileLifeCycleEvent"
        assert defaultEvt.event == "json file time to live updated"
        assert defaultEvt.classType == "JsonFileTimeToLiveUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileTimeToLiveUpdated):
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
            JsonFileTimeToLiveUpdated(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            JsonFileTimeToLiveUpdated(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            JsonFileTimeToLiveUpdated(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileTimeToLiveUpdated.to_dict()
        createdEvent = JsonFileTimeToLiveUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonFileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileTimeToLiveUpdated.__init_from_dict__({"oldTimeToLive": 60})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonFileTimeToLiveUpdated.to_json()
        createdEvent = JsonFileTimeToLiveUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonFileTimeToLiveUpdated.__init_from_json__(json.dumps({"oldTimeToLive": 60}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonFileTimeToLiveUpdated.to_bytes()
        createdEvent = JsonFileTimeToLiveUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonFileTimeToLiveUpdated.__init_from_bytes__(json.dumps({"oldTimeToLive": 60}).encode(BYTES_ENCODING))

    ###properties###
    def test_oldTimeToLive(self):
        assert self.jsonFileTimeToLiveUpdated.oldTimeToLive == 60

    def test_oldTimeToLive_setter(self):
        self.jsonFileTimeToLiveUpdated.oldTimeToLive = 120
        assert self.jsonFileTimeToLiveUpdated.oldTimeToLive == 120

        self.jsonFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileTimeToLiveUpdated.oldTimeToLive = 240
        self.jsonFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileTimeToLiveUpdated.oldTimeToLive = "invalid"

    def test_newTimeToLive(self):
        assert self.jsonFileTimeToLiveUpdated.newTimeToLive == 300

    def test_newTimeToLive_setter(self):
        self.jsonFileTimeToLiveUpdated.newTimeToLive = 600
        assert self.jsonFileTimeToLiveUpdated.newTimeToLive == 600

        self.jsonFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonFileTimeToLiveUpdated.newTimeToLive = 900
        self.jsonFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonFileTimeToLiveUpdated.newTimeToLive = "invalid"

    ###methods###
    """check methods"""
    def test_check_oldTimeToLive_conformity(self):
        assert self.jsonFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == True
        with mock.patch.object(self.jsonFileTimeToLiveUpdated, "_oldTimeToLive", new="bad"):
            assert self.jsonFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == False

    def test_check_newTimeToLive_conformity(self):
        assert self.jsonFileTimeToLiveUpdated.check_newTimeToLive_conformity() == True
        with mock.patch.object(self.jsonFileTimeToLiveUpdated, "_newTimeToLive", new="bad"):
            assert self.jsonFileTimeToLiveUpdated.check_newTimeToLive_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonFileTimeToLiveUpdated.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonFileTimeToLiveUpdated.check_attributes_conformity() == False

        with patch.object(self.jsonFileTimeToLiveUpdated, 'check_oldTimeToLive_conformity', return_value=False):
            assert self.jsonFileTimeToLiveUpdated.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "oldTimeToLive": 100,
            "newTimeToLive": 500,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonFileTimeToLiveUpdated.update(updateData) == True
        assert self.jsonFileTimeToLiveUpdated.id == 99
        assert self.jsonFileTimeToLiveUpdated.oldTimeToLive == 100
        assert self.jsonFileTimeToLiveUpdated.newTimeToLive == 500
        assert self.jsonFileTimeToLiveUpdated.targetId == 88

        assert self.jsonFileTimeToLiveUpdated.update(False) == False
        assert self.jsonFileTimeToLiveUpdated.update({"unknownOnly": 123}) == False

        self.jsonFileTimeToLiveUpdated._readOnly = True
        assert self.jsonFileTimeToLiveUpdated.update(updateData) == False
        self.jsonFileTimeToLiveUpdated._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonFileTimeToLiveUpdated.to_dict()
        assert data["id"] == 1
        assert data["oldTimeToLive"] == 60
        assert data["newTimeToLive"] == 300
        assert "checksum" in data

        dataNoChecksum = self.jsonFileTimeToLiveUpdated.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert self.jsonFileTimeToLiveUpdated.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonFileTimeToLiveUpdated.to_dict()
        data["oldTimeToLive"] = 180
        data["newTimeToLive"] = 720
        assert self.jsonFileTimeToLiveUpdated.from_dict(data) == True
        assert self.jsonFileTimeToLiveUpdated.oldTimeToLive == 180
        assert self.jsonFileTimeToLiveUpdated.newTimeToLive == 720

        assert self.jsonFileTimeToLiveUpdated.from_dict(False) == False
        assert self.jsonFileTimeToLiveUpdated.from_dict({"bad": "dict"}) == False

        self.jsonFileTimeToLiveUpdated._readOnly = True
        assert self.jsonFileTimeToLiveUpdated.from_dict(data) == False
        self.jsonFileTimeToLiveUpdated._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonFileTimeToLiveUpdated)
        assert "id: 1" in strOutput
        assert "oldTimeToLive: 60" in strOutput
        assert "newTimeToLive: 300" in strOutput

        with patch.object(self.jsonFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert str(self.jsonFileTimeToLiveUpdated) == "class not conform"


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

        for setTarget in (self.jsonFileTimeToLiveUpdated.set_target_from_file, self.jsonFileTimeToLiveUpdated.set_target_from_instance):
            self.jsonFileTimeToLiveUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTimeToLiveUpdated.targetId == 55
            assert self.jsonFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTimeToLiveUpdated.targetClassName == "CustomFile"
            assert self.jsonFileTimeToLiveUpdated.targetClassId == 12
            assert self.jsonFileTimeToLiveUpdated.targetClassCode == 0x120
            assert self.jsonFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileTimeToLiveUpdated.targetFileName == sourceFile.fileName
            assert self.jsonFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonFileTimeToLiveUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonFileTimeToLiveUpdated.targetId == 55
            assert self.jsonFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize

        self.jsonFileTimeToLiveUpdated.lock()
        assert self.jsonFileTimeToLiveUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonFileTimeToLiveUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonFileTimeToLiveUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonFileTimeToLiveUpdated.update({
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
        assert self.jsonFileTimeToLiveUpdated.targetFilePath == "data/updated.json"
        assert self.jsonFileTimeToLiveUpdated.targetFileName == "updated.json"
        assert self.jsonFileTimeToLiveUpdated.targetFileSize == 88
        assert self.jsonFileTimeToLiveUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonFileTimeToLiveUpdated.targetId == 43
        assert self.jsonFileTimeToLiveUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonFileTimeToLiveUpdated(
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
            event="json file time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveUpdated_identity",
            description="instance of json file time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json file time to live updated event_identity",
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
                JsonFileTimeToLiveUpdated.__init_from_dict__(instance.to_dict()),
                JsonFileTimeToLiveUpdated.__init_from_json__(instance.to_json()),
                JsonFileTimeToLiveUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonFileTimeToLiveUpdated, FileEvent)
        assert isinstance(self.jsonFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.jsonFileTimeToLiveUpdated, FileTimeToLiveUpdated)
        assert isinstance(self.jsonFileTimeToLiveUpdated, JsonFileEvent)
        assert isinstance(self.jsonFileTimeToLiveUpdated, JsonFileLifeCycleEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileTimeToLiveUpdated.set_target_from_file, self.jsonFileTimeToLiveUpdated.set_target_from_instance):
            self.jsonFileTimeToLiveUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonFileTimeToLiveUpdated.targetJsonIsValid == True
            assert self.jsonFileTimeToLiveUpdated.targetJsonRootType == "object"
            assert self.jsonFileTimeToLiveUpdated.targetJsonLength == 2

            checksum = self.jsonFileTimeToLiveUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileTimeToLiveUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileTimeToLiveUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileTimeToLiveUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileTimeToLiveUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileTimeToLiveUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileTimeToLiveUpdated, attrName, newValue)
            assert getattr(self.jsonFileTimeToLiveUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileTimeToLiveUpdated, attrName, badValue)

            assert getattr(self.jsonFileTimeToLiveUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileTimeToLiveUpdated, attrName)
            assert getattr(self.jsonFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileTimeToLiveUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonFileTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.jsonFileTimeToLiveUpdated.to_dict() == {}
            assert str(self.jsonFileTimeToLiveUpdated) == "class not conform"

            setattr(self.jsonFileTimeToLiveUpdated, f"_{attrName}", goodValue)
            assert self.jsonFileTimeToLiveUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileTimeToLiveUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileTimeToLiveUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileTimeToLiveUpdated
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileTimeToLiveUpdated.to_dict()
        checksum = self.jsonFileTimeToLiveUpdated.checksum

        assert self.jsonFileTimeToLiveUpdated.update("not_a_dict") == False
        assert self.jsonFileTimeToLiveUpdated.update({"unknownKey": 1}) == False
        assert self.jsonFileTimeToLiveUpdated.from_dict("not_a_dict") == False
        assert self.jsonFileTimeToLiveUpdated.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileTimeToLiveUpdated.checksum == checksum

        with mock.patch.object(FileTimeToLiveUpdated, "to_dict", return_value=False):
            assert self.jsonFileTimeToLiveUpdated.to_dict() == {}
        with mock.patch.object(FileTimeToLiveUpdated, "from_dict", return_value=False):
            assert self.jsonFileTimeToLiveUpdated.from_dict(data) == False
        with mock.patch.object(FileTimeToLiveUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonFileTimeToLiveUpdated.check_attributes_conformity() == False

        self.jsonFileTimeToLiveUpdated.lock()
        assert self.jsonFileTimeToLiveUpdated.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileTimeToLiveUpdated.from_dict(data) == False
