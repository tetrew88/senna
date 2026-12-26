"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileTimeToLiveUpdated import *

class Test_jsonLogFileTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the JsonLogFileTimeToLiveUpdated

            attribute:
                jsonLogFileTimeToLiveUpdated: class to test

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
        self.jsonLogFileTimeToLiveUpdated = JsonLogFileTimeToLiveUpdated(
            id=1,
            oldTimeToLive=60,
            newTimeToLive=300,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/report.log",
            targetFileName="report.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonLogFileLifeCycleEvent",
            event="json log file time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileTimeToLiveUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileTimeToLiveUpdated",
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
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, JsonLogFileTimeToLiveUpdated)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, Event)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, MainClass)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, Exception)

        assert self.jsonLogFileTimeToLiveUpdated.id == 1
        assert self.jsonLogFileTimeToLiveUpdated.oldTimeToLive == 60
        assert self.jsonLogFileTimeToLiveUpdated.newTimeToLive == 300
        assert self.jsonLogFileTimeToLiveUpdated.targetFilePath == "data/report.log"
        assert self.jsonLogFileTimeToLiveUpdated.targetFileName == "report.log"
        assert self.jsonLogFileTimeToLiveUpdated.targetFileSize == 100
        assert self.jsonLogFileTimeToLiveUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileTimeToLiveUpdated.targetId == 42
        assert self.jsonLogFileTimeToLiveUpdated.eventType == "jsonLogFileLifeCycleEvent"
        assert self.jsonLogFileTimeToLiveUpdated.classType == "JsonLogFileTimeToLiveUpdated"
        assert self.jsonLogFileTimeToLiveUpdated.className == "JsonLogFileTimeToLiveUpdated"
        assert self.jsonLogFileTimeToLiveUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileTimeToLiveUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileLifeCycleEvent"
        assert defaultEvt.event == "json log file time to live updated"
        assert defaultEvt.classType == "JsonLogFileTimeToLiveUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(FileLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveUpdated(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveUpdated(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveUpdated(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileTimeToLiveUpdated.to_dict()
        createdEvent = JsonLogFileTimeToLiveUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileTimeToLiveUpdated.__init_from_dict__({"oldTimeToLive": 60})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileTimeToLiveUpdated.to_json()
        createdEvent = JsonLogFileTimeToLiveUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileTimeToLiveUpdated.__init_from_json__(json.dumps({"oldTimeToLive": 60}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileTimeToLiveUpdated.to_bytes()
        createdEvent = JsonLogFileTimeToLiveUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 60
        assert createdEvent.newTimeToLive == 300
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileTimeToLiveUpdated.__init_from_bytes__(json.dumps({"oldTimeToLive": 60}).encode(BYTES_ENCODING))

    ###properties###
    def test_oldTimeToLive(self):
        assert self.jsonLogFileTimeToLiveUpdated.oldTimeToLive == 60

    def test_oldTimeToLive_setter(self):
        self.jsonLogFileTimeToLiveUpdated.oldTimeToLive = 120
        assert self.jsonLogFileTimeToLiveUpdated.oldTimeToLive == 120

        self.jsonLogFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileTimeToLiveUpdated.oldTimeToLive = 240
        self.jsonLogFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileTimeToLiveUpdated.oldTimeToLive = "invalid"

    def test_newTimeToLive(self):
        assert self.jsonLogFileTimeToLiveUpdated.newTimeToLive == 300

    def test_newTimeToLive_setter(self):
        self.jsonLogFileTimeToLiveUpdated.newTimeToLive = 600
        assert self.jsonLogFileTimeToLiveUpdated.newTimeToLive == 600

        self.jsonLogFileTimeToLiveUpdated._readOnly = True
        with self.assertRaises(PermissionError):
            self.jsonLogFileTimeToLiveUpdated.newTimeToLive = 900
        self.jsonLogFileTimeToLiveUpdated._readOnly = False

        with self.assertRaises(TypeError):
            self.jsonLogFileTimeToLiveUpdated.newTimeToLive = "invalid"

    ###methods###
    """check methods"""
    def test_check_oldTimeToLive_conformity(self):
        assert self.jsonLogFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == True
        with mock.patch.object(self.jsonLogFileTimeToLiveUpdated, "_oldTimeToLive", new="bad"):
            assert self.jsonLogFileTimeToLiveUpdated.check_oldTimeToLive_conformity() == False

    def test_check_newTimeToLive_conformity(self):
        assert self.jsonLogFileTimeToLiveUpdated.check_newTimeToLive_conformity() == True
        with mock.patch.object(self.jsonLogFileTimeToLiveUpdated, "_newTimeToLive", new="bad"):
            assert self.jsonLogFileTimeToLiveUpdated.check_newTimeToLive_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.jsonLogFileTimeToLiveUpdated.check_attributes_conformity() == True

        with patch.object(FileLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.jsonLogFileTimeToLiveUpdated.check_attributes_conformity() == False

        with patch.object(self.jsonLogFileTimeToLiveUpdated, 'check_oldTimeToLive_conformity', return_value=False):
            assert self.jsonLogFileTimeToLiveUpdated.check_attributes_conformity() == False

    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "oldTimeToLive": 100,
            "newTimeToLive": 500,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.jsonLogFileTimeToLiveUpdated.update(updateData) == True
        assert self.jsonLogFileTimeToLiveUpdated.id == 99
        assert self.jsonLogFileTimeToLiveUpdated.oldTimeToLive == 100
        assert self.jsonLogFileTimeToLiveUpdated.newTimeToLive == 500
        assert self.jsonLogFileTimeToLiveUpdated.targetId == 88

        assert self.jsonLogFileTimeToLiveUpdated.update(False) == False
        assert self.jsonLogFileTimeToLiveUpdated.update({"unknownOnly": 123}) == False

        self.jsonLogFileTimeToLiveUpdated._readOnly = True
        assert self.jsonLogFileTimeToLiveUpdated.update(updateData) == False
        self.jsonLogFileTimeToLiveUpdated._readOnly = False

    """trans type methods"""
    def test_to_dict(self):
        data = self.jsonLogFileTimeToLiveUpdated.to_dict()
        assert data["id"] == 1
        assert data["oldTimeToLive"] == 60
        assert data["newTimeToLive"] == 300
        assert "checksum" in data

        dataNoChecksum = self.jsonLogFileTimeToLiveUpdated.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.jsonLogFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert self.jsonLogFileTimeToLiveUpdated.to_dict() == {}

    def test_from_dict(self):
        data = self.jsonLogFileTimeToLiveUpdated.to_dict()
        data["oldTimeToLive"] = 180
        data["newTimeToLive"] = 720
        assert self.jsonLogFileTimeToLiveUpdated.from_dict(data) == True
        assert self.jsonLogFileTimeToLiveUpdated.oldTimeToLive == 180
        assert self.jsonLogFileTimeToLiveUpdated.newTimeToLive == 720

        assert self.jsonLogFileTimeToLiveUpdated.from_dict(False) == False
        assert self.jsonLogFileTimeToLiveUpdated.from_dict({"bad": "dict"}) == False

        self.jsonLogFileTimeToLiveUpdated._readOnly = True
        assert self.jsonLogFileTimeToLiveUpdated.from_dict(data) == False
        self.jsonLogFileTimeToLiveUpdated._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.jsonLogFileTimeToLiveUpdated)
        assert "id: 1" in strOutput
        assert "oldTimeToLive: 60" in strOutput
        assert "newTimeToLive: 300" in strOutput

        with patch.object(self.jsonLogFileTimeToLiveUpdated, 'check_conformity', return_value=False):
            assert str(self.jsonLogFileTimeToLiveUpdated) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonLogFileTimeToLiveUpdated.set_target_from_file, self.jsonLogFileTimeToLiveUpdated.set_target_from_instance):
            self.jsonLogFileTimeToLiveUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTimeToLiveUpdated.targetId == 55
            assert self.jsonLogFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTimeToLiveUpdated.targetClassName == "CustomFile"
            assert self.jsonLogFileTimeToLiveUpdated.targetClassId == 12
            assert self.jsonLogFileTimeToLiveUpdated.targetClassCode == 0x120
            assert self.jsonLogFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTimeToLiveUpdated.targetFileName == sourceFile.fileName
            assert self.jsonLogFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileTimeToLiveUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileTimeToLiveUpdated.targetId == 55
            assert self.jsonLogFileTimeToLiveUpdated.targetFileSize == sourceFile.fileSize

        self.jsonLogFileTimeToLiveUpdated.lock()
        assert self.jsonLogFileTimeToLiveUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileTimeToLiveUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileTimeToLiveUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileTimeToLiveUpdated.update({
            "targetJsonIsValid": True,
            "targetJsonRootType": "lines",
            "targetJsonLength": 2,
            "targetLogIsValid": True,
            "targetLogEntryCount": 3,
            "targetLogDamagedLineCount": 1,
            "targetFilePath": "data/updated.log",
            "targetFileName": "updated.log",
            "targetFileSize": 88,
            "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777",
            "targetId": 43,
            "readOnly": True
        }) == True
        assert self.jsonLogFileTimeToLiveUpdated.targetFilePath == "data/updated.log"
        assert self.jsonLogFileTimeToLiveUpdated.targetFileName == "updated.log"
        assert self.jsonLogFileTimeToLiveUpdated.targetFileSize == 88
        assert self.jsonLogFileTimeToLiveUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileTimeToLiveUpdated.targetId == 43
        assert self.jsonLogFileTimeToLiveUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileTimeToLiveUpdated(
            oldTimeToLive=1,
            newTimeToLive=1,
            targetJsonIsValid=True,
            targetJsonRootType="_identity",
            targetJsonLength=1,
            targetLogIsValid=True,
            targetLogEntryCount=1,
            targetLogDamagedLineCount=1,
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
            event="json log file time to live updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveUpdated_identity",
            description="instance of json log file time to live updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file time to live updated event_identity",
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
                JsonLogFileTimeToLiveUpdated.__init_from_dict__(instance.to_dict()),
                JsonLogFileTimeToLiveUpdated.__init_from_json__(instance.to_json()),
                JsonLogFileTimeToLiveUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, FileEvent)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, FileLifeCycleEvent)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, FileTimeToLiveUpdated)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, JsonFileEvent)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, JsonFileLifeCycleEvent)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, JsonFileTimeToLiveUpdated)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, LogFileEvent)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, LogFileLifeCycleEvent)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, LogFileTimeToLiveUpdated)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileTimeToLiveUpdated, JsonLogFileLifeCycleEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileTimeToLiveUpdated.set_target_from_file, self.jsonLogFileTimeToLiveUpdated.set_target_from_instance):
            self.jsonLogFileTimeToLiveUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTimeToLiveUpdated.targetJsonIsValid == True
            assert self.jsonLogFileTimeToLiveUpdated.targetJsonRootType == "lines"
            assert self.jsonLogFileTimeToLiveUpdated.targetJsonLength == 2

            checksum = self.jsonLogFileTimeToLiveUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileTimeToLiveUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileTimeToLiveUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileTimeToLiveUpdated, attrName, newValue)
            assert getattr(self.jsonLogFileTimeToLiveUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileTimeToLiveUpdated, attrName, badValue)

            assert getattr(self.jsonLogFileTimeToLiveUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileTimeToLiveUpdated, attrName)
            assert getattr(self.jsonLogFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileTimeToLiveUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.jsonLogFileTimeToLiveUpdated.to_dict() == {}
            assert str(self.jsonLogFileTimeToLiveUpdated) == "class not conform"

            setattr(self.jsonLogFileTimeToLiveUpdated, f"_{attrName}", goodValue)
            assert self.jsonLogFileTimeToLiveUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileTimeToLiveUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileTimeToLiveUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileTimeToLiveUpdated
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = JsonLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.jsonLogFileTimeToLiveUpdated.set_target_from_file, self.jsonLogFileTimeToLiveUpdated.set_target_from_instance):
            self.jsonLogFileTimeToLiveUpdated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTimeToLiveUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTimeToLiveUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTimeToLiveUpdated.targetLogIsValid == True
            assert self.jsonLogFileTimeToLiveUpdated.targetLogEntryCount == 2
            assert self.jsonLogFileTimeToLiveUpdated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileTimeToLiveUpdated.targetLogIsValid == False
            assert self.jsonLogFileTimeToLiveUpdated.targetLogEntryCount == 2
            assert self.jsonLogFileTimeToLiveUpdated.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileTimeToLiveUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileTimeToLiveUpdated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileTimeToLiveUpdated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveUpdated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveUpdated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveUpdated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileTimeToLiveUpdated, attrName, newValue)
            assert getattr(self.jsonLogFileTimeToLiveUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileTimeToLiveUpdated, attrName, badValue)

            assert getattr(self.jsonLogFileTimeToLiveUpdated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileTimeToLiveUpdated, attrName)
            assert getattr(self.jsonLogFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileTimeToLiveUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileTimeToLiveUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.jsonLogFileTimeToLiveUpdated.to_dict() == {}
            assert str(self.jsonLogFileTimeToLiveUpdated) == "class not conform"

            setattr(self.jsonLogFileTimeToLiveUpdated, f"_{attrName}", goodValue)
            assert self.jsonLogFileTimeToLiveUpdated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileTimeToLiveUpdated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileTimeToLiveUpdated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileTimeToLiveUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileTimeToLiveUpdated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileTimeToLiveUpdated.to_dict()
        checksum = self.jsonLogFileTimeToLiveUpdated.checksum

        assert self.jsonLogFileTimeToLiveUpdated.update("not_a_dict") == False
        assert self.jsonLogFileTimeToLiveUpdated.update({"unknownKey": 1}) == False
        assert self.jsonLogFileTimeToLiveUpdated.from_dict("not_a_dict") == False
        assert self.jsonLogFileTimeToLiveUpdated.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileTimeToLiveUpdated.checksum == checksum

        with mock.patch.object(JsonFileTimeToLiveUpdated, "to_dict", return_value=False):
            assert self.jsonLogFileTimeToLiveUpdated.to_dict() == {}
        with mock.patch.object(JsonFileTimeToLiveUpdated, "from_dict", return_value=False):
            assert self.jsonLogFileTimeToLiveUpdated.from_dict(data) == False
        with mock.patch.object(JsonFileTimeToLiveUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileTimeToLiveUpdated.check_attributes_conformity() == False

        self.jsonLogFileTimeToLiveUpdated.lock()
        assert self.jsonLogFileTimeToLiveUpdated.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileTimeToLiveUpdated.from_dict(data) == False