"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileTimeToLiveUpdated import *

class Test_jsonConfigFileTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileTimeToLiveUpdated

            attribute:
                jsonConfigFileTimeToLiveUpdated: class to test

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
        self.jsonConfigFileTimeToLiveUpdated = JsonConfigFileTimeToLiveUpdated(
            id=1,
            oldTimeToLive=60,
            newTimeToLive=300,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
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
            eventType="jsonConfigFileLifeCycleEvent",
            event="json config file time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileTimeToLiveUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileTimeToLiveUpdated",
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
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, JsonConfigFileTimeToLiveUpdated)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, Event)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, MainClass)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, Exception)

        assert self.jsonConfigFileTimeToLiveUpdated.id == 1
        assert self.jsonConfigFileTimeToLiveUpdated.oldTimeToLive == 60
        assert self.jsonConfigFileTimeToLiveUpdated.newTimeToLive == 300
        assert self.jsonConfigFileTimeToLiveUpdated.targetFilePath == "data/report.json"
        assert self.jsonConfigFileTimeToLiveUpdated.targetFileName == "report.json"
        assert self.jsonConfigFileTimeToLiveUpdated.targetFileSize == 100
        assert self.jsonConfigFileTimeToLiveUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileTimeToLiveUpdated.targetId == 42
        assert self.jsonConfigFileTimeToLiveUpdated.eventType == "jsonConfigFileLifeCycleEvent"
        assert self.jsonConfigFileTimeToLiveUpdated.classType == "JsonConfigFileTimeToLiveUpdated"
        assert self.jsonConfigFileTimeToLiveUpdated.className == "JsonConfigFileTimeToLiveUpdated"
        assert self.jsonConfigFileTimeToLiveUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileTimeToLiveUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonConfigFileLifeCycleEvent"
        assert defaultEvt.event == "json config file time to live updated"
        assert defaultEvt.classType == "JsonConfigFileTimeToLiveUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveUpdated(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveUpdated(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveUpdated(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileTimeToLiveUpdated.to_dict()
        createdEvent = JsonConfigFileTimeToLiveUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonConfigFileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonConfigFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileTimeToLiveUpdated.__init_from_dict__({"oldTimeToLive": 60})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonConfigFileTimeToLiveUpdated.to_json()
        createdEvent = JsonConfigFileTimeToLiveUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonConfigFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileTimeToLiveUpdated.__init_from_json__(json.dumps({"oldTimeToLive": 60}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonConfigFileTimeToLiveUpdated.to_bytes()
        createdEvent = JsonConfigFileTimeToLiveUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonConfigFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileTimeToLiveUpdated.__init_from_bytes__(json.dumps({"oldTimeToLive": 60}).encode(BYTES_ENCODING))

    ###properties###
    def test_oldTimeToLive(self):
        assert self.jsonConfigFileTimeToLiveUpdated.oldTimeToLive == 60

    def test_oldTimeToLive_setter(self):
        self.jsonConfigFileTimeToLiveUpdated.oldTimeToLive = 120
        assert self.jsonConfigFileTimeToLiveUpdated.oldTimeToLive == 120

        self.jsonConfigFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileTimeToLiveUpdated.oldTimeToLive = 240
        self.jsonConfigFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileTimeToLiveUpdated.oldTimeToLive = "invalid"

    def test_newTimeToLive(self):
        assert self.jsonConfigFileTimeToLiveUpdated.newTimeToLive == 300

    def test_newTimeToLive_setter(self):
        self.jsonConfigFileTimeToLiveUpdated.newTimeToLive = 600
        assert self.jsonConfigFileTimeToLiveUpdated.newTimeToLive == 600

        self.jsonConfigFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonConfigFileTimeToLiveUpdated.newTimeToLive = 900
        self.jsonConfigFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonConfigFileTimeToLiveUpdated.newTimeToLive = "invalid"

    ###methods###
    """check methods"""
    def test_check_oldTimeToLive_conformity(self):
        assert self.jsonConfigFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == True
        with mock.patch.object(self.jsonConfigFileTimeToLiveUpdated, "_oldTimeToLive", new="bad"):
            assert self.jsonConfigFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == False

    def test_check_newTimeToLive_conformity(self):
        assert self.jsonConfigFileTimeToLiveUpdated.check_newTimeToLive_conformity() == True
        with mock.patch.object(self.jsonConfigFileTimeToLiveUpdated, "_newTimeToLive", new="bad"):
            assert self.jsonConfigFileTimeToLiveUpdated.check_newTimeToLive_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonConfigFileTimeToLiveUpdated.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonConfigFileTimeToLiveUpdated.check_attributes_conformity() == False

        with patch.object(self.jsonConfigFileTimeToLiveUpdated, 'check_oldTimeToLive_conformity', return_value=False):
            assert self.jsonConfigFileTimeToLiveUpdated.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "oldTimeToLive": 100,
            "newTimeToLive": 500,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonConfigFileTimeToLiveUpdated.update(updateData) == True
        assert self.jsonConfigFileTimeToLiveUpdated.id == 99
        assert self.jsonConfigFileTimeToLiveUpdated.oldTimeToLive == 100
        assert self.jsonConfigFileTimeToLiveUpdated.newTimeToLive == 500
        assert self.jsonConfigFileTimeToLiveUpdated.targetId == 88

        assert self.jsonConfigFileTimeToLiveUpdated.update(False) == False
        assert self.jsonConfigFileTimeToLiveUpdated.update({"unknownOnly": 123}) == False

        self.jsonConfigFileTimeToLiveUpdated._readOnly = True
        assert self.jsonConfigFileTimeToLiveUpdated.update(updateData) == False
        self.jsonConfigFileTimeToLiveUpdated._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonConfigFileTimeToLiveUpdated.to_dict()
        assert data["id"] == 1
        assert data["oldTimeToLive"] == 60
        assert data["newTimeToLive"] == 300
        assert "checksum" in data

        dataNoChecksum = self.jsonConfigFileTimeToLiveUpdated.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonConfigFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert self.jsonConfigFileTimeToLiveUpdated.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonConfigFileTimeToLiveUpdated.to_dict()
        data["oldTimeToLive"] = 180
        data["newTimeToLive"] = 720
        assert self.jsonConfigFileTimeToLiveUpdated.from_dict(data) == True
        assert self.jsonConfigFileTimeToLiveUpdated.oldTimeToLive == 180
        assert self.jsonConfigFileTimeToLiveUpdated.newTimeToLive == 720

        assert self.jsonConfigFileTimeToLiveUpdated.from_dict(False) == False
        assert self.jsonConfigFileTimeToLiveUpdated.from_dict({"bad": "dict"}) == False

        self.jsonConfigFileTimeToLiveUpdated._readOnly = True
        assert self.jsonConfigFileTimeToLiveUpdated.from_dict(data) == False
        self.jsonConfigFileTimeToLiveUpdated._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonConfigFileTimeToLiveUpdated)
        assert "id: 1" in strOutput
        assert "oldTimeToLive: 60" in strOutput
        assert "newTimeToLive: 300" in strOutput

        with patch.object(self.jsonConfigFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert str(self.jsonConfigFileTimeToLiveUpdated) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonConfigFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonConfigFileTimeToLiveUpdated.set_target_from_file, self.jsonConfigFileTimeToLiveUpdated.set_target_from_instance):
            self.jsonConfigFileTimeToLiveUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTimeToLiveUpdated.targetId == 55
            assert self.jsonConfigFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTimeToLiveUpdated.targetClassName == "CustomFile"
            assert self.jsonConfigFileTimeToLiveUpdated.targetClassId == 12
            assert self.jsonConfigFileTimeToLiveUpdated.targetClassCode == 0x120
            assert self.jsonConfigFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTimeToLiveUpdated.targetFileName == sourceFile.fileName
            assert self.jsonConfigFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonConfigFileTimeToLiveUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonConfigFileTimeToLiveUpdated.targetId == 55
            assert self.jsonConfigFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileTimeToLiveUpdated.lock()
        assert self.jsonConfigFileTimeToLiveUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonConfigFileTimeToLiveUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonConfigFileTimeToLiveUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.json"
        assert data["targetFileName"] == "report.json"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonConfigFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.json"
        assert rebuilt.targetFileName == "report.json"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonConfigFileTimeToLiveUpdated.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "object",
            "targetJsonLength": 2,
            "targetConfigIsValid": True,
            "targetConfigFormat": "json",
            "targetConfigIsComplete": True,
            "targetFilePath": "data/updated.json",
            "targetFileName": "updated.json",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonConfigFileTimeToLiveUpdated.targetFilePath == "data/updated.json"
        assert self.jsonConfigFileTimeToLiveUpdated.targetFileName == "updated.json"
        assert self.jsonConfigFileTimeToLiveUpdated.targetFileSize == 88
        assert self.jsonConfigFileTimeToLiveUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonConfigFileTimeToLiveUpdated.targetId == 43
        assert self.jsonConfigFileTimeToLiveUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonConfigFileTimeToLiveUpdated(
            oldTimeToLive=1,
            newTimeToLive=1,
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetConfigIsValid=True,
            targetConfigFormat="_identity",
            targetConfigIsComplete=True,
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
            event="json config file time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveUpdated_identity",
            description="instance of json config file time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json config file time to live updated event_identity",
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
                JsonConfigFileTimeToLiveUpdated.__init_from_dict__(instance.to_dict()),
                JsonConfigFileTimeToLiveUpdated.__init_from_json__(instance.to_json()),
                JsonConfigFileTimeToLiveUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, FileEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, FileTimeToLiveUpdated)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, JsonFileEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, JsonFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, JsonFileTimeToLiveUpdated)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, ConfigFileEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, ConfigFileLifeCycleEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, ConfigFileTimeToLiveUpdated)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileTimeToLiveUpdated, JsonConfigFileLifeCycleEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileTimeToLiveUpdated.set_target_from_file, self.jsonConfigFileTimeToLiveUpdated.set_target_from_instance):
            self.jsonConfigFileTimeToLiveUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTimeToLiveUpdated.targetJsonIsValid == True
            assert self.jsonConfigFileTimeToLiveUpdated.targetJsonRootType == "object"
            assert self.jsonConfigFileTimeToLiveUpdated.targetJsonLength == 2

            checksum = self.jsonConfigFileTimeToLiveUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileTimeToLiveUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileTimeToLiveUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileTimeToLiveUpdated, attrName, newValue)
            assert getattr(self.jsonConfigFileTimeToLiveUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileTimeToLiveUpdated, attrName, badValue)

            assert getattr(self.jsonConfigFileTimeToLiveUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileTimeToLiveUpdated, attrName)
            assert getattr(self.jsonConfigFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileTimeToLiveUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.jsonConfigFileTimeToLiveUpdated.to_dict() == {}
            assert str(self.jsonConfigFileTimeToLiveUpdated) == "class not conform"

            setattr(self.jsonConfigFileTimeToLiveUpdated, f"_{attrName}", goodValue)
            assert self.jsonConfigFileTimeToLiveUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileTimeToLiveUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileTimeToLiveUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileTimeToLiveUpdated
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileTimeToLiveUpdated.set_target_from_file, self.jsonConfigFileTimeToLiveUpdated.set_target_from_instance):
            self.jsonConfigFileTimeToLiveUpdated.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileTimeToLiveUpdated.targetConfigIsValid == True
            assert self.jsonConfigFileTimeToLiveUpdated.targetConfigFormat == "json"
            assert self.jsonConfigFileTimeToLiveUpdated.targetConfigIsComplete == True

            checksum = self.jsonConfigFileTimeToLiveUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileTimeToLiveUpdated.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileTimeToLiveUpdated()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveUpdated(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveUpdated(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileTimeToLiveUpdated(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileTimeToLiveUpdated, attrName, newValue)
            assert getattr(self.jsonConfigFileTimeToLiveUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileTimeToLiveUpdated, attrName, badValue)

            assert getattr(self.jsonConfigFileTimeToLiveUpdated, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileTimeToLiveUpdated, attrName)
            assert getattr(self.jsonConfigFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileTimeToLiveUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.jsonConfigFileTimeToLiveUpdated.to_dict() == {}
            assert str(self.jsonConfigFileTimeToLiveUpdated) == "class not conform"

            setattr(self.jsonConfigFileTimeToLiveUpdated, f"_{attrName}", goodValue)
            assert self.jsonConfigFileTimeToLiveUpdated.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileTimeToLiveUpdated.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileTimeToLiveUpdated.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileTimeToLiveUpdated
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileTimeToLiveUpdated.to_dict()
        checksum = self.jsonConfigFileTimeToLiveUpdated.checksum

        assert self.jsonConfigFileTimeToLiveUpdated.update("not_a_dict") == False
        assert self.jsonConfigFileTimeToLiveUpdated.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileTimeToLiveUpdated.from_dict("not_a_dict") == False
        assert self.jsonConfigFileTimeToLiveUpdated.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileTimeToLiveUpdated.checksum == checksum

        with mock.patch.object(JsonFileTimeToLiveUpdated, "to_dict", return_value=False):
            assert self.jsonConfigFileTimeToLiveUpdated.to_dict() == {}
        with mock.patch.object(JsonFileTimeToLiveUpdated, "from_dict", return_value=False):
            assert self.jsonConfigFileTimeToLiveUpdated.from_dict(data) == False
        with mock.patch.object(JsonFileTimeToLiveUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileTimeToLiveUpdated.check_attributes_conformity() == False

        self.jsonConfigFileTimeToLiveUpdated.lock()
        assert self.jsonConfigFileTimeToLiveUpdated.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileTimeToLiveUpdated.from_dict(data) == False