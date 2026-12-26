"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileEvent import *

class Test_logFileEvent_u(unittest.TestCase):
    """
        testing class of the LogFileEvent

            attribute:
                logFileEvent: class to test

            test list:
                class conformity
                creation
                properties

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
                    check methods:
                        check_targetFilePath_conformity
                        check_targetFileName_conformity
                        check_targetFileSize_conformity
                        check_targetFileChecksum_conformity
                        check_attributes_conformity
                    set methods:
                        set_target_from_instance
                        set_target_from_file
                    update methods:
                        update
                    trans type methods:
                        to_dict
                        from_dict
                    base methods:
                        __str__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.logFileEvent = LogFileEvent(
            id=1,
            targetLogIsValid=True,
            targetLogEntryCount=3,
            targetLogDamagedLineCount=1,
            targetFilePath="data/sensor.log",
            targetFileName="sensor.log",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="target-file-uuid-1234",
            targetClassName="SensorFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="logFileEvent",
            event="log file event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="LogFileEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="LogFileEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.logFileEvent, LogFileEvent)
        assert isinstance(self.logFileEvent, ClassEvent)
        assert isinstance(self.logFileEvent, Event)
        assert isinstance(self.logFileEvent, MainClass)
        assert isinstance(self.logFileEvent, Exception)

        assert self.logFileEvent.targetFilePath == "data/sensor.log"
        assert self.logFileEvent.targetFileName == "sensor.log"
        assert self.logFileEvent.targetFileSize == 100
        assert self.logFileEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.logFileEvent.targetId == 42
        assert self.logFileEvent.targetClassUuid == "target-file-uuid-1234"
        assert self.logFileEvent.eventType == "logFileEvent"
        assert self.logFileEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = LogFileEvent(readOnly=False)
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.targetFileName == ""
        assert defaultEvt.targetFileSize == -1
        assert defaultEvt.targetFileChecksum == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "logFileEvent"
        assert defaultEvt.event == "log file event"
        assert defaultEvt.isConform == True

        with self.assertRaises(LogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            LogFileEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            LogFileEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            LogFileEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            LogFileEvent(targetFileChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.logFileEvent.targetFileSize = 200
        assert self.logFileEvent.targetFileSize == 200
        with self.assertRaises(TypeError):
            self.logFileEvent.targetFileSize = "bad"

        self.logFileEvent.targetFilePath = "error"
        assert self.logFileEvent.targetFilePath == "error"
        with self.assertRaises(TypeError):
            self.logFileEvent.targetFilePath = 123

        self.logFileEvent.targetFileName = "system error"
        assert self.logFileEvent.targetFileName == "system error"
        with self.assertRaises(TypeError):
            self.logFileEvent.targetFileName = 123

        self.logFileEvent.targetFileChecksum = "5.0.0"
        assert self.logFileEvent.targetFileChecksum == "5.0.0"
        with self.assertRaises(TypeError):
            self.logFileEvent.targetFileChecksum = 123

        self.logFileEvent.lock()
        for attr, val in [("targetFileSize", 1), ("targetFilePath", "x"), ("targetFileName", "x"), ("targetFileChecksum", "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2")]:
            with self.assertRaises(PermissionError):
                setattr(self.logFileEvent, attr, val)
                
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.logFileEvent.to_dict()
        createdEvt = LogFileEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvt, LogFileEvent)
        assert isinstance(createdEvt, ClassEvent)
        assert isinstance(createdEvt, Event)
        assert createdEvt.uuid == self.logFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        assert createdEvt.targetClassUuid == "target-file-uuid-1234"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            LogFileEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            LogFileEvent.__init_from_dict__({"targetFileSize": 100})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = LogFileEvent.__init_from_json__(self.logFileEvent.to_json())
        assert isinstance(createdEvt, LogFileEvent)
        assert createdEvt.uuid == self.logFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            LogFileEvent.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = LogFileEvent.__init_from_bytes__(self.logFileEvent.to_bytes())
        assert isinstance(createdEvt, LogFileEvent)
        assert createdEvt.uuid == self.logFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            LogFileEvent.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_set_target_from_instance(self):
        sourceFile = LogFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.logFileEvent.set_target_from_instance(sourceFile) == True
        assert self.logFileEvent.targetId == 55
        assert self.logFileEvent.targetClassUuid == sourceFile.uuid
        assert self.logFileEvent.targetFilePath == sourceFile.filePath
        assert self.logFileEvent.targetFileName == sourceFile.fileName
        assert self.logFileEvent.targetFileSize == sourceFile.fileSize
        assert self.logFileEvent.targetFileChecksum == sourceFile.fileChecksum

        assert self.logFileEvent.set_target_from_instance(MainClass(id=9)) == False
        assert self.logFileEvent.set_target_from_instance("not_an_instance") == False
        assert self.logFileEvent.targetId == 55
        assert self.logFileEvent.targetFileSize == sourceFile.fileSize

        self.logFileEvent.lock()
        assert self.logFileEvent.set_target_from_instance(sourceFile) == False

    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.logFileEvent.check_targetFilePath_conformity() == True
        assert self.logFileEvent.check_targetFileName_conformity() == True
        assert self.logFileEvent.check_targetFileSize_conformity() == True
        assert self.logFileEvent.check_targetFileChecksum_conformity() == True
        assert self.logFileEvent.check_attributes_conformity() == True

        sourceFile = LogFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.logFileEvent.set_target_from_file(sourceFile) == True
        assert self.logFileEvent.targetId == 55
        assert self.logFileEvent.targetClassUuid == sourceFile.uuid
        assert self.logFileEvent.targetClassName == "CustomFile"
        assert self.logFileEvent.targetFilePath == sourceFile.filePath
        assert self.logFileEvent.targetFileName == sourceFile.fileName
        assert self.logFileEvent.targetFileSize == sourceFile.fileSize
        assert self.logFileEvent.targetFileChecksum == sourceFile.fileChecksum
        assert self.logFileEvent.set_target_from_file("not_a_file") == False

        assert self.logFileEvent.update({"targetFileSize": 88, "targetFilePath": "t2", "targetFileName": "n2", "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"}) == True
        assert self.logFileEvent.targetFileSize == 88
        assert self.logFileEvent.update({"subEvent": "parentUpdated"}) == True
        assert self.logFileEvent.subEvent == "parentUpdated"

        exported = self.logFileEvent.to_dict()
        rebuilt = LogFileEvent(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.logFileEvent
        assert rebuilt.from_dict({"targetFileSize": 1, "targetFilePath": "t", "targetFileName": "n", "targetFileChecksum": "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2"}) == False
        assert rebuilt.from_dict({}) == False

        assert "targetFileSize: 88" in str(self.logFileEvent)
        self.logFileEvent._targetFileSize = "invalid"
        assert self.logFileEvent.check_targetFileSize_conformity() == False
        assert self.logFileEvent.check_attributes_conformity() == False
        assert str(self.logFileEvent) == "class not conform"


    """target log tests"""
    def test_file_heritage(self):
        assert isinstance(self.logFileEvent, FileEvent)


    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert LogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert LogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = LogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = LogFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.logFileEvent.set_target_from_file, self.logFileEvent.set_target_from_instance):
            self.logFileEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.logFileEvent.targetClassUuid == sourceFile.uuid
            assert self.logFileEvent.targetFilePath == sourceFile.filePath
            assert self.logFileEvent.targetLogIsValid == True
            assert self.logFileEvent.targetLogEntryCount == 2
            assert self.logFileEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.logFileEvent.targetLogIsValid == False
            assert self.logFileEvent.targetLogEntryCount == 2
            assert self.logFileEvent.targetLogDamagedLineCount == 1

            checksum = self.logFileEvent.checksum
            assert setTarget(basicFile) == False
            assert self.logFileEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = LogFileEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            LogFileEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            LogFileEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            LogFileEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.logFileEvent, attrName, newValue)
            assert getattr(self.logFileEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.logFileEvent, attrName, badValue)

            assert getattr(self.logFileEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.logFileEvent, attrName)
            assert getattr(self.logFileEvent, f"check_{attrName}_conformity")() == True

            setattr(self.logFileEvent, f"_{attrName}", badValue)
            assert getattr(self.logFileEvent, f"check_{attrName}_conformity")() == False
            assert self.logFileEvent.check_attributes_conformity() == False
            assert self.logFileEvent.to_dict() == {}
            assert str(self.logFileEvent) == "class not conform"

            setattr(self.logFileEvent, f"_{attrName}", goodValue)
            assert self.logFileEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.logFileEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.logFileEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = LogFileEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.logFileEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.logFileEvent.to_dict()
        checksum = self.logFileEvent.checksum

        assert self.logFileEvent.update("not_a_dict") == False
        assert self.logFileEvent.update({"unknownKey": 1}) == False
        assert self.logFileEvent.from_dict("not_a_dict") == False
        assert self.logFileEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.logFileEvent.checksum == checksum

        with mock.patch.object(FileEvent, "to_dict", return_value=False):
            assert self.logFileEvent.to_dict() == {}
        with mock.patch.object(FileEvent, "from_dict", return_value=False):
            assert self.logFileEvent.from_dict(data) == False
        with mock.patch.object(FileEvent, "check_attributes_conformity", return_value=False):
            assert self.logFileEvent.check_attributes_conformity() == False

        self.logFileEvent.lock()
        assert self.logFileEvent.update({"targetLogIsValid": False}) == False
        assert self.logFileEvent.from_dict(data) == False