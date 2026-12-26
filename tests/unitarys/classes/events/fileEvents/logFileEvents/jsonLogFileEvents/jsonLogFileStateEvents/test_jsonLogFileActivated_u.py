"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileActivated import *

class Test_jsonLogFileActivated_u(unittest.TestCase):
    """
        testing class of the JsonLogFileActivated

            attribute:
                jsonLogFileActivated: class to test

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
        self.jsonLogFileActivated = JsonLogFileActivated(
            id=1,
            stateName="isActive",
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
            eventType="jsonLogFileActivated",
            event="json log file activated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileActivated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileActivated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileActivatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileActivated, JsonLogFileActivated)
        assert isinstance(self.jsonLogFileActivated, FileStateChanged)
        assert isinstance(self.jsonLogFileActivated, FileStateEvent)
        assert isinstance(self.jsonLogFileActivated, ClassStateEvent)
        assert isinstance(self.jsonLogFileActivated, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileActivated, ClassEvent)
        assert isinstance(self.jsonLogFileActivated, Event)
        assert isinstance(self.jsonLogFileActivated, MainClass)
        assert isinstance(self.jsonLogFileActivated, Exception)

        assert self.jsonLogFileActivated.id == 1
        assert self.jsonLogFileActivated.stateName == "isActive"
        assert self.jsonLogFileActivated.oldState == "False"
        assert self.jsonLogFileActivated.newState == "True"
        assert self.jsonLogFileActivated.targetFilePath == "data/report.log"
        assert self.jsonLogFileActivated.targetFileName == "report.log"
        assert self.jsonLogFileActivated.targetFileSize == 100
        assert self.jsonLogFileActivated.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileActivated.targetId == 42
        assert self.jsonLogFileActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileActivated.targetClassName == "TestTargetFile"
        assert self.jsonLogFileActivated.targetClassId == 10
        assert self.jsonLogFileActivated.targetClassCode == 0x100
        assert self.jsonLogFileActivated.eventType == "jsonLogFileActivated"
        assert self.jsonLogFileActivated.event == "json log file activated"
        assert self.jsonLogFileActivated.classType == "JsonLogFileActivated"
        assert self.jsonLogFileActivated.className == "JsonLogFileActivated"
        assert self.jsonLogFileActivated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileActivated = JsonLogFileActivated(readOnly=False)
        assert defaultFileActivated.id == 0
        assert defaultFileActivated.stateName == "isActive"
        assert defaultFileActivated.oldState == "False"
        assert defaultFileActivated.newState == "True"
        assert defaultFileActivated.targetId == 0
        assert defaultFileActivated.targetClassUuid == ""
        assert defaultFileActivated.eventType == "jsonLogFileStateEvent"
        assert defaultFileActivated.event == "json log file activated"
        assert defaultFileActivated.classType == "JsonLogFileActivated"
        assert defaultFileActivated.className == "JsonLogFileActivated"
        assert defaultFileActivated.isConform == True

        with self.assertRaises(JsonLogFileActivated):
            raise defaultFileActivated
        with self.assertRaises(FileStateChanged):
            raise defaultFileActivated
        with self.assertRaises(FileStateEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultFileActivated
        with self.assertRaises(JsonLogFileEvent):
            raise defaultFileActivated
        with self.assertRaises(ClassEvent):
            raise defaultFileActivated
        with self.assertRaises(Event):
            raise defaultFileActivated

        with self.assertRaises(TypeError):
            JsonLogFileActivated(stateName=123)
        with self.assertRaises(TypeError):
            JsonLogFileActivated(oldState=123)
        with self.assertRaises(TypeError):
            JsonLogFileActivated(newState=123)
        with self.assertRaises(TypeError):
            JsonLogFileActivated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileActivated.to_dict()
        createdEvent = JsonLogFileActivated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileActivated)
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
        assert createdEvent.eventType == "jsonLogFileActivated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileActivated.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileActivated.to_json()
        createdEvent = JsonLogFileActivated.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonLogFileActivated.id
        assert createdEvent.stateName == self.jsonLogFileActivated.stateName
        assert createdEvent.oldState == self.jsonLogFileActivated.oldState
        assert createdEvent.newState == self.jsonLogFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileActivated.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileActivated.to_bytes()
        createdEvent = JsonLogFileActivated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileActivated)
        assert isinstance(createdEvent, FileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonLogFileActivated.id
        assert createdEvent.stateName == self.jsonLogFileActivated.stateName
        assert createdEvent.oldState == self.jsonLogFileActivated.oldState
        assert createdEvent.newState == self.jsonLogFileActivated.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileActivated.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileActivated.set_target_from_file, self.jsonLogFileActivated.set_target_from_instance):
            self.jsonLogFileActivated.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileActivated.targetId == 55
            assert self.jsonLogFileActivated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileActivated.targetClassName == "CustomFile"
            assert self.jsonLogFileActivated.targetClassId == 12
            assert self.jsonLogFileActivated.targetClassCode == 0x120
            assert self.jsonLogFileActivated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileActivated.targetFileName == sourceFile.fileName
            assert self.jsonLogFileActivated.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileActivated.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileActivated.targetId == 55
            assert self.jsonLogFileActivated.targetFileSize == sourceFile.fileSize

        self.jsonLogFileActivated.lock()
        assert self.jsonLogFileActivated.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileActivated.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileActivated.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileActivated.update({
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
        assert self.jsonLogFileActivated.targetFilePath == "data/updated.log"
        assert self.jsonLogFileActivated.targetFileName == "updated.log"
        assert self.jsonLogFileActivated.targetFileSize == 88
        assert self.jsonLogFileActivated.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileActivated.targetId == 43
        assert self.jsonLogFileActivated.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileActivated(
            stateName="isActive_identity",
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
            event="json log file activated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileActivated_identity",
            description="instance of json log file activated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileActivated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file activated event_identity",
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
                JsonLogFileActivated.__init_from_dict__(instance.to_dict()),
                JsonLogFileActivated.__init_from_json__(instance.to_json()),
                JsonLogFileActivated.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileActivated, FileEvent)
        assert isinstance(self.jsonLogFileActivated, FileStateEvent)
        assert isinstance(self.jsonLogFileActivated, FileStateChanged)
        assert isinstance(self.jsonLogFileActivated, FileActivated)
        assert isinstance(self.jsonLogFileActivated, JsonFileEvent)
        assert isinstance(self.jsonLogFileActivated, JsonFileStateEvent)
        assert isinstance(self.jsonLogFileActivated, JsonFileStateChanged)
        assert isinstance(self.jsonLogFileActivated, JsonFileActivated)
        assert isinstance(self.jsonLogFileActivated, LogFileEvent)
        assert isinstance(self.jsonLogFileActivated, LogFileStateEvent)
        assert isinstance(self.jsonLogFileActivated, LogFileStateChanged)
        assert isinstance(self.jsonLogFileActivated, LogFileActivated)
        assert isinstance(self.jsonLogFileActivated, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileActivated, JsonLogFileStateEvent)
        assert isinstance(self.jsonLogFileActivated, JsonLogFileStateChanged)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileActivated.set_target_from_file, self.jsonLogFileActivated.set_target_from_instance):
            self.jsonLogFileActivated.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileActivated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileActivated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileActivated.targetJsonIsValid == True
            assert self.jsonLogFileActivated.targetJsonRootType == "lines"
            assert self.jsonLogFileActivated.targetJsonLength == 2

            checksum = self.jsonLogFileActivated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileActivated.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileActivated()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileActivated(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileActivated(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileActivated(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileActivated, attrName, newValue)
            assert getattr(self.jsonLogFileActivated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileActivated, attrName, badValue)

            assert getattr(self.jsonLogFileActivated, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileActivated, attrName)
            assert getattr(self.jsonLogFileActivated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileActivated, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileActivated, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileActivated.check_attributes_conformity() == False
            assert self.jsonLogFileActivated.to_dict() == {}
            assert str(self.jsonLogFileActivated) == "class not conform"

            setattr(self.jsonLogFileActivated, f"_{attrName}", goodValue)
            assert self.jsonLogFileActivated.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileActivated.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileActivated.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileActivated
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

        for setTarget in (self.jsonLogFileActivated.set_target_from_file, self.jsonLogFileActivated.set_target_from_instance):
            self.jsonLogFileActivated.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileActivated.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileActivated.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileActivated.targetLogIsValid == True
            assert self.jsonLogFileActivated.targetLogEntryCount == 2
            assert self.jsonLogFileActivated.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileActivated.targetLogIsValid == False
            assert self.jsonLogFileActivated.targetLogEntryCount == 2
            assert self.jsonLogFileActivated.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileActivated.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileActivated.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileActivated()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileActivated(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileActivated(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileActivated(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileActivated, attrName, newValue)
            assert getattr(self.jsonLogFileActivated, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileActivated, attrName, badValue)

            assert getattr(self.jsonLogFileActivated, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileActivated, attrName)
            assert getattr(self.jsonLogFileActivated, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileActivated, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileActivated, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileActivated.check_attributes_conformity() == False
            assert self.jsonLogFileActivated.to_dict() == {}
            assert str(self.jsonLogFileActivated) == "class not conform"

            setattr(self.jsonLogFileActivated, f"_{attrName}", goodValue)
            assert self.jsonLogFileActivated.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileActivated.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileActivated.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileActivated(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileActivated
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileActivated.to_dict()
        checksum = self.jsonLogFileActivated.checksum

        assert self.jsonLogFileActivated.update("not_a_dict") == False
        assert self.jsonLogFileActivated.update({"unknownKey": 1}) == False
        assert self.jsonLogFileActivated.from_dict("not_a_dict") == False
        assert self.jsonLogFileActivated.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileActivated.checksum == checksum

        with mock.patch.object(JsonFileActivated, "to_dict", return_value=False):
            assert self.jsonLogFileActivated.to_dict() == {}
        with mock.patch.object(JsonFileActivated, "from_dict", return_value=False):
            assert self.jsonLogFileActivated.from_dict(data) == False
        with mock.patch.object(JsonFileActivated, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileActivated.check_attributes_conformity() == False

        self.jsonLogFileActivated.lock()
        assert self.jsonLogFileActivated.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileActivated.from_dict(data) == False