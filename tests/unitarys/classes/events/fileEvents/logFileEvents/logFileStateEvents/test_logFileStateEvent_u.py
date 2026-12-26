"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileStateEvent import *

class Test_logFileStateEvent_u(unittest.TestCase):
    """
        testing class of the LogFileStateEvent

            attribute:
                logFileStateEvent: class to test

            test list:
                class conformity
                creation

                properties:
                    stateName
                    oldState
                    newState

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_stateName_conformity
                        check_oldState_conformity
                        check_newState_conformity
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
                    creation
                    conformity
                    __str__
    """

    @freeze_time("2001-01-01 01:01:01")
    def setUp(self):
        self.logFileStateEvent = LogFileStateEvent(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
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
            eventType="logFileStateEvent",
            event="log file state event",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileStateEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileStateEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileStateEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileStateEvent, LogFileStateEvent)
        assert isinstance(self.logFileStateEvent, ClassStateEvent)
        assert isinstance(self.logFileStateEvent, LogFileEvent)
        assert isinstance(self.logFileStateEvent, ClassEvent)
        assert isinstance(self.logFileStateEvent, Event)
        assert isinstance(self.logFileStateEvent, MainClass)
        assert isinstance(self.logFileStateEvent, Exception)

        assert self.logFileStateEvent.id == 1
        assert self.logFileStateEvent.stateName == "isActive"
        assert self.logFileStateEvent.oldState == "False"
        assert self.logFileStateEvent.newState == "True"
        assert self.logFileStateEvent.targetFilePath == "data/report.log"
        assert self.logFileStateEvent.targetFileName == "report.log"
        assert self.logFileStateEvent.targetFileSize == 100
        assert self.logFileStateEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileStateEvent.targetId == 42
        assert self.logFileStateEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileStateEvent.eventType == "logFileStateEvent"
        assert self.logFileStateEvent.classType == "LogFileStateEvent"
        assert self.logFileStateEvent.className == "LogFileStateEvent"
        assert self.logFileStateEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvent = LogFileStateEvent(readOnly=False)
        assert defaultEvent.id == 0
        assert defaultEvent.stateName == ""
        assert defaultEvent.oldState == ""
        assert defaultEvent.newState == ""
        assert defaultEvent.targetId == 0
        assert defaultEvent.eventType == "logFileStateEvent"
        assert defaultEvent.event == "log file state event"
        assert defaultEvent.classType == "LogFileStateEvent"
        assert defaultEvent.isConform == True

        with self.assertRaises(LogFileStateEvent):
            raise defaultEvent
        with self.assertRaises(ClassStateEvent):
            raise defaultEvent
        with self.assertRaises(LogFileEvent):
            raise defaultEvent
        with self.assertRaises(ClassEvent):
            raise defaultEvent
        with self.assertRaises(Event):
            raise defaultEvent

        with self.assertRaises(TypeError):
            LogFileStateEvent(stateName=123)
        with self.assertRaises(TypeError):
            LogFileStateEvent(oldState=123)
        with self.assertRaises(TypeError):
            LogFileStateEvent(newState=123)
        with self.assertRaises(TypeError):
            LogFileStateEvent(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileStateEvent.to_dict()
        createdEvent = LogFileStateEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileStateEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileStateEvent.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileStateEvent.to_json()
        createdEvent = LogFileStateEvent.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileStateEvent)
        assert createdEvent.stateName == self.logFileStateEvent.stateName
        assert createdEvent.oldState == self.logFileStateEvent.oldState
        assert createdEvent.newState == self.logFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileStateEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileStateEvent.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileStateEvent.to_bytes()
        createdEvent = LogFileStateEvent.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileStateEvent)
        assert createdEvent.stateName == self.logFileStateEvent.stateName
        assert createdEvent.oldState == self.logFileStateEvent.oldState
        assert createdEvent.newState == self.logFileStateEvent.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileStateEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileStateEvent.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))

    ###properties###
    def test_stateName(self):
        assert self.logFileStateEvent.stateName == "isActive"

    def test_stateName_setter(self):
        self.logFileStateEvent.stateName = "readOnly"
        assert self.logFileStateEvent.stateName == "readOnly"

        self.logFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileStateEvent.stateName = "blocked"
        self.logFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileStateEvent.stateName = 123

    def test_oldState(self):
        assert self.logFileStateEvent.oldState == "False"

    def test_oldState_setter(self):
        self.logFileStateEvent.oldState = "1"
        assert self.logFileStateEvent.oldState == "1"

        self.logFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileStateEvent.oldState = "blocked"
        self.logFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileStateEvent.oldState = 123

    def test_newState(self):
        assert self.logFileStateEvent.newState == "True"

    def test_newState_setter(self):
        self.logFileStateEvent.newState = "3"
        assert self.logFileStateEvent.newState == "3"

        self.logFileStateEvent._readOnly = True
        with self.assertRaises(PermissionError):
            self.logFileStateEvent.newState = "blocked"
        self.logFileStateEvent._readOnly = False

        with self.assertRaises(TypeError):
            self.logFileStateEvent.newState = 123


    ###methods###
    """check methods"""
    def test_check_stateName_conformity(self):
        assert self.logFileStateEvent.check_stateName_conformity() == True
        with mock.patch.object(self.logFileStateEvent, "_stateName", new=123):
            assert self.logFileStateEvent.check_stateName_conformity() == False

    def test_check_oldState_conformity(self):
        assert self.logFileStateEvent.check_oldState_conformity() == True
        with mock.patch.object(self.logFileStateEvent, "_oldState", new=123):
            assert self.logFileStateEvent.check_oldState_conformity() == False

    def test_check_newState_conformity(self):
        assert self.logFileStateEvent.check_newState_conformity() == True
        with mock.patch.object(self.logFileStateEvent, "_newState", new=123):
            assert self.logFileStateEvent.check_newState_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.logFileStateEvent.check_attributes_conformity() == True

        with patch.object(ClassEvent, 'check_attributes_conformity', return_value=False):
            assert self.logFileStateEvent.check_attributes_conformity() == False

        with patch.object(self.logFileStateEvent, 'check_stateName_conformity', return_value=False):
            assert self.logFileStateEvent.check_attributes_conformity() == False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "stateName": "classLevel",
            "oldState": "1",
            "newState": "3",
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.logFileStateEvent.update(updateData) == True
        assert self.logFileStateEvent.id == 99
        assert self.logFileStateEvent.stateName == "classLevel"
        assert self.logFileStateEvent.oldState == "1"
        assert self.logFileStateEvent.newState == "3"
        assert self.logFileStateEvent.targetId == 88

        assert self.logFileStateEvent.update(False) == False
        assert self.logFileStateEvent.update({"unknownOnly": 123}) == False

        self.logFileStateEvent._readOnly = True
        assert self.logFileStateEvent.update(updateData) == False
        self.logFileStateEvent._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.logFileStateEvent.to_dict()
        assert data["id"] == 1
        assert data["stateName"] == "isActive"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.logFileStateEvent.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.logFileStateEvent, 'check_conformity', return_value=False):
            assert self.logFileStateEvent.to_dict() == {}

    def test_from_dict(self):
        data = self.logFileStateEvent.to_dict()
        data["stateName"] = "priority"
        data["oldState"] = "0"
        data["newState"] = "2"
        assert self.logFileStateEvent.from_dict(data) == True
        assert self.logFileStateEvent.stateName == "priority"
        assert self.logFileStateEvent.oldState == "0"
        assert self.logFileStateEvent.newState == "2"

        assert self.logFileStateEvent.from_dict(False) == False
        assert self.logFileStateEvent.from_dict({"bad": "dict"}) == False

        self.logFileStateEvent._readOnly = True
        assert self.logFileStateEvent.from_dict(data) == False
        self.logFileStateEvent._readOnly = False


    """base methods"""
    def test___str__(self):
        strOutput = str(self.logFileStateEvent)
        assert "id: 1" in strOutput
        assert "stateName: isActive" in strOutput
        assert "oldState: False" in strOutput
        assert "newState: True" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.logFileStateEvent, 'check_conformity', return_value=False):
            assert str(self.logFileStateEvent) == "class not conform"


    """target file tests"""
    def test_set_target_from_file(self):
        sourceFile = LogFile(
            id=55,
            className="CustomFile",
            classId=12,
            classCode=0x120,
            filePath=__file__
        )
        assert sourceFile.fileExists == True

        for setTarget in (self.logFileStateEvent.set_target_from_file, self.logFileStateEvent.set_target_from_instance):
            self.logFileStateEvent.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileStateEvent.targetId == 55
            assert self.logFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.logFileStateEvent.targetClassName == "CustomFile"
            assert self.logFileStateEvent.targetClassId == 12
            assert self.logFileStateEvent.targetClassCode == 0x120
            assert self.logFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.logFileStateEvent.targetFileName == sourceFile.fileName
            assert self.logFileStateEvent.targetFileSize == sourceFile.fileSize
            assert self.logFileStateEvent.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileStateEvent.targetId == 55
            assert self.logFileStateEvent.targetFileSize == sourceFile.fileSize

        self.logFileStateEvent.lock()
        assert self.logFileStateEvent.set_target_from_file(sourceFile) == False
        assert self.logFileStateEvent.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileStateEvent.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileStateEvent.update({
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
        assert self.logFileStateEvent.targetFilePath == "data/updated.log"
        assert self.logFileStateEvent.targetFileName == "updated.log"
        assert self.logFileStateEvent.targetFileSize == 88
        assert self.logFileStateEvent.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileStateEvent.targetId == 43
        assert self.logFileStateEvent.readOnly == True


    def test_target_file_creation(self):
        with self.assertRaises(TypeError):
            LogFileStateEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            LogFileStateEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            LogFileStateEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            LogFileStateEvent(targetFileChecksum=123)


    def test_target_file_conformity(self):
        for attrName, badValue in [
            ("_targetFilePath", 123),
            ("_targetFileName", 123),
            ("_targetFileSize", "bad"),
            ("_targetFileChecksum", 123),
        ]:
            with patch.object(self.logFileStateEvent, attrName, new=badValue):
                assert self.logFileStateEvent.check_attributes_conformity() == False
                assert self.logFileStateEvent.to_dict() == {}
                assert str(self.logFileStateEvent) == "class not conform"

        with patch.object(ClassStateEvent, 'check_attributes_conformity', return_value=False):
            assert self.logFileStateEvent.check_attributes_conformity() == False


    def test_target_file_str(self):
        strOutput = str(self.logFileStateEvent)
        assert "targetFilePath: data/report.log" in strOutput
        assert "targetFileName: report.log" in strOutput
        assert "targetFileSize: 100" in strOutput
        assert "targetFileChecksum: 845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917" in strOutput


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileStateEvent(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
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
            event="log file state event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateEvent_identity",
            description="instance of log file state event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file state event_identity",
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
                LogFileStateEvent.__init_from_dict__(instance.to_dict()),
                LogFileStateEvent.__init_from_json__(instance.to_json()),
                LogFileStateEvent.__init_from_bytes__(instance.to_bytes())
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


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.logFileStateEvent, FileEvent)
        assert isinstance(self.logFileStateEvent, FileStateEvent)
        assert isinstance(self.logFileStateEvent, LogFileEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileStateEvent.set_target_from_file, self.logFileStateEvent.set_target_from_instance):
            self.logFileStateEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileStateEvent.targetClassUuid == sourceFile.uuid
            assert self.logFileStateEvent.targetFilePath == sourceFile.filePath
            assert self.logFileStateEvent.targetLogIsValid == True
            assert self.logFileStateEvent.targetLogEntryCount == 2
            assert self.logFileStateEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileStateEvent.targetLogIsValid == False
            assert self.logFileStateEvent.targetLogEntryCount == 2
            assert self.logFileStateEvent.targetLogDamagedLineCount == 1

            checksum = self.logFileStateEvent.checksum
            assert setTarget(basicFile) == False
            assert self.logFileStateEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileStateEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileStateEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileStateEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileStateEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileStateEvent, attrName, newValue)
            assert getattr(self.logFileStateEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileStateEvent, attrName, badValue)

            assert getattr(self.logFileStateEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileStateEvent, attrName)
            assert getattr(self.logFileStateEvent, f"check_{attrName}_conformity")() == True

            setattr(self.logFileStateEvent, f"_{attrName}", badValue)
            assert getattr(self.logFileStateEvent, f"check_{attrName}_conformity")() == False
            assert self.logFileStateEvent.check_attributes_conformity() == False
            assert self.logFileStateEvent.to_dict() == {}
            assert str(self.logFileStateEvent) == "class not conform"

            setattr(self.logFileStateEvent, f"_{attrName}", goodValue)
            assert self.logFileStateEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileStateEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileStateEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileStateEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileStateEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileStateEvent.to_dict()
        checksum = self.logFileStateEvent.checksum

        assert self.logFileStateEvent.update("not_a_dict") == False
        assert self.logFileStateEvent.update({"unknownKey": 1}) == False
        assert self.logFileStateEvent.from_dict("not_a_dict") == False
        assert self.logFileStateEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileStateEvent.checksum == checksum

        with mock.patch.object(FileStateEvent, "to_dict", return_value=False):
            assert self.logFileStateEvent.to_dict() == {}
        with mock.patch.object(FileStateEvent, "from_dict", return_value=False):
            assert self.logFileStateEvent.from_dict(data) == False
        with mock.patch.object(FileStateEvent, "check_attributes_conformity", return_value=False):
            assert self.logFileStateEvent.check_attributes_conformity() == False

        self.logFileStateEvent.lock()
        assert self.logFileStateEvent.update({"targetLogIsValid": False}) == False
        assert self.logFileStateEvent.from_dict(data) == False