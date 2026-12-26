"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileStateChanged import *

class Test_logFileStateChanged_u(unittest.TestCase):
    """
        testing class of the LogFileStateChanged

            attribute:
                logFileStateChanged: class to test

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
        self.logFileStateChanged = LogFileStateChanged(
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
            eventType="logFileStateChanged",
            event="log file state changed",
            subEvent="stateTransition",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileStateChanged",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileStateChanged",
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
        assert isinstance(self.logFileStateChanged, LogFileStateChanged)
        assert isinstance(self.logFileStateChanged, FileStateEvent)
        assert isinstance(self.logFileStateChanged, ClassStateEvent)
        assert isinstance(self.logFileStateChanged, LogFileEvent)
        assert isinstance(self.logFileStateChanged, ClassEvent)
        assert isinstance(self.logFileStateChanged, Event)
        assert isinstance(self.logFileStateChanged, MainClass)
        assert isinstance(self.logFileStateChanged, Exception)

        assert self.logFileStateChanged.id == 1
        assert self.logFileStateChanged.stateName == "isActive"
        assert self.logFileStateChanged.oldState == "False"
        assert self.logFileStateChanged.newState == "True"
        assert self.logFileStateChanged.targetFilePath == "data/report.log"
        assert self.logFileStateChanged.targetFileName == "report.log"
        assert self.logFileStateChanged.targetFileSize == 100
        assert self.logFileStateChanged.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileStateChanged.targetId == 42
        assert self.logFileStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.logFileStateChanged.targetClassName == "TestTargetFile"
        assert self.logFileStateChanged.targetClassId == 10
        assert self.logFileStateChanged.targetClassCode == 0x100
        assert self.logFileStateChanged.eventType == "logFileStateChanged"
        assert self.logFileStateChanged.event == "log file state changed"
        assert self.logFileStateChanged.classType == "LogFileStateChanged"
        assert self.logFileStateChanged.className == "LogFileStateChanged"
        assert self.logFileStateChanged.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultFileStateChanged = LogFileStateChanged(readOnly=False)
        assert defaultFileStateChanged.id == 0
        assert defaultFileStateChanged.stateName == ""
        assert defaultFileStateChanged.oldState == ""
        assert defaultFileStateChanged.newState == ""
        assert defaultFileStateChanged.targetId == 0
        assert defaultFileStateChanged.targetClassUuid == ""
        assert defaultFileStateChanged.eventType == "logFileStateEvent"
        assert defaultFileStateChanged.event == "log file state changed"
        assert defaultFileStateChanged.classType == "LogFileStateChanged"
        assert defaultFileStateChanged.className == "LogFileStateChanged"
        assert defaultFileStateChanged.isConform == True

        with self.assertRaises(LogFileStateChanged):
            raise defaultFileStateChanged
        with self.assertRaises(FileStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultFileStateChanged
        with self.assertRaises(LogFileEvent):
            raise defaultFileStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultFileStateChanged
        with self.assertRaises(Event):
            raise defaultFileStateChanged

        with self.assertRaises(TypeError):
            LogFileStateChanged(stateName=123)
        with self.assertRaises(TypeError):
            LogFileStateChanged(oldState=123)
        with self.assertRaises(TypeError):
            LogFileStateChanged(newState=123)
        with self.assertRaises(TypeError):
            LogFileStateChanged(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileStateChanged.to_dict()
        createdEvent = LogFileStateChanged.__init_from_dict__(validDict)

        assert isinstance(createdEvent, LogFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, LogFileEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == validDict["stateName"]
        assert createdEvent.oldState == validDict["oldState"]
        assert createdEvent.newState == validDict["newState"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "logFileStateChanged"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileStateChanged.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.logFileStateChanged.to_json()
        createdEvent = LogFileStateChanged.__init_from_json__(validJson)

        assert isinstance(createdEvent, LogFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.logFileStateChanged.id
        assert createdEvent.stateName == self.logFileStateChanged.stateName
        assert createdEvent.oldState == self.logFileStateChanged.oldState
        assert createdEvent.newState == self.logFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            LogFileStateChanged.__init_from_json__(json.dumps({"stateName": "isActive"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.logFileStateChanged.to_bytes()
        createdEvent = LogFileStateChanged.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, LogFileStateChanged)
        assert isinstance(createdEvent, FileStateEvent)
        assert createdEvent.id == self.logFileStateChanged.id
        assert createdEvent.stateName == self.logFileStateChanged.stateName
        assert createdEvent.oldState == self.logFileStateChanged.oldState
        assert createdEvent.newState == self.logFileStateChanged.newState
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            LogFileStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            LogFileStateChanged.__init_from_bytes__(json.dumps({"stateName": "isActive"}).encode(BYTES_ENCODING))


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

        for setTarget in (self.logFileStateChanged.set_target_from_file, self.logFileStateChanged.set_target_from_instance):
            self.logFileStateChanged.update({"targetId": 0, "targetClassUuid": "", "targetFileSize": 0, "targetFileName": ""})

            assert setTarget(sourceFile) == True
            assert self.logFileStateChanged.targetId == 55
            assert self.logFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.logFileStateChanged.targetClassName == "CustomFile"
            assert self.logFileStateChanged.targetClassId == 12
            assert self.logFileStateChanged.targetClassCode == 0x120
            assert self.logFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.logFileStateChanged.targetFileName == sourceFile.fileName
            assert self.logFileStateChanged.targetFileSize == sourceFile.fileSize
            assert self.logFileStateChanged.targetFileChecksum == sourceFile.fileChecksum

            assert setTarget(MainClass(id=9)) == False
            assert setTarget("not_a_file") == False
            assert self.logFileStateChanged.targetId == 55
            assert self.logFileStateChanged.targetFileSize == sourceFile.fileSize

        self.logFileStateChanged.lock()
        assert self.logFileStateChanged.set_target_from_file(sourceFile) == False
        assert self.logFileStateChanged.set_target_from_instance(sourceFile) == False


    def test_target_file_transfer(self):
        data = self.logFileStateChanged.to_dict()
        assert data["targetFilePath"] == "data/report.log"
        assert data["targetFileName"] == "report.log"
        assert data["targetFileSize"] == 100
        assert data["targetFileChecksum"] == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"

        data["readOnly"] = True
        rebuilt = LogFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt.readOnly == True
        assert rebuilt.targetFilePath == "data/report.log"
        assert rebuilt.targetFileName == "report.log"
        assert rebuilt.targetFileSize == 100
        assert rebuilt.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert rebuilt.to_dict(excludeChecksum=True) == {key: value for key, value in data.items() if key != "checksum"}


    def test_target_file_update(self):
        assert self.logFileStateChanged.update({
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
        assert self.logFileStateChanged.targetFilePath == "data/updated.log"
        assert self.logFileStateChanged.targetFileName == "updated.log"
        assert self.logFileStateChanged.targetFileSize == 88
        assert self.logFileStateChanged.targetFileChecksum == "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"
        assert self.logFileStateChanged.targetId == 43
        assert self.logFileStateChanged.readOnly == True


    """identity & readOnly tests"""
    def build_identity_instance(self, readOnly: bool = False):
        return LogFileStateChanged(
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
            event="log file state changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FileStateChanged_identity",
            description="instance of log file state changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FileStateChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a log file state changed event_identity",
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
                LogFileStateChanged.__init_from_dict__(instance.to_dict()),
                LogFileStateChanged.__init_from_json__(instance.to_json()),
                LogFileStateChanged.__init_from_bytes__(instance.to_bytes())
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
        assert isinstance(self.logFileStateChanged, FileEvent)
        assert isinstance(self.logFileStateChanged, FileStateEvent)
        assert isinstance(self.logFileStateChanged, FileStateChanged)
        assert isinstance(self.logFileStateChanged, LogFileEvent)
        assert isinstance(self.logFileStateChanged, LogFileStateEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileStateChanged.set_target_from_file, self.logFileStateChanged.set_target_from_instance):
            self.logFileStateChanged.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileStateChanged.targetClassUuid == sourceFile.uuid
            assert self.logFileStateChanged.targetFilePath == sourceFile.filePath
            assert self.logFileStateChanged.targetLogIsValid == True
            assert self.logFileStateChanged.targetLogEntryCount == 2
            assert self.logFileStateChanged.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileStateChanged.targetLogIsValid == False
            assert self.logFileStateChanged.targetLogEntryCount == 2
            assert self.logFileStateChanged.targetLogDamagedLineCount == 1

            checksum = self.logFileStateChanged.checksum
            assert setTarget(basicFile) == False
            assert self.logFileStateChanged.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileStateChanged()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileStateChanged(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileStateChanged(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileStateChanged(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileStateChanged, attrName, newValue)
            assert getattr(self.logFileStateChanged, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileStateChanged, attrName, badValue)

            assert getattr(self.logFileStateChanged, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileStateChanged, attrName)
            assert getattr(self.logFileStateChanged, f"check_{attrName}_conformity")() == True

            setattr(self.logFileStateChanged, f"_{attrName}", badValue)
            assert getattr(self.logFileStateChanged, f"check_{attrName}_conformity")() == False
            assert self.logFileStateChanged.check_attributes_conformity() == False
            assert self.logFileStateChanged.to_dict() == {}
            assert str(self.logFileStateChanged) == "class not conform"

            setattr(self.logFileStateChanged, f"_{attrName}", goodValue)
            assert self.logFileStateChanged.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileStateChanged.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileStateChanged.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileStateChanged(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileStateChanged
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileStateChanged.to_dict()
        checksum = self.logFileStateChanged.checksum

        assert self.logFileStateChanged.update("not_a_dict") == False
        assert self.logFileStateChanged.update({"unknownKey": 1}) == False
        assert self.logFileStateChanged.from_dict("not_a_dict") == False
        assert self.logFileStateChanged.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileStateChanged.checksum == checksum

        with mock.patch.object(FileStateChanged, "to_dict", return_value=False):
            assert self.logFileStateChanged.to_dict() == {}
        with mock.patch.object(FileStateChanged, "from_dict", return_value=False):
            assert self.logFileStateChanged.from_dict(data) == False
        with mock.patch.object(FileStateChanged, "check_attributes_conformity", return_value=False):
            assert self.logFileStateChanged.check_attributes_conformity() == False

        self.logFileStateChanged.lock()
        assert self.logFileStateChanged.update({"targetLogIsValid": False}) == False
        assert self.logFileStateChanged.from_dict(data) == False