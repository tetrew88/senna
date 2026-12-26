"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileUnlocked import *

class Test_jsonLogFileUnlocked_u(unittest.TestCase):
    """
        testing class of the JsonLogFileUnlocked

            attribute:
                jsonLogFileUnlocked: class to test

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
        self.jsonLogFileUnlocked = JsonLogFileUnlocked(
            id=1,
            stateName="readOnly",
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
            eventType="jsonLogFileUnlocked",
            event="json log file unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileUnlocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileUnlocked",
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
        assert isinstance(self.jsonLogFileUnlocked, JsonLogFileUnlocked)
        assert isinstance(self.jsonLogFileUnlocked, FileStateChanged)
        assert isinstance(self.jsonLogFileUnlocked, FileStateEvent)
        assert isinstance(self.jsonLogFileUnlocked, ClassStateEvent)
        assert isinstance(self.jsonLogFileUnlocked, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileUnlocked, ClassEvent)
        assert isinstance(self.jsonLogFileUnlocked, Event)
        assert isinstance(self.jsonLogFileUnlocked, MainClass)
        assert isinstance(self.jsonLogFileUnlocked, Exception)

        assert self.jsonLogFileUnlocked.id == 1
        assert self.jsonLogFileUnlocked.stateName == "readOnly"
        assert self.jsonLogFileUnlocked.oldState == "True"
        assert self.jsonLogFileUnlocked.newState == "False"
        assert self.jsonLogFileUnlocked.targetFilePath == "data/report.log"
        assert self.jsonLogFileUnlocked.targetFileName == "report.log"
        assert self.jsonLogFileUnlocked.targetFileSize == 100
        assert self.jsonLogFileUnlocked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileUnlocked.targetId == 42
        assert self.jsonLogFileUnlocked.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileUnlocked.targetClassName == "TestTargetFile"
        assert self.jsonLogFileUnlocked.targetClassId == 10
        assert self.jsonLogFileUnlocked.targetClassCode == 0x100
        assert self.jsonLogFileUnlocked.eventType == "jsonLogFileUnlocked"
        assert self.jsonLogFileUnlocked.event == "json log file unlocked"
        assert self.jsonLogFileUnlocked.classType == "JsonLogFileUnlocked"
        assert self.jsonLogFileUnlocked.className == "JsonLogFileUnlocked"
        assert self.jsonLogFileUnlocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileUnlocked = JsonLogFileUnlocked(readOnly=False)
        assert defaultFileUnlocked.id == 0
        assert defaultFileUnlocked.stateName == "readOnly"
        assert defaultFileUnlocked.oldState == "True"
        assert defaultFileUnlocked.newState == "False"
        assert defaultFileUnlocked.targetId == 0
        assert defaultFileUnlocked.targetClassUuid == ""
        assert defaultFileUnlocked.eventType == "jsonLogFileStateEvent"
        assert defaultFileUnlocked.event == "json log file unlocked"
        assert defaultFileUnlocked.classType == "JsonLogFileUnlocked"
        assert defaultFileUnlocked.className == "JsonLogFileUnlocked"
        assert defaultFileUnlocked.isConform == True

        with self.assertRaises(JsonLogFileUnlocked):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateChanged):
            raise defaultFileUnlocked
        with self.assertRaises(FileStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFileUnlocked
        with self.assertRaises(JsonLogFileEvent):
            raise defaultFileUnlocked
        with self.assertRaises(ClassEvent):
            raise defaultFileUnlocked
        with self.assertRaises(Event):
            raise defaultFileUnlocked

        with self.assertRaises(TypeError):
            JsonLogFileUnlocked(stateName=123)
        with self.assertRaises(TypeError):
            JsonLogFileUnlocked(oldState=123)
        with self.assertRaises(TypeError):
            JsonLogFileUnlocked(newState=123)
        with self.assertRaises(TypeError):
            JsonLogFileUnlocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileUnlocked.to_dict()
        createdEvent = JsonLogFileUnlocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileUnlocked)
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
        assert createdEvent.eventType == "jsonLogFileUnlocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileUnlocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileUnlocked.to_json()
        createdEvent = JsonLogFileUnlocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonLogFileUnlocked.id
        assert createdEvent.stateName == self.jsonLogFileUnlocked.stateName
        assert createdEvent.oldState == self.jsonLogFileUnlocked.oldState
        assert createdEvent.newState == self.jsonLogFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileUnlocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileUnlocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileUnlocked.to_bytes()
        createdEvent = JsonLogFileUnlocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileUnlocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonLogFileUnlocked.id
        assert createdEvent.stateName == self.jsonLogFileUnlocked.stateName
        assert createdEvent.oldState == self.jsonLogFileUnlocked.oldState
        assert createdEvent.newState == self.jsonLogFileUnlocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileUnlocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileUnlocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileUnlocked.set_target_from_file, self.jsonLogFileUnlocked.set_target_from_instance):
            self.jsonLogFileUnlocked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileUnlocked.targetId == 55
            assert self.jsonLogFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileUnlocked.targetClassName == "CustomFile"
            assert self.jsonLogFileUnlocked.targetClassId == 12
            assert self.jsonLogFileUnlocked.targetClassCode == 0x120
            assert self.jsonLogFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileUnlocked.targetFileName == sourceFile.fileName
            assert self.jsonLogFileUnlocked.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileUnlocked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileUnlocked.targetId == 55
            assert self.jsonLogFileUnlocked.targetFileSize == sourceFile.fileSize

        self.jsonLogFileUnlocked.lock()
        assert self.jsonLogFileUnlocked.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileUnlocked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileUnlocked.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileUnlocked.update({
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
        assert self.jsonLogFileUnlocked.targetFilePath == "data/updated.log"
        assert self.jsonLogFileUnlocked.targetFileName == "updated.log"
        assert self.jsonLogFileUnlocked.targetFileSize == 88
        assert self.jsonLogFileUnlocked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileUnlocked.targetId == 43
        assert self.jsonLogFileUnlocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileUnlocked(
            stateName="readOnly_identity",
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
            event="json log file unlocked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileUnlocked_identity",
            description="instance of json log file unlocked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileUnlocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file unlocked event_identity",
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
                JsonLogFileUnlocked.__init_from_dict__(instance.to_dict()),
                JsonLogFileUnlocked.__init_from_json__(instance.to_json()),
                JsonLogFileUnlocked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileUnlocked, FileEvent)
        assert isinstance(self.jsonLogFileUnlocked, FileStateEvent)
        assert isinstance(self.jsonLogFileUnlocked, FileStateChanged)
        assert isinstance(self.jsonLogFileUnlocked, FileUnlocked)
        assert isinstance(self.jsonLogFileUnlocked, JsonFileEvent)
        assert isinstance(self.jsonLogFileUnlocked, JsonFileStateEvent)
        assert isinstance(self.jsonLogFileUnlocked, JsonFileStateChanged)
        assert isinstance(self.jsonLogFileUnlocked, JsonFileUnlocked)
        assert isinstance(self.jsonLogFileUnlocked, LogFileEvent)
        assert isinstance(self.jsonLogFileUnlocked, LogFileStateEvent)
        assert isinstance(self.jsonLogFileUnlocked, LogFileStateChanged)
        assert isinstance(self.jsonLogFileUnlocked, LogFileUnlocked)
        assert isinstance(self.jsonLogFileUnlocked, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileUnlocked, JsonLogFileStateEvent)
        assert isinstance(self.jsonLogFileUnlocked, JsonLogFileStateChanged)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileUnlocked.set_target_from_file, self.jsonLogFileUnlocked.set_target_from_instance):
            self.jsonLogFileUnlocked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileUnlocked.targetJsonIsValid == True
            assert self.jsonLogFileUnlocked.targetJsonRootType == "lines"
            assert self.jsonLogFileUnlocked.targetJsonLength == 2

            checksum = self.jsonLogFileUnlocked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileUnlocked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileUnlocked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileUnlocked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileUnlocked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileUnlocked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileUnlocked, attrName, newValue)
            assert getattr(self.jsonLogFileUnlocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileUnlocked, attrName, badValue)

            assert getattr(self.jsonLogFileUnlocked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileUnlocked, attrName)
            assert getattr(self.jsonLogFileUnlocked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileUnlocked, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileUnlocked, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileUnlocked.check_attributes_conformity() == False
            assert self.jsonLogFileUnlocked.to_dict() == {}
            assert str(self.jsonLogFileUnlocked) == "class not conform"

            setattr(self.jsonLogFileUnlocked, f"_{attrName}", goodValue)
            assert self.jsonLogFileUnlocked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileUnlocked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileUnlocked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileUnlocked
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

        for setTarget in (self.jsonLogFileUnlocked.set_target_from_file, self.jsonLogFileUnlocked.set_target_from_instance):
            self.jsonLogFileUnlocked.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileUnlocked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileUnlocked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileUnlocked.targetLogIsValid == True
            assert self.jsonLogFileUnlocked.targetLogEntryCount == 2
            assert self.jsonLogFileUnlocked.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileUnlocked.targetLogIsValid == False
            assert self.jsonLogFileUnlocked.targetLogEntryCount == 2
            assert self.jsonLogFileUnlocked.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileUnlocked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileUnlocked.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileUnlocked()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileUnlocked(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileUnlocked(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileUnlocked(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileUnlocked, attrName, newValue)
            assert getattr(self.jsonLogFileUnlocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileUnlocked, attrName, badValue)

            assert getattr(self.jsonLogFileUnlocked, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileUnlocked, attrName)
            assert getattr(self.jsonLogFileUnlocked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileUnlocked, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileUnlocked, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileUnlocked.check_attributes_conformity() == False
            assert self.jsonLogFileUnlocked.to_dict() == {}
            assert str(self.jsonLogFileUnlocked) == "class not conform"

            setattr(self.jsonLogFileUnlocked, f"_{attrName}", goodValue)
            assert self.jsonLogFileUnlocked.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileUnlocked.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileUnlocked.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileUnlocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileUnlocked
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileUnlocked.to_dict()
        checksum = self.jsonLogFileUnlocked.checksum

        assert self.jsonLogFileUnlocked.update("not_a_dict") == False
        assert self.jsonLogFileUnlocked.update({"unknownKey": 1}) == False
        assert self.jsonLogFileUnlocked.from_dict("not_a_dict") == False
        assert self.jsonLogFileUnlocked.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileUnlocked.checksum == checksum

        with mock.patch.object(JsonFileUnlocked, "to_dict", return_value=False):
            assert self.jsonLogFileUnlocked.to_dict() == {}
        with mock.patch.object(JsonFileUnlocked, "from_dict", return_value=False):
            assert self.jsonLogFileUnlocked.from_dict(data) == False
        with mock.patch.object(JsonFileUnlocked, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileUnlocked.check_attributes_conformity() == False

        self.jsonLogFileUnlocked.lock()
        assert self.jsonLogFileUnlocked.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileUnlocked.from_dict(data) == False