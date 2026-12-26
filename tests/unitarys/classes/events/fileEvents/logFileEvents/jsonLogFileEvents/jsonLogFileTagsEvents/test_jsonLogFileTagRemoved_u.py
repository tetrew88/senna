"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileTagsEvents.jsonLogFileTagRemoved import *

class Test_jsonLogFileTagRemoved_u(unittest.TestCase):
    """
        testing class of the JsonLogFileTagRemoved

            attribute:
                jsonLogFileTagRemoved: class to test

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
        self.jsonLogFileTagRemoved = JsonLogFileTagRemoved(
            id=1,
            targetTag="deprecated_tag",
            tagAction="removed",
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
            eventType="jsonLogFileTagRemoved",
            event="json log file tag removed",
            subEvent="tagRemoved",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileTagRemoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileTagRemovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileTagRemoved, JsonLogFileTagRemoved)
        assert isinstance(self.jsonLogFileTagRemoved, FileTagsEvent)
        assert isinstance(self.jsonLogFileTagRemoved, ClassTagsEvent)
        assert isinstance(self.jsonLogFileTagRemoved, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileTagRemoved, ClassEvent)
        assert isinstance(self.jsonLogFileTagRemoved, Event)
        assert isinstance(self.jsonLogFileTagRemoved, MainClass)
        assert isinstance(self.jsonLogFileTagRemoved, Exception)

        assert self.jsonLogFileTagRemoved.id == 1
        assert self.jsonLogFileTagRemoved.targetTag == "deprecated_tag"
        assert self.jsonLogFileTagRemoved.tagAction == "removed"
        assert self.jsonLogFileTagRemoved.targetFilePath == "data/report.log"
        assert self.jsonLogFileTagRemoved.targetFileName == "report.log"
        assert self.jsonLogFileTagRemoved.targetFileSize == 100
        assert self.jsonLogFileTagRemoved.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileTagRemoved.targetId == 42
        assert self.jsonLogFileTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileTagRemoved.targetClassName == "TestTargetFile"
        assert self.jsonLogFileTagRemoved.targetClassId == 10
        assert self.jsonLogFileTagRemoved.targetClassCode == 0x100
        assert self.jsonLogFileTagRemoved.eventType == "jsonLogFileTagRemoved"
        assert self.jsonLogFileTagRemoved.event == "json log file tag removed"
        assert self.jsonLogFileTagRemoved.classType == "JsonLogFileTagRemoved"
        assert self.jsonLogFileTagRemoved.className == "JsonLogFileTagRemoved"
        assert self.jsonLogFileTagRemoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileTagRemoved = JsonLogFileTagRemoved(readOnly=False)
        assert defaultFileTagRemoved.id == 0
        assert defaultFileTagRemoved.targetTag == ""
        assert defaultFileTagRemoved.tagAction == "removed"
        assert defaultFileTagRemoved.targetId == 0
        assert defaultFileTagRemoved.targetClassUuid == ""
        assert defaultFileTagRemoved.eventType == "jsonLogFileTagsEvent"
        assert defaultFileTagRemoved.event == "json log file tag removed"
        assert defaultFileTagRemoved.classType == "JsonLogFileTagRemoved"
        assert defaultFileTagRemoved.className == "JsonLogFileTagRemoved"
        assert defaultFileTagRemoved.isConform == True

        with self.assertRaises(JsonLogFileTagRemoved):
            raise defaultFileTagRemoved

        with self.assertRaises(FileTagsEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(ClassTagsEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(JsonLogFileEvent):
            raise defaultFileTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultFileTagRemoved

        with self.assertRaises(Event):
            raise defaultFileTagRemoved

        with self.assertRaises(TypeError):
            JsonLogFileTagRemoved(targetTag=123)
        with self.assertRaises(TypeError):
            JsonLogFileTagRemoved(tagAction=123)
        with self.assertRaises(TypeError):
            JsonLogFileTagRemoved(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileTagRemoved.to_dict()
        createdEvent = JsonLogFileTagRemoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "jsonLogFileTagRemoved"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTagRemoved.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            JsonLogFileTagRemoved.__init_from_dict__({"targetTag": "deprecated_tag"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileTagRemoved.to_json()
        createdEvent = JsonLogFileTagRemoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.jsonLogFileTagRemoved.id
        assert createdEvent.targetTag == self.jsonLogFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.jsonLogFileTagRemoved.tagAction
        assert createdEvent.targetId == self.jsonLogFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTagRemoved.__init_from_json__(False)

        with self.assertRaises(KeyError):
            JsonLogFileTagRemoved.__init_from_json__(json.dumps({"targetTag": "deprecated_tag"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileTagRemoved.to_bytes()
        createdEvent = JsonLogFileTagRemoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileTagRemoved)
        assert isinstance(createdEvent, FileTagsEvent)
        assert createdEvent.id == self.jsonLogFileTagRemoved.id
        assert createdEvent.targetTag == self.jsonLogFileTagRemoved.targetTag
        assert createdEvent.tagAction == self.jsonLogFileTagRemoved.tagAction
        assert createdEvent.targetId == self.jsonLogFileTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileTagRemoved.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            JsonLogFileTagRemoved.__init_from_bytes__(json.dumps({"targetTag": "deprecated_tag"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileTagRemoved.set_target_from_file, self.jsonLogFileTagRemoved.set_target_from_instance):
            self.jsonLogFileTagRemoved.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTagRemoved.targetId == 55
            assert self.jsonLogFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTagRemoved.targetClassName == "CustomFile"
            assert self.jsonLogFileTagRemoved.targetClassId == 12
            assert self.jsonLogFileTagRemoved.targetClassCode == 0x120
            assert self.jsonLogFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTagRemoved.targetFileName == sourceFile.fileName
            assert self.jsonLogFileTagRemoved.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileTagRemoved.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileTagRemoved.targetId == 55
            assert self.jsonLogFileTagRemoved.targetFileSize == sourceFile.fileSize

        self.jsonLogFileTagRemoved.lock()
        assert self.jsonLogFileTagRemoved.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileTagRemoved.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileTagRemoved.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileTagRemoved.update({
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
        assert self.jsonLogFileTagRemoved.targetFilePath == "data/updated.log"
        assert self.jsonLogFileTagRemoved.targetFileName == "updated.log"
        assert self.jsonLogFileTagRemoved.targetFileSize == 88
        assert self.jsonLogFileTagRemoved.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileTagRemoved.targetId == 43
        assert self.jsonLogFileTagRemoved.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileTagRemoved(
            targetTag="_identity",
            tagAction="removed_identity",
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
            event="json log file tag removed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileTagRemoved_identity",
            description="instance of json log file tag removed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileTagRemoved_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file tag removed event_identity",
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
                JsonLogFileTagRemoved.__init_from_dict__(instance.to_dict()),
                JsonLogFileTagRemoved.__init_from_json__(instance.to_json()),
                JsonLogFileTagRemoved.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileTagRemoved, FileEvent)
        assert isinstance(self.jsonLogFileTagRemoved, FileTagsEvent)
        assert isinstance(self.jsonLogFileTagRemoved, FileTagRemoved)
        assert isinstance(self.jsonLogFileTagRemoved, JsonFileEvent)
        assert isinstance(self.jsonLogFileTagRemoved, JsonFileTagsEvent)
        assert isinstance(self.jsonLogFileTagRemoved, JsonFileTagRemoved)
        assert isinstance(self.jsonLogFileTagRemoved, LogFileEvent)
        assert isinstance(self.jsonLogFileTagRemoved, LogFileTagsEvent)
        assert isinstance(self.jsonLogFileTagRemoved, LogFileTagRemoved)
        assert isinstance(self.jsonLogFileTagRemoved, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileTagRemoved, JsonLogFileTagsEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileTagRemoved.set_target_from_file, self.jsonLogFileTagRemoved.set_target_from_instance):
            self.jsonLogFileTagRemoved.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTagRemoved.targetJsonIsValid == True
            assert self.jsonLogFileTagRemoved.targetJsonRootType == "lines"
            assert self.jsonLogFileTagRemoved.targetJsonLength == 2

            checksum = self.jsonLogFileTagRemoved.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileTagRemoved.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileTagRemoved()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileTagRemoved(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileTagRemoved(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileTagRemoved(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileTagRemoved, attrName, newValue)
            assert getattr(self.jsonLogFileTagRemoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileTagRemoved, attrName, badValue)

            assert getattr(self.jsonLogFileTagRemoved, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileTagRemoved, attrName)
            assert getattr(self.jsonLogFileTagRemoved, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileTagRemoved, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileTagRemoved, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileTagRemoved.check_attributes_conformity() == False
            assert self.jsonLogFileTagRemoved.to_dict() == {}
            assert str(self.jsonLogFileTagRemoved) == "class not conform"

            setattr(self.jsonLogFileTagRemoved, f"_{attrName}", goodValue)
            assert self.jsonLogFileTagRemoved.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileTagRemoved.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileTagRemoved.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileTagRemoved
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

        for setTarget in (self.jsonLogFileTagRemoved.set_target_from_file, self.jsonLogFileTagRemoved.set_target_from_instance):
            self.jsonLogFileTagRemoved.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileTagRemoved.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileTagRemoved.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileTagRemoved.targetLogIsValid == True
            assert self.jsonLogFileTagRemoved.targetLogEntryCount == 2
            assert self.jsonLogFileTagRemoved.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileTagRemoved.targetLogIsValid == False
            assert self.jsonLogFileTagRemoved.targetLogEntryCount == 2
            assert self.jsonLogFileTagRemoved.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileTagRemoved.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileTagRemoved.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileTagRemoved()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileTagRemoved(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileTagRemoved(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileTagRemoved(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileTagRemoved, attrName, newValue)
            assert getattr(self.jsonLogFileTagRemoved, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileTagRemoved, attrName, badValue)

            assert getattr(self.jsonLogFileTagRemoved, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileTagRemoved, attrName)
            assert getattr(self.jsonLogFileTagRemoved, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileTagRemoved, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileTagRemoved, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileTagRemoved.check_attributes_conformity() == False
            assert self.jsonLogFileTagRemoved.to_dict() == {}
            assert str(self.jsonLogFileTagRemoved) == "class not conform"

            setattr(self.jsonLogFileTagRemoved, f"_{attrName}", goodValue)
            assert self.jsonLogFileTagRemoved.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileTagRemoved.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileTagRemoved.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileTagRemoved(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileTagRemoved
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileTagRemoved.to_dict()
        checksum = self.jsonLogFileTagRemoved.checksum

        assert self.jsonLogFileTagRemoved.update("not_a_dict") == False
        assert self.jsonLogFileTagRemoved.update({"unknownKey": 1}) == False
        assert self.jsonLogFileTagRemoved.from_dict("not_a_dict") == False
        assert self.jsonLogFileTagRemoved.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileTagRemoved.checksum == checksum

        with mock.patch.object(JsonFileTagRemoved, "to_dict", return_value=False):
            assert self.jsonLogFileTagRemoved.to_dict() == {}
        with mock.patch.object(JsonFileTagRemoved, "from_dict", return_value=False):
            assert self.jsonLogFileTagRemoved.from_dict(data) == False
        with mock.patch.object(JsonFileTagRemoved, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileTagRemoved.check_attributes_conformity() == False

        self.jsonLogFileTagRemoved.lock()
        assert self.jsonLogFileTagRemoved.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileTagRemoved.from_dict(data) == False