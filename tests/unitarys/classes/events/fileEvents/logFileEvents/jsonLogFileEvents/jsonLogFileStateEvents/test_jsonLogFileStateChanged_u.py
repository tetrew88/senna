"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileStateChanged import *

class Test_jsonLogFileStateChanged_u(unittest.TestCase):
    """
        testing class of the JsonLogFileStateChanged

            attribute:
                jsonLogFileStateChanged: class to test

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
        self.jsonLogFileStateChanged = JsonLogFileStateChanged(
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
            eventType="jsonLogFileStateChanged",
            event="json log file state changed",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileStateChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileStateChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateChangedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonLogFileStateChanged, JsonLogFileStateChanged)
        assert isinstance(self.jsonLogFileStateChanged, FileStateEvent)
        assert isinstance(self.jsonLogFileStateChanged, ClassStateEvent)
        assert isinstance(self.jsonLogFileStateChanged, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileStateChanged, ClassEvent)
        assert isinstance(self.jsonLogFileStateChanged, Event)
        assert isinstance(self.jsonLogFileStateChanged, MainClass)
        assert isinstance(self.jsonLogFileStateChanged, Exception)

        assert self.jsonLogFileStateChanged.id == 1
        assert self.jsonLogFileStateChanged.stateName == "isActive"
        assert self.jsonLogFileStateChanged.oldState == "False"
        assert self.jsonLogFileStateChanged.newState == "True"
        assert self.jsonLogFileStateChanged.targetFilePath == "data/report.log"
        assert self.jsonLogFileStateChanged.targetFileName == "report.log"
        assert self.jsonLogFileStateChanged.targetFileSize == 100
        assert self.jsonLogFileStateChanged.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileStateChanged.targetId == 42
        assert self.jsonLogFileStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.jsonLogFileStateChanged.targetClassName == "TestTargetFile"
        assert self.jsonLogFileStateChanged.targetClassId == 10
        assert self.jsonLogFileStateChanged.targetClassCode == 0x100
        assert self.jsonLogFileStateChanged.eventType == "jsonLogFileStateChanged"
        assert self.jsonLogFileStateChanged.event == "json log file state changed"
        assert self.jsonLogFileStateChanged.classType == "JsonLogFileStateChanged"
        assert self.jsonLogFileStateChanged.className == "JsonLogFileStateChanged"
        assert self.jsonLogFileStateChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileStateChanged = JsonLogFileStateChanged(readOnly=False)
        assert defaultFileStateChanged.id == 0
        assert defaultFileStateChanged.stateName == ""
        assert defaultFileStateChanged.oldState == ""
        assert defaultFileStateChanged.newState == ""
        assert defaultFileStateChanged.targetId == 0
        assert defaultFileStateChanged.targetClassUuid == ""
        assert defaultFileStateChanged.eventType == "jsonLogFileStateEvent"
        assert defaultFileStateChanged.event == "json log file state changed"
        assert defaultFileStateChanged.classType == "JsonLogFileStateChanged"
        assert defaultFileStateChanged.className == "JsonLogFileStateChanged"
        assert defaultFileStateChanged.isConform == True

        with self.assertRaises(JsonLogFileStateChanged):
            raise defaultFileStateChanged
        with self.assertRaises(FileStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(JsonLogFileEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultFileStateChanged
        with self.assertRaises(Event):
            raise defaultFileStateChanged

        with self.assertRaises(TypeError):
            JsonLogFileStateChanged(stateName=123)
        with self.assertRaises(TypeError):
            JsonLogFileStateChanged(oldState=123)
        with self.assertRaises(TypeError):
            JsonLogFileStateChanged(newState=123)
        with self.assertRaises(TypeError):
            JsonLogFileStateChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileStateChanged.to_dict()
        createdEvent = JsonLogFileStateChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, JsonLogFileStateChanged)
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
        assert createdEvent.eventType == "jsonLogFileStateChanged"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileStateChanged.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.jsonLogFileStateChanged.to_json()
        createdEvent = JsonLogFileStateChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, JsonLogFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonLogFileStateChanged.id
        assert createdEvent.stateName == self.jsonLogFileStateChanged.stateName
        assert createdEvent.oldState == self.jsonLogFileStateChanged.oldState
        assert createdEvent.newState == self.jsonLogFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            JsonLogFileStateChanged.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.jsonLogFileStateChanged.to_bytes()
        createdEvent = JsonLogFileStateChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, JsonLogFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.jsonLogFileStateChanged.id
        assert createdEvent.stateName == self.jsonLogFileStateChanged.stateName
        assert createdEvent.oldState == self.jsonLogFileStateChanged.oldState
        assert createdEvent.newState == self.jsonLogFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            JsonLogFileStateChanged.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.jsonLogFileStateChanged.set_target_from_file, self.jsonLogFileStateChanged.set_target_from_instance):
            self.jsonLogFileStateChanged.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileStateChanged.targetId == 55
            assert self.jsonLogFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileStateChanged.targetClassName == "CustomFile"
            assert self.jsonLogFileStateChanged.targetClassId == 12
            assert self.jsonLogFileStateChanged.targetClassCode == 0x120
            assert self.jsonLogFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileStateChanged.targetFileName == sourceFile.fileName
            assert self.jsonLogFileStateChanged.targetFileSize == sourceFile.fileSize
            assert self.jsonLogFileStateChanged.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.jsonLogFileStateChanged.targetId == 55
            assert self.jsonLogFileStateChanged.targetFileSize == sourceFile.fileSize

        self.jsonLogFileStateChanged.lock()
        assert self.jsonLogFileStateChanged.set_target_from_file(sourceFile) == False
        assert self.jsonLogFileStateChanged.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.jsonLogFileStateChanged.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = JsonLogFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.jsonLogFileStateChanged.update({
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
        assert self.jsonLogFileStateChanged.targetFilePath == "data/updated.log"
        assert self.jsonLogFileStateChanged.targetFileName == "updated.log"
        assert self.jsonLogFileStateChanged.targetFileSize == 88
        assert self.jsonLogFileStateChanged.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.jsonLogFileStateChanged.targetId == 43
        assert self.jsonLogFileStateChanged.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return JsonLogFileStateChanged(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="json log file state changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateChanged_identity",
            description="instance of json log file state changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a json log file state changed event_identity",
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
                JsonLogFileStateChanged.__init_from_dict__(instance.to_dict()),
                JsonLogFileStateChanged.__init_from_json__(instance.to_json()),
                JsonLogFileStateChanged.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.jsonLogFileStateChanged, FileEvent)
        assert isinstance(self.jsonLogFileStateChanged, FileStateEvent)
        assert isinstance(self.jsonLogFileStateChanged, FileStateChanged)
        assert isinstance(self.jsonLogFileStateChanged, JsonFileEvent)
        assert isinstance(self.jsonLogFileStateChanged, JsonFileStateEvent)
        assert isinstance(self.jsonLogFileStateChanged, JsonFileStateChanged)
        assert isinstance(self.jsonLogFileStateChanged, LogFileEvent)
        assert isinstance(self.jsonLogFileStateChanged, LogFileStateEvent)
        assert isinstance(self.jsonLogFileStateChanged, LogFileStateChanged)
        assert isinstance(self.jsonLogFileStateChanged, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileStateChanged, JsonLogFileStateEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileStateChanged.set_target_from_file, self.jsonLogFileStateChanged.set_target_from_instance):
            self.jsonLogFileStateChanged.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileStateChanged.targetJsonIsValid == True
            assert self.jsonLogFileStateChanged.targetJsonRootType == "lines"
            assert self.jsonLogFileStateChanged.targetJsonLength == 2

            checksum = self.jsonLogFileStateChanged.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileStateChanged.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileStateChanged()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileStateChanged(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileStateChanged(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileStateChanged(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileStateChanged, attrName, newValue)
            assert getattr(self.jsonLogFileStateChanged, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileStateChanged, attrName, badValue)

            assert getattr(self.jsonLogFileStateChanged, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileStateChanged, attrName)
            assert getattr(self.jsonLogFileStateChanged, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileStateChanged, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileStateChanged, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileStateChanged.check_attributes_conformity() == False
            assert self.jsonLogFileStateChanged.to_dict() == {}
            assert str(self.jsonLogFileStateChanged) == "class not conform"

            setattr(self.jsonLogFileStateChanged, f"_{attrName}", goodValue)
            assert self.jsonLogFileStateChanged.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileStateChanged.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileStateChanged.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileStateChanged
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

        for setTarget in (self.jsonLogFileStateChanged.set_target_from_file, self.jsonLogFileStateChanged.set_target_from_instance):
            self.jsonLogFileStateChanged.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileStateChanged.targetLogIsValid == True
            assert self.jsonLogFileStateChanged.targetLogEntryCount == 2
            assert self.jsonLogFileStateChanged.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileStateChanged.targetLogIsValid == False
            assert self.jsonLogFileStateChanged.targetLogEntryCount == 2
            assert self.jsonLogFileStateChanged.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileStateChanged.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileStateChanged.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileStateChanged()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileStateChanged(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileStateChanged(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileStateChanged(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileStateChanged, attrName, newValue)
            assert getattr(self.jsonLogFileStateChanged, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileStateChanged, attrName, badValue)

            assert getattr(self.jsonLogFileStateChanged, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileStateChanged, attrName)
            assert getattr(self.jsonLogFileStateChanged, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileStateChanged, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileStateChanged, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileStateChanged.check_attributes_conformity() == False
            assert self.jsonLogFileStateChanged.to_dict() == {}
            assert str(self.jsonLogFileStateChanged) == "class not conform"

            setattr(self.jsonLogFileStateChanged, f"_{attrName}", goodValue)
            assert self.jsonLogFileStateChanged.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileStateChanged.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileStateChanged.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileStateChanged
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileStateChanged.to_dict()
        checksum = self.jsonLogFileStateChanged.checksum

        assert self.jsonLogFileStateChanged.update("not_a_dict") == False
        assert self.jsonLogFileStateChanged.update({"unknownKey": 1}) == False
        assert self.jsonLogFileStateChanged.from_dict("not_a_dict") == False
        assert self.jsonLogFileStateChanged.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileStateChanged.checksum == checksum

        with mock.patch.object(JsonFileStateChanged, "to_dict", return_value=False):
            assert self.jsonLogFileStateChanged.to_dict() == {}
        with mock.patch.object(JsonFileStateChanged, "from_dict", return_value=False):
            assert self.jsonLogFileStateChanged.from_dict(data) == False
        with mock.patch.object(JsonFileStateChanged, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileStateChanged.check_attributes_conformity() == False

        self.jsonLogFileStateChanged.lock()
        assert self.jsonLogFileStateChanged.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileStateChanged.from_dict(data) == False