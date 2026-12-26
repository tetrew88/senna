"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileEvent import *

class Test_bytesLogFileEvent_u(unittest.TestCase):
    """
        testing class of the BytesLogFileEvent

            attribute:
                bytesLogFileEvent: class to test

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
        self.bytesLogFileEvent = BytesLogFileEvent(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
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
            eventType="bytesLogFileEvent",
            event="bytes log file event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesLogFileEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesLogFileEvent",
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
        assert isinstance(self.bytesLogFileEvent, BytesLogFileEvent)
        assert isinstance(self.bytesLogFileEvent, ClassEvent)
        assert isinstance(self.bytesLogFileEvent, Event)
        assert isinstance(self.bytesLogFileEvent, MainClass)
        assert isinstance(self.bytesLogFileEvent, Exception)

        assert self.bytesLogFileEvent.targetFilePath == "data/sensor.log"
        assert self.bytesLogFileEvent.targetFileName == "sensor.log"
        assert self.bytesLogFileEvent.targetFileSize == 100
        assert self.bytesLogFileEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesLogFileEvent.targetId == 42
        assert self.bytesLogFileEvent.targetClassUuid == "target-file-uuid-1234"
        assert self.bytesLogFileEvent.eventType == "bytesLogFileEvent"
        assert self.bytesLogFileEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesLogFileEvent(readOnly=False)
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.targetFileName == ""
        assert defaultEvt.targetFileSize == -1
        assert defaultEvt.targetFileChecksum == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "bytesLogFileEvent"
        assert defaultEvt.event == "bytes log file event"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesLogFileEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesLogFileEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesLogFileEvent(targetFileChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.bytesLogFileEvent.targetFileSize = 200
        assert self.bytesLogFileEvent.targetFileSize == 200
        with self.assertRaises(TypeError):
            self.bytesLogFileEvent.targetFileSize = "bad"

        self.bytesLogFileEvent.targetFilePath = "error"
        assert self.bytesLogFileEvent.targetFilePath == "error"
        with self.assertRaises(TypeError):
            self.bytesLogFileEvent.targetFilePath = 123

        self.bytesLogFileEvent.targetFileName = "system error"
        assert self.bytesLogFileEvent.targetFileName == "system error"
        with self.assertRaises(TypeError):
            self.bytesLogFileEvent.targetFileName = 123

        self.bytesLogFileEvent.targetFileChecksum = "5.0.0"
        assert self.bytesLogFileEvent.targetFileChecksum == "5.0.0"
        with self.assertRaises(TypeError):
            self.bytesLogFileEvent.targetFileChecksum = 123

        self.bytesLogFileEvent.lock()
        for attr, val in [("targetFileSize", 1), ("targetFilePath", "x"), ("targetFileName", "x"), ("targetFileChecksum", "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2")]:
            with self.assertRaises(PermissionError):
                setattr(self.bytesLogFileEvent, attr, val)
                
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesLogFileEvent.to_dict()
        createdEvt = BytesLogFileEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvt, BytesLogFileEvent)
        assert isinstance(createdEvt, ClassEvent)
        assert isinstance(createdEvt, Event)
        assert createdEvt.uuid == self.bytesLogFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        assert createdEvt.targetClassUuid == "target-file-uuid-1234"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            BytesLogFileEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesLogFileEvent.__init_from_dict__({"targetFileSize": 100})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = BytesLogFileEvent.__init_from_json__(self.bytesLogFileEvent.to_json())
        assert isinstance(createdEvt, BytesLogFileEvent)
        assert createdEvt.uuid == self.bytesLogFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            BytesLogFileEvent.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = BytesLogFileEvent.__init_from_bytes__(self.bytesLogFileEvent.to_bytes())
        assert isinstance(createdEvt, BytesLogFileEvent)
        assert createdEvt.uuid == self.bytesLogFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            BytesLogFileEvent.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_set_target_from_instance(self):
        sourceFile = BytesLogFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.bytesLogFileEvent.set_target_from_instance(sourceFile) == True
        assert self.bytesLogFileEvent.targetId == 55
        assert self.bytesLogFileEvent.targetClassUuid == sourceFile.uuid
        assert self.bytesLogFileEvent.targetFilePath == sourceFile.filePath
        assert self.bytesLogFileEvent.targetFileName == sourceFile.fileName
        assert self.bytesLogFileEvent.targetFileSize == sourceFile.fileSize
        assert self.bytesLogFileEvent.targetFileChecksum == sourceFile.fileChecksum

        assert self.bytesLogFileEvent.set_target_from_instance(MainClass(id=9)) == False
        assert self.bytesLogFileEvent.set_target_from_instance("not_an_instance") == False
        assert self.bytesLogFileEvent.targetId == 55
        assert self.bytesLogFileEvent.targetFileSize == sourceFile.fileSize

        self.bytesLogFileEvent.lock()
        assert self.bytesLogFileEvent.set_target_from_instance(sourceFile) == False

    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.bytesLogFileEvent.check_targetFilePath_conformity() == True
        assert self.bytesLogFileEvent.check_targetFileName_conformity() == True
        assert self.bytesLogFileEvent.check_targetFileSize_conformity() == True
        assert self.bytesLogFileEvent.check_targetFileChecksum_conformity() == True
        assert self.bytesLogFileEvent.check_attributes_conformity() == True

        sourceFile = BytesLogFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.bytesLogFileEvent.set_target_from_file(sourceFile) == True
        assert self.bytesLogFileEvent.targetId == 55
        assert self.bytesLogFileEvent.targetClassUuid == sourceFile.uuid
        assert self.bytesLogFileEvent.targetClassName == "CustomFile"
        assert self.bytesLogFileEvent.targetFilePath == sourceFile.filePath
        assert self.bytesLogFileEvent.targetFileName == sourceFile.fileName
        assert self.bytesLogFileEvent.targetFileSize == sourceFile.fileSize
        assert self.bytesLogFileEvent.targetFileChecksum == sourceFile.fileChecksum
        assert self.bytesLogFileEvent.set_target_from_file("not_a_file") == False

        assert self.bytesLogFileEvent.update({"targetFileSize": 88, "targetFilePath": "t2", "targetFileName": "n2", "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"}) == True
        assert self.bytesLogFileEvent.targetFileSize == 88
        assert self.bytesLogFileEvent.update({"subEvent": "parentUpdated"}) == True
        assert self.bytesLogFileEvent.subEvent == "parentUpdated"

        exported = self.bytesLogFileEvent.to_dict()
        rebuilt = BytesLogFileEvent(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.bytesLogFileEvent
        assert rebuilt.from_dict({"targetFileSize": 1, "targetFilePath": "t", "targetFileName": "n", "targetFileChecksum": "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2"}) == False
        assert rebuilt.from_dict({}) == False

        assert "targetFileSize: 88" in str(self.bytesLogFileEvent)
        self.bytesLogFileEvent._targetFileSize = "invalid"
        assert self.bytesLogFileEvent.check_targetFileSize_conformity() == False
        assert self.bytesLogFileEvent.check_attributes_conformity() == False
        assert str(self.bytesLogFileEvent) == "class not conform"


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesLogFileEvent, FileEvent)
        assert isinstance(self.bytesLogFileEvent, BytesFileEvent)
        assert isinstance(self.bytesLogFileEvent, LogFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesLogFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesLogFileEvent.set_target_from_file, self.bytesLogFileEvent.set_target_from_instance):
            self.bytesLogFileEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileEvent.targetBytesIsAnalyzed == True
            assert self.bytesLogFileEvent.targetBytesFormat == "png"
            assert self.bytesLogFileEvent.targetBytesIsBinary == True

            checksum = self.bytesLogFileEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesLogFileEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesLogFileEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesLogFileEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesLogFileEvent, attrName, newValue)
            assert getattr(self.bytesLogFileEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileEvent, attrName, badValue)

            assert getattr(self.bytesLogFileEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesLogFileEvent, attrName)
            assert getattr(self.bytesLogFileEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileEvent.check_attributes_conformity() == False
            assert self.bytesLogFileEvent.to_dict() == {}
            assert str(self.bytesLogFileEvent) == "class not conform"

            setattr(self.bytesLogFileEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesLogFileEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesLogFileEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesLogFileEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target log tests"""
    def test_set_target_from_log_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert BytesLogFileTool.append_log_entry(filePath, "start".encode(BYTES_ENCODING), level="INFO") == True
            assert BytesLogFileTool.append_log_entry(filePath, "failure".encode(BYTES_ENCODING), level="ERROR") == True
            sourceFile = BytesLogFile(filePath=filePath)
            assert FileTool.append_file(filePath, "damaged line\n") == True
            damagedFile = BytesLogFile(filePath=filePath)
            basicFile = LogFile(filePath=filePath)

        for setTarget in (self.bytesLogFileEvent.set_target_from_file, self.bytesLogFileEvent.set_target_from_instance):
            self.bytesLogFileEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.bytesLogFileEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesLogFileEvent.targetFilePath == sourceFile.filePath
            assert self.bytesLogFileEvent.targetLogIsValid == True
            assert self.bytesLogFileEvent.targetLogEntryCount == 2
            assert self.bytesLogFileEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.bytesLogFileEvent.targetLogIsValid == False
            assert self.bytesLogFileEvent.targetLogEntryCount == 2
            assert self.bytesLogFileEvent.targetLogDamagedLineCount == 1

            checksum = self.bytesLogFileEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesLogFileEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = BytesLogFileEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            BytesLogFileEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesLogFileEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            BytesLogFileEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.bytesLogFileEvent, attrName, newValue)
            assert getattr(self.bytesLogFileEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesLogFileEvent, attrName, badValue)

            assert getattr(self.bytesLogFileEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.bytesLogFileEvent, attrName)
            assert getattr(self.bytesLogFileEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesLogFileEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesLogFileEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesLogFileEvent.check_attributes_conformity() == False
            assert self.bytesLogFileEvent.to_dict() == {}
            assert str(self.bytesLogFileEvent) == "class not conform"

            setattr(self.bytesLogFileEvent, f"_{attrName}", goodValue)
            assert self.bytesLogFileEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.bytesLogFileEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.bytesLogFileEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = BytesLogFileEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesLogFileEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.bytesLogFileEvent.to_dict()
        checksum = self.bytesLogFileEvent.checksum

        assert self.bytesLogFileEvent.update("not_a_dict") == False
        assert self.bytesLogFileEvent.update({"unknownKey": 1}) == False
        assert self.bytesLogFileEvent.from_dict("not_a_dict") == False
        assert self.bytesLogFileEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.bytesLogFileEvent.checksum == checksum

        with mock.patch.object(BytesFileEvent, "to_dict", return_value=False):
            assert self.bytesLogFileEvent.to_dict() == {}
        with mock.patch.object(BytesFileEvent, "from_dict", return_value=False):
            assert self.bytesLogFileEvent.from_dict(data) == False
        with mock.patch.object(BytesFileEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesLogFileEvent.check_attributes_conformity() == False

        self.bytesLogFileEvent.lock()
        assert self.bytesLogFileEvent.update({"targetLogIsValid": False}) == False
        assert self.bytesLogFileEvent.from_dict(data) == False