"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileTimeToLiveResetted import *

class Test_jsonLogFileTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the JsonLogFileTimeToLiveResetted

            attribute:
                jsonLogFileTimeToLiveResetted: class to test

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
        self.jsonLogFileTimeToLiveResetted = JsonLogFileTimeToLiveResetted(
            id=1,
            oldTimeToLive=120,
            newTimeToLive=120,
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
            event="json log file time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileTimeToLiveResetted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileTimeToLiveResetted",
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
        assert isinstance(self.jsonLogFileTimeToLiveResetted, JsonLogFileTimeToLiveResetted)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, ClassEvent)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, Event)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, MainClass)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, Exception)

        assert self.jsonLogFileTimeToLiveResetted.id == 1
        assert self.jsonLogFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.jsonLogFileTimeToLiveResetted.newTimeToLive == 120
        assert self.jsonLogFileTimeToLiveResetted.targetFilePath == "data/report.log"
        assert self.jsonLogFileTimeToLiveResetted.targetFileName == "report.log"
        assert self.jsonLogFileTimeToLiveResetted.targetFileSize == 100
        assert self.jsonLogFileTimeToLiveResetted.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileTimeToLiveResetted.targetId == 42
        assert self.jsonLogFileTimeToLiveResetted.eventType == "jsonLogFileLifeCycleEvent"
        assert self.jsonLogFileTimeToLiveResetted.event == "json log file time to live resetted"
        assert self.jsonLogFileTimeToLiveResetted.classType == "JsonLogFileTimeToLiveResetted"
        assert self.jsonLogFileTimeToLiveResetted.className == "JsonLogFileTimeToLiveResetted"
        assert self.jsonLogFileTimeToLiveResetted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileTimeToLiveResetted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileLifeCycleEvent"
        assert defaultEvt.event == "json log file time to live resetted"
        assert defaultEvt.classType == "JsonLogFileTimeToLiveResetted"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileTimeToLiveResetted):
            raise defaultEvt
        with self.assertRaises(FileTimeToLiveUpdated):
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
            JsonLogFileTimeToLiveResetted(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveResetted(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveResetted(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileTimeToLiveResetted.to_dict()
        createdEvent = JsonLogFileTimeToLiveResetted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert isinstance(createdEvent, FileLifeCycleEvent)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileTimeToLiveResetted.__init_from_dict__({"oldTimeToLive": 120})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileTimeToLiveResetted.to_json()
        createdEvent = JsonLogFileTimeToLiveResetted.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileTimeToLiveResetted.__init_from_json__(json.dumps({"oldTimeToLive": 120}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileTimeToLiveResetted.to_bytes()
        createdEvent = JsonLogFileTimeToLiveResetted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileTimeToLiveResetted)
        assert isinstance(createdEvent, FileTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileTimeToLiveResetted.__init_from_bytes__(json.dumps({"oldTimeToLive": 120}).encode(BYTES_ENCODING))

    ###methods###
    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = JsonLogFile(id=77, className="SessionToken", classId=14, classCode=0x140, timeToLive=3600)
        assert self.jsonLogFileTimeToLiveResetted.set_target_from_instance(targetObj) == True
        assert self.jsonLogFileTimeToLiveResetted.targetId == 77
        assert self.jsonLogFileTimeToLiveResetted.targetClassUuid == targetObj.uuid
        assert self.jsonLogFileTimeToLiveResetted.targetClassName == "SessionToken"
        assert self.jsonLogFileTimeToLiveResetted.oldTimeToLive == 3600
        assert self.jsonLogFileTimeToLiveResetted.newTimeToLive == 3600

        assert self.jsonLogFileTimeToLiveResetted.set_target_from_instance("not_a_mainclass") == False

        self.jsonLogFileTimeToLiveResetted._readOnly = True
        assert self.jsonLogFileTimeToLiveResetted.set_target_from_instance(targetObj) == False
        self.jsonLogFileTimeToLiveResetted._readOnly = False


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = JsonLogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__,
            timeToLive=3600
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.jsonLogFileTimeToLiveResetted.set_target_from_file, self.jsonLogFileTimeToLiveResetted.set_target_from_instance):
            self.jsonLogFileTimeToLiveResetted.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTimeToLiveResetted.targetId == 55
            assert self.jsonLogFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTimeToLiveResetted.targetClassName == "CustomFile"
            assert self.jsonLogFileTimeToLiveResetted.targetClassId == 12
            assert self.jsonLogFileTimeToLiveResetted.targetClassCode == 0x120
            assert self.jsonLogFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTimeToLiveResetted.targetFileName == sourceFile.fileName
            assert self.jsonLogFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileTimeToLiveResetted.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileTimeToLiveResetted.targetId == 55
            assert self.jsonLogFileTimeToLiveResetted.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileTimeToLiveResetted.oldTimeToLive == 3600
            assert self.jsonLogFileTimeToLiveResetted.newTimeToLive == 3600

        self.jsonLogFileTimeToLiveResetted.lock()
        assert self.jsonLogFileTimeToLiveResetted.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileTimeToLiveResetted.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileTimeToLiveResetted.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileTimeToLiveResetted.update({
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
        assert self.jsonLogFileTimeToLiveResetted.targetFilePath == "data/updated.log"
        assert self.jsonLogFileTimeToLiveResetted.targetFileName == "updated.log"
        assert self.jsonLogFileTimeToLiveResetted.targetFileSize == 88
        assert self.jsonLogFileTimeToLiveResetted.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileTimeToLiveResetted.targetId == 43
        assert self.jsonLogFileTimeToLiveResetted.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileTimeToLiveResetted(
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
            event="json log file time to live resetted_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTimeToLiveResetted_identity",
            description="instance of json log file time to live resetted event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTimeToLiveResetted_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file time to live resetted event_identity",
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
                JsonLogFileTimeToLiveResetted.__init_from_dict__(instance.to_dict()),
                JsonLogFileTimeToLiveResetted.__init_from_json__(instance.to_json()),
                JsonLogFileTimeToLiveResetted.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileTimeToLiveResetted, FileEvent)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, FileLifeCycleEvent)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, FileTimeToLiveUpdated)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, FileTimeToLiveResetted)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, JsonFileEvent)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, JsonFileLifeCycleEvent)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, JsonFileTimeToLiveUpdated)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, JsonFileTimeToLiveResetted)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, LogFileEvent)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, LogFileLifeCycleEvent)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, LogFileTimeToLiveUpdated)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, LogFileTimeToLiveResetted)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, JsonLogFileLifeCycleEvent)
        assert isinstance(self.jsonLogFileTimeToLiveResetted, JsonLogFileTimeToLiveUpdated)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileTimeToLiveResetted.set_target_from_file, self.jsonLogFileTimeToLiveResetted.set_target_from_instance):
            self.jsonLogFileTimeToLiveResetted.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTimeToLiveResetted.targetJsonIsValid == True
            assert self.jsonLogFileTimeToLiveResetted.targetJsonRootType == "lines"
            assert self.jsonLogFileTimeToLiveResetted.targetJsonLength == 2

            checksum = self.jsonLogFileTimeToLiveResetted.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileTimeToLiveResetted.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileTimeToLiveResetted()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveResetted(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveResetted(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveResetted(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileTimeToLiveResetted, attrName, newValue)
            assert getattr(self.jsonLogFileTimeToLiveResetted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileTimeToLiveResetted, attrName, badValue)

            assert getattr(self.jsonLogFileTimeToLiveResetted, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileTimeToLiveResetted, attrName)
            assert getattr(self.jsonLogFileTimeToLiveResetted, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileTimeToLiveResetted, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileTimeToLiveResetted, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileTimeToLiveResetted.check_attributes_conformity() == False
            assert self.jsonLogFileTimeToLiveResetted.to_dict() == {}
            assert str(self.jsonLogFileTimeToLiveResetted) == "class not conform"

            setattr(self.jsonLogFileTimeToLiveResetted, f"_{attrName}", goodValue)
            assert self.jsonLogFileTimeToLiveResetted.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileTimeToLiveResetted.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileTimeToLiveResetted.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileTimeToLiveResetted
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

        for setTarget in (self.jsonLogFileTimeToLiveResetted.set_target_from_file, self.jsonLogFileTimeToLiveResetted.set_target_from_instance):
            self.jsonLogFileTimeToLiveResetted.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTimeToLiveResetted.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTimeToLiveResetted.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTimeToLiveResetted.targetLogIsValid == True
            assert self.jsonLogFileTimeToLiveResetted.targetLogEntryCount == 2
            assert self.jsonLogFileTimeToLiveResetted.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileTimeToLiveResetted.targetLogIsValid == False
            assert self.jsonLogFileTimeToLiveResetted.targetLogEntryCount == 2
            assert self.jsonLogFileTimeToLiveResetted.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileTimeToLiveResetted.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileTimeToLiveResetted.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileTimeToLiveResetted()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveResetted(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveResetted(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileTimeToLiveResetted(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileTimeToLiveResetted, attrName, newValue)
            assert getattr(self.jsonLogFileTimeToLiveResetted, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileTimeToLiveResetted, attrName, badValue)

            assert getattr(self.jsonLogFileTimeToLiveResetted, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileTimeToLiveResetted, attrName)
            assert getattr(self.jsonLogFileTimeToLiveResetted, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileTimeToLiveResetted, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileTimeToLiveResetted, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileTimeToLiveResetted.check_attributes_conformity() == False
            assert self.jsonLogFileTimeToLiveResetted.to_dict() == {}
            assert str(self.jsonLogFileTimeToLiveResetted) == "class not conform"

            setattr(self.jsonLogFileTimeToLiveResetted, f"_{attrName}", goodValue)
            assert self.jsonLogFileTimeToLiveResetted.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileTimeToLiveResetted.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileTimeToLiveResetted.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileTimeToLiveResetted(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileTimeToLiveResetted
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileTimeToLiveResetted.to_dict()
        checksum = self.jsonLogFileTimeToLiveResetted.checksum

        assert self.jsonLogFileTimeToLiveResetted.update("not_a_dict") == False
        assert self.jsonLogFileTimeToLiveResetted.update({"unknownKey": 1}) == False
        assert self.jsonLogFileTimeToLiveResetted.from_dict("not_a_dict") == False
        assert self.jsonLogFileTimeToLiveResetted.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileTimeToLiveResetted.checksum == checksum

        with mock.patch.object(JsonFileTimeToLiveResetted, "to_dict", return_value=False):
            assert self.jsonLogFileTimeToLiveResetted.to_dict() == {}
        with mock.patch.object(JsonFileTimeToLiveResetted, "from_dict", return_value=False):
            assert self.jsonLogFileTimeToLiveResetted.from_dict(data) == False
        with mock.patch.object(JsonFileTimeToLiveResetted, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileTimeToLiveResetted.check_attributes_conformity() == False

        self.jsonLogFileTimeToLiveResetted.lock()
        assert self.jsonLogFileTimeToLiveResetted.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileTimeToLiveResetted.from_dict(data) == False


    def test_set_target_from_json_file_with_timeToLive(self):
        assert self.jsonLogFileTimeToLiveResetted.set_target_from_file(JsonLogFile(id=2, timeToLive=120)) == True
        assert self.jsonLogFileTimeToLiveResetted.oldTimeToLive == 120
        assert self.jsonLogFileTimeToLiveResetted.newTimeToLive == 120