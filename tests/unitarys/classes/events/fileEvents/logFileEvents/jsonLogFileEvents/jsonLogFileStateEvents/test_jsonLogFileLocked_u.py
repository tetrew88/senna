"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileLocked import *

class Test_jsonLogFileLocked_u(unittest.TestCase):
    """
        testing class of the JsonLogFileLocked

            attribute:
                jsonLogFileLocked: class to test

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
        self.jsonLogFileLocked = JsonLogFileLocked(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="jsonLogFileLocked",
            event="json log file locked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileLocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileLocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileLockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileLocked, JsonLogFileLocked)
        assert isinstance(self.jsonLogFileLocked, FileStateChanged)
        assert isinstance(self.jsonLogFileLocked, FileStateEvent)
        assert isinstance(self.jsonLogFileLocked, ClassStateEvent)
        assert isinstance(self.jsonLogFileLocked, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileLocked, ClassEvent)
        assert isinstance(self.jsonLogFileLocked, Event)
        assert isinstance(self.jsonLogFileLocked, MainClass)
        assert isinstance(self.jsonLogFileLocked, Exception)

        assert self.jsonLogFileLocked.id == 1
        assert self.jsonLogFileLocked.stateName == "readOnly"
        assert self.jsonLogFileLocked.oldState == "False"
        assert self.jsonLogFileLocked.newState == "True"
        assert self.jsonLogFileLocked.targetFilePath == "data/report.log"
        assert self.jsonLogFileLocked.targetFileName == "report.log"
        assert self.jsonLogFileLocked.targetFileSize == 100
        assert self.jsonLogFileLocked.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileLocked.targetId == 42
        assert self.jsonLogFileLocked.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileLocked.targetClassName == "TestTargetFile"
        assert self.jsonLogFileLocked.targetClassId == 10
        assert self.jsonLogFileLocked.targetClassCode == 0x100
        assert self.jsonLogFileLocked.eventType == "jsonLogFileLocked"
        assert self.jsonLogFileLocked.event == "json log file locked"
        assert self.jsonLogFileLocked.classType == "JsonLogFileLocked"
        assert self.jsonLogFileLocked.className == "JsonLogFileLocked"
        assert self.jsonLogFileLocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileLocked = JsonLogFileLocked(readOnly=False)
        assert defaultFileLocked.id == 0
        assert defaultFileLocked.stateName == "readOnly"
        assert defaultFileLocked.oldState == "False"
        assert defaultFileLocked.newState == "True"
        assert defaultFileLocked.targetId == 0
        assert defaultFileLocked.targetClassUuid == ""
        assert defaultFileLocked.eventType == "jsonLogFileStateEvent"
        assert defaultFileLocked.event == "json log file locked"
        assert defaultFileLocked.classType == "JsonLogFileLocked"
        assert defaultFileLocked.className == "JsonLogFileLocked"
        assert defaultFileLocked.isConform == True

        with self.assertRaises(JsonLogFileLocked):
            raise defaultFileLocked
        with self.assertRaises(FileStateChanged):
            raise defaultFileLocked
        with self.assertRaises(FileStateEvent):
            raise defaultFileLocked
        with self.assertRaises(ClassStateEvent):
            raise defaultFileLocked
        with self.assertRaises(JsonLogFileEvent):
            raise defaultFileLocked
        with self.assertRaises(ClassEvent):
            raise defaultFileLocked
        with self.assertRaises(Event):
            raise defaultFileLocked

        with self.assertRaises(TypeError):
            JsonLogFileLocked(stateName=123)
        with self.assertRaises(TypeError):
            JsonLogFileLocked(oldState=123)
        with self.assertRaises(TypeError):
            JsonLogFileLocked(newState=123)
        with self.assertRaises(TypeError):
            JsonLogFileLocked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileLocked.to_dict()
        createdEvent = JsonLogFileLocked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileLocked)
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
        assert createdEvent.eventType == "jsonLogFileLocked"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileLocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileLocked.to_json()
        createdEvent = JsonLogFileLocked.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileLocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonLogFileLocked.id
        assert createdEvent.stateName == self.jsonLogFileLocked.stateName
        assert createdEvent.oldState == self.jsonLogFileLocked.oldState
        assert createdEvent.newState == self.jsonLogFileLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileLocked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileLocked.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileLocked.to_bytes()
        createdEvent = JsonLogFileLocked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileLocked)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonLogFileLocked.id
        assert createdEvent.stateName == self.jsonLogFileLocked.stateName
        assert createdEvent.oldState == self.jsonLogFileLocked.oldState
        assert createdEvent.newState == self.jsonLogFileLocked.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileLocked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileLocked.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileLocked.set_target_from_file, self.jsonLogFileLocked.set_target_from_instance):
            self.jsonLogFileLocked.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileLocked.targetId == 55
            assert self.jsonLogFileLocked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileLocked.targetClassName == "CustomFile"
            assert self.jsonLogFileLocked.targetClassId == 12
            assert self.jsonLogFileLocked.targetClassCode == 0x120
            assert self.jsonLogFileLocked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileLocked.targetFileName == sourceFile.fileName
            assert self.jsonLogFileLocked.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileLocked.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileLocked.targetId == 55
            assert self.jsonLogFileLocked.targetFileSize == sourceFile.fileSize

        self.jsonLogFileLocked.lock()
        assert self.jsonLogFileLocked.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileLocked.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileLocked.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileLocked.update({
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
        assert self.jsonLogFileLocked.targetFilePath == "data/updated.log"
        assert self.jsonLogFileLocked.targetFileName == "updated.log"
        assert self.jsonLogFileLocked.targetFileSize == 88
        assert self.jsonLogFileLocked.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileLocked.targetId == 43
        assert self.jsonLogFileLocked.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileLocked(
            stateName="readOnly_identity",
            oldState="False_identity",
            newState="True_identity",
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
            event="json log file locked_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileLocked_identity",
            description="instance of json log file locked event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileLocked_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file locked event_identity",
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
                JsonLogFileLocked.__init_from_dict__(instance.to_dict()),
                JsonLogFileLocked.__init_from_json__(instance.to_json()),
                JsonLogFileLocked.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileLocked, FileEvent)
        assert isinstance(self.jsonLogFileLocked, FileStateEvent)
        assert isinstance(self.jsonLogFileLocked, FileStateChanged)
        assert isinstance(self.jsonLogFileLocked, FileLocked)
        assert isinstance(self.jsonLogFileLocked, JsonFileEvent)
        assert isinstance(self.jsonLogFileLocked, JsonFileStateEvent)
        assert isinstance(self.jsonLogFileLocked, JsonFileStateChanged)
        assert isinstance(self.jsonLogFileLocked, JsonFileLocked)
        assert isinstance(self.jsonLogFileLocked, LogFileEvent)
        assert isinstance(self.jsonLogFileLocked, LogFileStateEvent)
        assert isinstance(self.jsonLogFileLocked, LogFileStateChanged)
        assert isinstance(self.jsonLogFileLocked, LogFileLocked)
        assert isinstance(self.jsonLogFileLocked, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileLocked, JsonLogFileStateEvent)
        assert isinstance(self.jsonLogFileLocked, JsonLogFileStateChanged)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileLocked.set_target_from_file, self.jsonLogFileLocked.set_target_from_instance):
            self.jsonLogFileLocked.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileLocked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileLocked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileLocked.targetJsonIsValid == True
            assert self.jsonLogFileLocked.targetJsonRootType == "lines"
            assert self.jsonLogFileLocked.targetJsonLength == 2

            checksum = self.jsonLogFileLocked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileLocked.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileLocked()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileLocked(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileLocked(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileLocked(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileLocked, attrName, newValue)
            assert getattr(self.jsonLogFileLocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileLocked, attrName, badValue)

            assert getattr(self.jsonLogFileLocked, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileLocked, attrName)
            assert getattr(self.jsonLogFileLocked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileLocked, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileLocked, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileLocked.check_attributes_conformity() == False
            assert self.jsonLogFileLocked.to_dict() == {}
            assert str(self.jsonLogFileLocked) == "class not conform"

            setattr(self.jsonLogFileLocked, f"_{attrName}", goodValue)
            assert self.jsonLogFileLocked.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileLocked.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileLocked.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileLocked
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

        for setTarget in (self.jsonLogFileLocked.set_target_from_file, self.jsonLogFileLocked.set_target_from_instance):
            self.jsonLogFileLocked.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileLocked.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileLocked.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileLocked.targetLogIsValid == True
            assert self.jsonLogFileLocked.targetLogEntryCount == 2
            assert self.jsonLogFileLocked.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileLocked.targetLogIsValid == False
            assert self.jsonLogFileLocked.targetLogEntryCount == 2
            assert self.jsonLogFileLocked.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileLocked.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileLocked.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileLocked()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileLocked(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileLocked(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileLocked(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileLocked, attrName, newValue)
            assert getattr(self.jsonLogFileLocked, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileLocked, attrName, badValue)

            assert getattr(self.jsonLogFileLocked, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileLocked, attrName)
            assert getattr(self.jsonLogFileLocked, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileLocked, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileLocked, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileLocked.check_attributes_conformity() == False
            assert self.jsonLogFileLocked.to_dict() == {}
            assert str(self.jsonLogFileLocked) == "class not conform"

            setattr(self.jsonLogFileLocked, f"_{attrName}", goodValue)
            assert self.jsonLogFileLocked.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileLocked.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileLocked.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileLocked(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileLocked
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileLocked.to_dict()
        checksum = self.jsonLogFileLocked.checksum

        assert self.jsonLogFileLocked.update("not_a_dict") == False
        assert self.jsonLogFileLocked.update({"unknownKey": 1}) == False
        assert self.jsonLogFileLocked.from_dict("not_a_dict") == False
        assert self.jsonLogFileLocked.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileLocked.checksum == checksum

        with mock.patch.object(JsonFileLocked, "to_dict", return_value=False):
            assert self.jsonLogFileLocked.to_dict() == {}
        with mock.patch.object(JsonFileLocked, "from_dict", return_value=False):
            assert self.jsonLogFileLocked.from_dict(data) == False
        with mock.patch.object(JsonFileLocked, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileLocked.check_attributes_conformity() == False

        self.jsonLogFileLocked.lock()
        assert self.jsonLogFileLocked.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileLocked.from_dict(data) == False