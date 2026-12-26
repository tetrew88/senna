"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagsUpdated import *

class Test_jsonLogFileTagsUpdated_u(unittest.TestCase):
    """
        testing class of the JsonLogFileTagsUpdated

            attribute:
                jsonLogFileTagsUpdated: class to test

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
        self.jsonLogFileTagsUpdated = JsonLogFileTagsUpdated(
            id=1,
            tagAction="updated",
            targetTag="production",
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
            eventType="jsonLogFileTagsEvent",
            event="json log file tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileTagsUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileTagsUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagsUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileTagsUpdated, JsonLogFileTagsUpdated)
        assert isinstance(self.jsonLogFileTagsUpdated, FileTagsEvent)
        assert isinstance(self.jsonLogFileTagsUpdated, ClassTagsEvent)
        assert isinstance(self.jsonLogFileTagsUpdated, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileTagsUpdated, ClassEvent)
        assert isinstance(self.jsonLogFileTagsUpdated, Event)
        assert isinstance(self.jsonLogFileTagsUpdated, MainClass)
        assert isinstance(self.jsonLogFileTagsUpdated, Exception)

        assert self.jsonLogFileTagsUpdated.id == 1
        assert self.jsonLogFileTagsUpdated.tagAction == "updated"
        assert self.jsonLogFileTagsUpdated.targetTag == "production"
        assert self.jsonLogFileTagsUpdated.targetFilePath == "data/report.log"
        assert self.jsonLogFileTagsUpdated.targetFileName == "report.log"
        assert self.jsonLogFileTagsUpdated.targetFileSize == 100
        assert self.jsonLogFileTagsUpdated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileTagsUpdated.targetId == 42
        assert self.jsonLogFileTagsUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileTagsUpdated.eventType == "jsonLogFileTagsEvent"
        assert self.jsonLogFileTagsUpdated.event == "json log file tags updated"
        assert self.jsonLogFileTagsUpdated.classType == "JsonLogFileTagsUpdated"
        assert self.jsonLogFileTagsUpdated.className == "JsonLogFileTagsUpdated"
        assert self.jsonLogFileTagsUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileTagsUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.tagAction == "updated"
        assert defaultEvt.targetTag == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "jsonLogFileTagsEvent"
        assert defaultEvt.event == "json log file tags updated"
        assert defaultEvt.classType == "JsonLogFileTagsUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileTagsUpdated):
            raise defaultEvt
        with self.assertRaises(FileTagsEvent):
            raise defaultEvt
        with self.assertRaises(ClassTagsEvent):
            raise defaultEvt
        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonLogFileTagsUpdated(tagAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileTagsUpdated(targetTag=123)
        with self.assertRaises(TypeError):
            JsonLogFileTagsUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileTagsUpdated.to_dict()
        createdEvent = JsonLogFileTagsUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileTagsUpdated)
        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTagsUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileTagsUpdated.__init_from_dict__({"tagAction": "updated"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileTagsUpdated.to_json()
        createdEvent = JsonLogFileTagsUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileTagsUpdated)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTagsUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileTagsUpdated.__init_from_json__(json.dumps({"tagAction": "updated"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileTagsUpdated.to_bytes()
        createdEvent = JsonLogFileTagsUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileTagsUpdated)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTagsUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileTagsUpdated.__init_from_bytes__(json.dumps({"tagAction": "updated"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileTagsUpdated.set_target_from_file, self.jsonLogFileTagsUpdated.set_target_from_instance):
            self.jsonLogFileTagsUpdated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTagsUpdated.targetId == 55
            assert self.jsonLogFileTagsUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTagsUpdated.targetClassName == "CustomFile"
            assert self.jsonLogFileTagsUpdated.targetClassId == 12
            assert self.jsonLogFileTagsUpdated.targetClassCode == 0x120
            assert self.jsonLogFileTagsUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTagsUpdated.targetFileName == sourceFile.fileName
            assert self.jsonLogFileTagsUpdated.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileTagsUpdated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileTagsUpdated.targetId == 55
            assert self.jsonLogFileTagsUpdated.targetFileSize == sourceFile.fileSize

        self.jsonLogFileTagsUpdated.lock()
        assert self.jsonLogFileTagsUpdated.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileTagsUpdated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileTagsUpdated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileTagsUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileTagsUpdated.update({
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
        assert self.jsonLogFileTagsUpdated.targetFilePath == "data/updated.log"
        assert self.jsonLogFileTagsUpdated.targetFileName == "updated.log"
        assert self.jsonLogFileTagsUpdated.targetFileSize == 88
        assert self.jsonLogFileTagsUpdated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileTagsUpdated.targetId == 43
        assert self.jsonLogFileTagsUpdated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileTagsUpdated(
            targetTag="_identity",
            tagAction="updated_identity",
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
            eventType="fileTagsEvent_identity",
            event="json log file tags updated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagsUpdated_identity",
            description="instance of json log file tags updated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagsUpdated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file tags updated event_identity",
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
                JsonLogFileTagsUpdated.__init_from_dict__(instance.to_dict()),
                JsonLogFileTagsUpdated.__init_from_json__(instance.to_json()),
                JsonLogFileTagsUpdated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileTagsUpdated, FileEvent)
        assert isinstance(self.jsonLogFileTagsUpdated, FileTagsEvent)
        assert isinstance(self.jsonLogFileTagsUpdated, FileTagsUpdated)
        assert isinstance(self.jsonLogFileTagsUpdated, JsonFileEvent)
        assert isinstance(self.jsonLogFileTagsUpdated, JsonFileTagsEvent)
        assert isinstance(self.jsonLogFileTagsUpdated, JsonFileTagsUpdated)
        assert isinstance(self.jsonLogFileTagsUpdated, LogFileEvent)
        assert isinstance(self.jsonLogFileTagsUpdated, LogFileTagsEvent)
        assert isinstance(self.jsonLogFileTagsUpdated, LogFileTagsUpdated)
        assert isinstance(self.jsonLogFileTagsUpdated, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileTagsUpdated, JsonLogFileTagsEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileTagsUpdated.set_target_from_file, self.jsonLogFileTagsUpdated.set_target_from_instance):
            self.jsonLogFileTagsUpdated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTagsUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTagsUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTagsUpdated.targetJsonIsValid == True
            assert self.jsonLogFileTagsUpdated.targetJsonRootType == "lines"
            assert self.jsonLogFileTagsUpdated.targetJsonLength == 2

            checksum = self.jsonLogFileTagsUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileTagsUpdated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileTagsUpdated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileTagsUpdated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileTagsUpdated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileTagsUpdated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileTagsUpdated, attrName, newValue)
            assert getattr(self.jsonLogFileTagsUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileTagsUpdated, attrName, badValue)

            assert getattr(self.jsonLogFileTagsUpdated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileTagsUpdated, attrName)
            assert getattr(self.jsonLogFileTagsUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileTagsUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileTagsUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileTagsUpdated.check_attributes_conformity() == False
            assert self.jsonLogFileTagsUpdated.to_dict() == {}
            assert str(self.jsonLogFileTagsUpdated) == "class not conform"

            setattr(self.jsonLogFileTagsUpdated, f"_{attrName}", goodValue)
            assert self.jsonLogFileTagsUpdated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileTagsUpdated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileTagsUpdated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileTagsUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileTagsUpdated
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

        for setTarget in (self.jsonLogFileTagsUpdated.set_target_from_file, self.jsonLogFileTagsUpdated.set_target_from_instance):
            self.jsonLogFileTagsUpdated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTagsUpdated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTagsUpdated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTagsUpdated.targetLogIsValid == True
            assert self.jsonLogFileTagsUpdated.targetLogEntryCount == 2
            assert self.jsonLogFileTagsUpdated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileTagsUpdated.targetLogIsValid == False
            assert self.jsonLogFileTagsUpdated.targetLogEntryCount == 2
            assert self.jsonLogFileTagsUpdated.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileTagsUpdated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileTagsUpdated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileTagsUpdated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileTagsUpdated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileTagsUpdated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileTagsUpdated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileTagsUpdated, attrName, newValue)
            assert getattr(self.jsonLogFileTagsUpdated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileTagsUpdated, attrName, badValue)

            assert getattr(self.jsonLogFileTagsUpdated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileTagsUpdated, attrName)
            assert getattr(self.jsonLogFileTagsUpdated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileTagsUpdated, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileTagsUpdated, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileTagsUpdated.check_attributes_conformity() == False
            assert self.jsonLogFileTagsUpdated.to_dict() == {}
            assert str(self.jsonLogFileTagsUpdated) == "class not conform"

            setattr(self.jsonLogFileTagsUpdated, f"_{attrName}", goodValue)
            assert self.jsonLogFileTagsUpdated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileTagsUpdated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileTagsUpdated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileTagsUpdated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileTagsUpdated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileTagsUpdated.to_dict()
        checksum = self.jsonLogFileTagsUpdated.checksum

        assert self.jsonLogFileTagsUpdated.update("not_a_dict") == False
        assert self.jsonLogFileTagsUpdated.update({"unknownKey": 1}) == False
        assert self.jsonLogFileTagsUpdated.from_dict("not_a_dict") == False
        assert self.jsonLogFileTagsUpdated.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileTagsUpdated.checksum == checksum

        with mock.patch.object(JsonFileTagsUpdated, "to_dict", return_value=False):
            assert self.jsonLogFileTagsUpdated.to_dict() == {}
        with mock.patch.object(JsonFileTagsUpdated, "from_dict", return_value=False):
            assert self.jsonLogFileTagsUpdated.from_dict(data) == False
        with mock.patch.object(JsonFileTagsUpdated, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileTagsUpdated.check_attributes_conformity() == False

        self.jsonLogFileTagsUpdated.lock()
        assert self.jsonLogFileTagsUpdated.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileTagsUpdated.from_dict(data) == False