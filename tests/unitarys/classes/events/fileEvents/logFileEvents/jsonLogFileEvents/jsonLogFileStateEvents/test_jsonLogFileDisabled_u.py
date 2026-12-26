"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileDisabled import *

class Test_jsonLogFileDisabled_u(unittest.TestCase):
    """
        testing class of the JsonLogFileDisabled

            attribute:
                jsonLogFileDisabled: class to test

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
        self.jsonLogFileDisabled = JsonLogFileDisabled(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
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
            eventType="jsonLogFileDisabled",
            event="json log file disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileDisabled",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileDisabled",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileDisabledTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileDisabled, JsonLogFileDisabled)
        assert isinstance(self.jsonLogFileDisabled, FileStateChanged)
        assert isinstance(self.jsonLogFileDisabled, FileStateEvent)
        assert isinstance(self.jsonLogFileDisabled, ClassStateEvent)
        assert isinstance(self.jsonLogFileDisabled, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileDisabled, ClassEvent)
        assert isinstance(self.jsonLogFileDisabled, Event)
        assert isinstance(self.jsonLogFileDisabled, MainClass)
        assert isinstance(self.jsonLogFileDisabled, Exception)

        assert self.jsonLogFileDisabled.id == 1
        assert self.jsonLogFileDisabled.stateName == "isActive"
        assert self.jsonLogFileDisabled.oldState == "True"
        assert self.jsonLogFileDisabled.newState == "False"
        assert self.jsonLogFileDisabled.targetFilePath == "data/report.log"
        assert self.jsonLogFileDisabled.targetFileName == "report.log"
        assert self.jsonLogFileDisabled.targetFileSize == 100
        assert self.jsonLogFileDisabled.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileDisabled.targetId == 42
        assert self.jsonLogFileDisabled.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileDisabled.targetClassName == "TestTargetFile"
        assert self.jsonLogFileDisabled.targetClassId == 10
        assert self.jsonLogFileDisabled.targetClassCode == 0x100
        assert self.jsonLogFileDisabled.eventType == "jsonLogFileDisabled"
        assert self.jsonLogFileDisabled.event == "json log file disabled"
        assert self.jsonLogFileDisabled.classType == "JsonLogFileDisabled"
        assert self.jsonLogFileDisabled.className == "JsonLogFileDisabled"
        assert self.jsonLogFileDisabled.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileDisabled = JsonLogFileDisabled(readOnly=False)
        assert defaultFileDisabled.id == 0
        assert defaultFileDisabled.stateName == "isActive"
        assert defaultFileDisabled.oldState == "True"
        assert defaultFileDisabled.newState == "False"
        assert defaultFileDisabled.targetId == 0
        assert defaultFileDisabled.targetClassUuid == ""
        assert defaultFileDisabled.eventType == "jsonLogFileStateEvent"
        assert defaultFileDisabled.event == "json log file disabled"
        assert defaultFileDisabled.classType == "JsonLogFileDisabled"
        assert defaultFileDisabled.className == "JsonLogFileDisabled"
        assert defaultFileDisabled.isConform == True

        with self.assertRaises(JsonLogFileDisabled):
            raise defaultFileDisabled
        with self.assertRaises(FileStateChanged):
            raise defaultFileDisabled
        with self.assertRaises(FileStateEvent):
            raise defaultFileDisabled
        with self.assertRaises(ClassStateEvent):
            raise defaultFileDisabled
        with self.assertRaises(JsonLogFileEvent):
            raise defaultFileDisabled
        with self.assertRaises(ClassEvent):
            raise defaultFileDisabled
        with self.assertRaises(Event):
            raise defaultFileDisabled

        with self.assertRaises(TypeError):
            JsonLogFileDisabled(stateName=123)
        with self.assertRaises(TypeError):
            JsonLogFileDisabled(oldState=123)
        with self.assertRaises(TypeError):
            JsonLogFileDisabled(newState=123)
        with self.assertRaises(TypeError):
            JsonLogFileDisabled(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileDisabled.to_dict()
        createdEvent = JsonLogFileDisabled.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileDisabled)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, JsonLogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "jsonLogFileDisabled"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileDisabled.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileDisabled.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileDisabled.to_json()
        createdEvent = JsonLogFileDisabled.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileDisabled)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonLogFileDisabled.id
        assert createdEvent.stateName == self.jsonLogFileDisabled.stateName
        assert createdEvent.oldState == self.jsonLogFileDisabled.oldState
        assert createdEvent.newState == self.jsonLogFileDisabled.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileDisabled.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileDisabled.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileDisabled.to_bytes()
        createdEvent = JsonLogFileDisabled.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileDisabled)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonLogFileDisabled.id
        assert createdEvent.stateName == self.jsonLogFileDisabled.stateName
        assert createdEvent.oldState == self.jsonLogFileDisabled.oldState
        assert createdEvent.newState == self.jsonLogFileDisabled.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileDisabled.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileDisabled.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileDisabled.set_target_from_file, self.jsonLogFileDisabled.set_target_from_instance):
            self.jsonLogFileDisabled.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileDisabled.targetId == 55
            assert self.jsonLogFileDisabled.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileDisabled.targetClassName == "CustomFile"
            assert self.jsonLogFileDisabled.targetClassId == 12
            assert self.jsonLogFileDisabled.targetClassCode == 0x120
            assert self.jsonLogFileDisabled.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileDisabled.targetFileName == sourceFile.fileName
            assert self.jsonLogFileDisabled.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileDisabled.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileDisabled.targetId == 55
            assert self.jsonLogFileDisabled.targetFileSize == sourceFile.fileSize

        self.jsonLogFileDisabled.lock()
        assert self.jsonLogFileDisabled.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileDisabled.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileDisabled.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileDisabled(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileDisabled.update({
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
        assert self.jsonLogFileDisabled.targetFilePath == "data/updated.log"
        assert self.jsonLogFileDisabled.targetFileName == "updated.log"
        assert self.jsonLogFileDisabled.targetFileSize == 88
        assert self.jsonLogFileDisabled.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileDisabled.targetId == 43
        assert self.jsonLogFileDisabled.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileDisabled(
            stateName="isActive_identity",
            oldState="True_identity",
            newState="False_identity",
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
            eventType="fileStateEvent_identity",
            event="json log file disabled_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileDisabled_identity",
            description="instance of json log file disabled event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileDisabled_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file disabled event_identity",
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
                JsonLogFileDisabled.__init_from_dict__(instance.to_dict()),
                JsonLogFileDisabled.__init_from_json__(instance.to_json()),
                JsonLogFileDisabled.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileDisabled, FileEvent)
        assert isinstance(self.jsonLogFileDisabled, FileStateEvent)
        assert isinstance(self.jsonLogFileDisabled, FileStateChanged)
        assert isinstance(self.jsonLogFileDisabled, FileDisabled)
        assert isinstance(self.jsonLogFileDisabled, JsonFileEvent)
        assert isinstance(self.jsonLogFileDisabled, JsonFileStateEvent)
        assert isinstance(self.jsonLogFileDisabled, JsonFileStateChanged)
        assert isinstance(self.jsonLogFileDisabled, JsonFileDisabled)
        assert isinstance(self.jsonLogFileDisabled, LogFileEvent)
        assert isinstance(self.jsonLogFileDisabled, LogFileStateEvent)
        assert isinstance(self.jsonLogFileDisabled, LogFileStateChanged)
        assert isinstance(self.jsonLogFileDisabled, LogFileDisabled)
        assert isinstance(self.jsonLogFileDisabled, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileDisabled, JsonLogFileStateEvent)
        assert isinstance(self.jsonLogFileDisabled, JsonLogFileStateChanged)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileDisabled.set_target_from_file, self.jsonLogFileDisabled.set_target_from_instance):
            self.jsonLogFileDisabled.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileDisabled.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileDisabled.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileDisabled.targetJsonIsValid == True
            assert self.jsonLogFileDisabled.targetJsonRootType == "lines"
            assert self.jsonLogFileDisabled.targetJsonLength == 2

            checksum = self.jsonLogFileDisabled.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileDisabled.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileDisabled()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileDisabled(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileDisabled(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileDisabled(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileDisabled, attrName, newValue)
            assert getattr(self.jsonLogFileDisabled, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileDisabled, attrName, badValue)

            assert getattr(self.jsonLogFileDisabled, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileDisabled, attrName)
            assert getattr(self.jsonLogFileDisabled, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileDisabled, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileDisabled, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileDisabled.check_attributes_conformity() == False
            assert self.jsonLogFileDisabled.to_dict() == {}
            assert str(self.jsonLogFileDisabled) == "class not conform"

            setattr(self.jsonLogFileDisabled, f"_{attrName}", goodValue)
            assert self.jsonLogFileDisabled.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileDisabled.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileDisabled.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileDisabled(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileDisabled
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

        for setTarget in (self.jsonLogFileDisabled.set_target_from_file, self.jsonLogFileDisabled.set_target_from_instance):
            self.jsonLogFileDisabled.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileDisabled.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileDisabled.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileDisabled.targetLogIsValid == True
            assert self.jsonLogFileDisabled.targetLogEntryCount == 2
            assert self.jsonLogFileDisabled.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileDisabled.targetLogIsValid == False
            assert self.jsonLogFileDisabled.targetLogEntryCount == 2
            assert self.jsonLogFileDisabled.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileDisabled.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileDisabled.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileDisabled()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileDisabled(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileDisabled(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileDisabled(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileDisabled, attrName, newValue)
            assert getattr(self.jsonLogFileDisabled, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileDisabled, attrName, badValue)

            assert getattr(self.jsonLogFileDisabled, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileDisabled, attrName)
            assert getattr(self.jsonLogFileDisabled, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileDisabled, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileDisabled, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileDisabled.check_attributes_conformity() == False
            assert self.jsonLogFileDisabled.to_dict() == {}
            assert str(self.jsonLogFileDisabled) == "class not conform"

            setattr(self.jsonLogFileDisabled, f"_{attrName}", goodValue)
            assert self.jsonLogFileDisabled.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileDisabled.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileDisabled.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileDisabled(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileDisabled
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileDisabled.to_dict()
        checksum = self.jsonLogFileDisabled.checksum

        assert self.jsonLogFileDisabled.update("not_a_dict") == False
        assert self.jsonLogFileDisabled.update({"unknownKey": 1}) == False
        assert self.jsonLogFileDisabled.from_dict("not_a_dict") == False
        assert self.jsonLogFileDisabled.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileDisabled.checksum == checksum

        with mock.patch.object(JsonFileDisabled, "to_dict", return_value=False):
            assert self.jsonLogFileDisabled.to_dict() == {}
        with mock.patch.object(JsonFileDisabled, "from_dict", return_value=False):
            assert self.jsonLogFileDisabled.from_dict(data) == False
        with mock.patch.object(JsonFileDisabled, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileDisabled.check_attributes_conformity() == False

        self.jsonLogFileDisabled.lock()
        assert self.jsonLogFileDisabled.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileDisabled.from_dict(data) == False