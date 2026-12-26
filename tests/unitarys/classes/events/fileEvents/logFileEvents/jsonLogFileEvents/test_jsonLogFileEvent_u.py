"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileEvent import *

class Test_jsonLogFileEvent_u(unittest.TestCase):
    """
        testing class of the JsonLogFileEvent

            attribute:
                jsonLogFileEvent: class to test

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
        self.jsonLogFileEvent = JsonLogFileEvent(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="lines",
            targetJsonLength=2,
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
            eventType="jsonLogFileEvent",
            event="json log file event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonLogFileEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonLogFileEvent",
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
        assert isinstance(self.jsonLogFileEvent, JsonLogFileEvent)
        assert isinstance(self.jsonLogFileEvent, ClassEvent)
        assert isinstance(self.jsonLogFileEvent, Event)
        assert isinstance(self.jsonLogFileEvent, MainClass)
        assert isinstance(self.jsonLogFileEvent, Exception)

        assert self.jsonLogFileEvent.targetFilePath == "data/sensor.log"
        assert self.jsonLogFileEvent.targetFileName == "sensor.log"
        assert self.jsonLogFileEvent.targetFileSize == 100
        assert self.jsonLogFileEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonLogFileEvent.targetId == 42
        assert self.jsonLogFileEvent.targetClassUuid == "target-file-uuid-1234"
        assert self.jsonLogFileEvent.eventType == "jsonLogFileEvent"
        assert self.jsonLogFileEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonLogFileEvent(readOnly=False)
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.targetFileName == ""
        assert defaultEvt.targetFileSize == -1
        assert defaultEvt.targetFileChecksum == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "jsonLogFileEvent"
        assert defaultEvt.event == "json log file event"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonLogFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonLogFileEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonLogFileEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonLogFileEvent(targetFileChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.jsonLogFileEvent.targetFileSize = 200
        assert self.jsonLogFileEvent.targetFileSize == 200
        with self.assertRaises(TypeError):
            self.jsonLogFileEvent.targetFileSize = "bad"

        self.jsonLogFileEvent.targetFilePath = "error"
        assert self.jsonLogFileEvent.targetFilePath == "error"
        with self.assertRaises(TypeError):
            self.jsonLogFileEvent.targetFilePath = 123

        self.jsonLogFileEvent.targetFileName = "system error"
        assert self.jsonLogFileEvent.targetFileName == "system error"
        with self.assertRaises(TypeError):
            self.jsonLogFileEvent.targetFileName = 123

        self.jsonLogFileEvent.targetFileChecksum = "5.0.0"
        assert self.jsonLogFileEvent.targetFileChecksum == "5.0.0"
        with self.assertRaises(TypeError):
            self.jsonLogFileEvent.targetFileChecksum = 123

        self.jsonLogFileEvent.lock()
        for attr, val in [("targetFileSize", 1), ("targetFilePath", "x"), ("targetFileName", "x"), ("targetFileChecksum", "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2")]:
            with self.assertRaises(PermissionError):
                setattr(self.jsonLogFileEvent, attr, val)
                
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonLogFileEvent.to_dict()
        createdEvt = JsonLogFileEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvt, JsonLogFileEvent)
        assert isinstance(createdEvt, ClassEvent)
        assert isinstance(createdEvt, Event)
        assert createdEvt.uuid == self.jsonLogFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        assert createdEvt.targetClassUuid == "target-file-uuid-1234"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            JsonLogFileEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonLogFileEvent.__init_from_dict__({"targetFileSize": 100})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = JsonLogFileEvent.__init_from_json__(self.jsonLogFileEvent.to_json())
        assert isinstance(createdEvt, JsonLogFileEvent)
        assert createdEvt.uuid == self.jsonLogFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            JsonLogFileEvent.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = JsonLogFileEvent.__init_from_bytes__(self.jsonLogFileEvent.to_bytes())
        assert isinstance(createdEvt, JsonLogFileEvent)
        assert createdEvt.uuid == self.jsonLogFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            JsonLogFileEvent.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_set_target_from_instance(self):
        sourceFile = JsonLogFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.jsonLogFileEvent.set_target_from_instance(sourceFile) == True
        assert self.jsonLogFileEvent.targetId == 55
        assert self.jsonLogFileEvent.targetClassUuid == sourceFile.uuid
        assert self.jsonLogFileEvent.targetFilePath == sourceFile.filePath
        assert self.jsonLogFileEvent.targetFileName == sourceFile.fileName
        assert self.jsonLogFileEvent.targetFileSize == sourceFile.fileSize
        assert self.jsonLogFileEvent.targetFileChecksum == sourceFile.fileChecksum

        assert self.jsonLogFileEvent.set_target_from_instance(MainClass(id=9)) == False
        assert self.jsonLogFileEvent.set_target_from_instance("not_an_instance") == False
        assert self.jsonLogFileEvent.targetId == 55
        assert self.jsonLogFileEvent.targetFileSize == sourceFile.fileSize

        self.jsonLogFileEvent.lock()
        assert self.jsonLogFileEvent.set_target_from_instance(sourceFile) == False

    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.jsonLogFileEvent.check_targetFilePath_conformity() == True
        assert self.jsonLogFileEvent.check_targetFileName_conformity() == True
        assert self.jsonLogFileEvent.check_targetFileSize_conformity() == True
        assert self.jsonLogFileEvent.check_targetFileChecksum_conformity() == True
        assert self.jsonLogFileEvent.check_attributes_conformity() == True

        sourceFile = JsonLogFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.jsonLogFileEvent.set_target_from_file(sourceFile) == True
        assert self.jsonLogFileEvent.targetId == 55
        assert self.jsonLogFileEvent.targetClassUuid == sourceFile.uuid
        assert self.jsonLogFileEvent.targetClassName == "CustomFile"
        assert self.jsonLogFileEvent.targetFilePath == sourceFile.filePath
        assert self.jsonLogFileEvent.targetFileName == sourceFile.fileName
        assert self.jsonLogFileEvent.targetFileSize == sourceFile.fileSize
        assert self.jsonLogFileEvent.targetFileChecksum == sourceFile.fileChecksum
        assert self.jsonLogFileEvent.set_target_from_file("not_a_file") == False

        assert self.jsonLogFileEvent.update({"targetFileSize": 88, "targetFilePath": "t2", "targetFileName": "n2", "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"}) == True
        assert self.jsonLogFileEvent.targetFileSize == 88
        assert self.jsonLogFileEvent.update({"subEvent": "parentUpdated"}) == True
        assert self.jsonLogFileEvent.subEvent == "parentUpdated"

        exported = self.jsonLogFileEvent.to_dict()
        rebuilt = JsonLogFileEvent(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.jsonLogFileEvent
        assert rebuilt.from_dict({"targetFileSize": 1, "targetFilePath": "t", "targetFileName": "n", "targetFileChecksum": "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2"}) == False
        assert rebuilt.from_dict({}) == False

        assert "targetFileSize: 88" in str(self.jsonLogFileEvent)
        self.jsonLogFileEvent._targetFileSize = "invalid"
        assert self.jsonLogFileEvent.check_targetFileSize_conformity() == False
        assert self.jsonLogFileEvent.check_attributes_conformity() == False
        assert str(self.jsonLogFileEvent) == "class not conform"


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonLogFileEvent, FileEvent)
        assert isinstance(self.jsonLogFileEvent, JsonFileEvent)
        assert isinstance(self.jsonLogFileEvent, LogFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.log")
            assert JsonLogFileTool.append_log_entry(filePath, "start", level="INFO") == True
            assert JsonLogFileTool.append_log_entry(filePath, "failure", level="ERROR") == True
            sourceFile = JsonLogFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonLogFileEvent.set_target_from_file, self.jsonLogFileEvent.set_target_from_instance):
            self.jsonLogFileEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileEvent.targetJsonIsValid == True
            assert self.jsonLogFileEvent.targetJsonRootType == "lines"
            assert self.jsonLogFileEvent.targetJsonLength == 2

            checksum = self.jsonLogFileEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonLogFileEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonLogFileEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonLogFileEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonLogFileEvent, attrName, newValue)
            assert getattr(self.jsonLogFileEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileEvent, attrName, badValue)

            assert getattr(self.jsonLogFileEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileEvent, attrName)
            assert getattr(self.jsonLogFileEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileEvent.check_attributes_conformity() == False
            assert self.jsonLogFileEvent.to_dict() == {}
            assert str(self.jsonLogFileEvent) == "class not conform"

            setattr(self.jsonLogFileEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonLogFileEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonLogFileEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonLogFileEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileEvent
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

        for setTarget in (self.jsonLogFileEvent.set_target_from_file, self.jsonLogFileEvent.set_target_from_instance):
            self.jsonLogFileEvent.update({"targetLogIsValid": False, "targetLogEntryCount": -1, "targetLogDamagedLineCount": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonLogFileEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonLogFileEvent.targetFilePath == sourceFile.filePath
            assert self.jsonLogFileEvent.targetLogIsValid == True
            assert self.jsonLogFileEvent.targetLogEntryCount == 2
            assert self.jsonLogFileEvent.targetLogDamagedLineCount == 0

            assert setTarget(damagedFile) == True
            assert self.jsonLogFileEvent.targetLogIsValid == False
            assert self.jsonLogFileEvent.targetLogEntryCount == 2
            assert self.jsonLogFileEvent.targetLogDamagedLineCount == 1

            checksum = self.jsonLogFileEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonLogFileEvent.checksum == checksum


    def test_target_log_creation(self):
        defaultInstance = JsonLogFileEvent()
        assert defaultInstance.targetLogIsValid == False
        assert defaultInstance.targetLogEntryCount == -1
        assert defaultInstance.targetLogDamagedLineCount == -1

        with self.assertRaises(TypeError):
            JsonLogFileEvent(targetLogIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonLogFileEvent(targetLogEntryCount="bad_int")
        with self.assertRaises(TypeError):
            JsonLogFileEvent(targetLogDamagedLineCount="bad_int")


    def test_target_log_properties(self):
        for attrName, newValue, badValue in [
            ("targetLogIsValid", False, "bad_bool"),
            ("targetLogEntryCount", 5, "bad_int"),
            ("targetLogDamagedLineCount", 4, "bad_int"),
        ]:
            setattr(self.jsonLogFileEvent, attrName, newValue)
            assert getattr(self.jsonLogFileEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonLogFileEvent, attrName, badValue)

            assert getattr(self.jsonLogFileEvent, attrName) == newValue


    def test_target_log_conformity(self):
        for attrName, badValue in [
            ("targetLogIsValid", "bad_bool"),
            ("targetLogEntryCount", "bad_int"),
            ("targetLogDamagedLineCount", "bad_int"),
        ]:
            goodValue = getattr(self.jsonLogFileEvent, attrName)
            assert getattr(self.jsonLogFileEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonLogFileEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonLogFileEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonLogFileEvent.check_attributes_conformity() == False
            assert self.jsonLogFileEvent.to_dict() == {}
            assert str(self.jsonLogFileEvent) == "class not conform"

            setattr(self.jsonLogFileEvent, f"_{attrName}", goodValue)
            assert self.jsonLogFileEvent.check_attributes_conformity() == True


    def test_target_log_transfer_and_update(self):
        assert self.jsonLogFileEvent.update({"targetLogIsValid": True, "targetLogEntryCount": 3, "targetLogDamagedLineCount": 1}) == True

        data = self.jsonLogFileEvent.to_dict()
        assert data["targetLogIsValid"] == True
        assert data["targetLogEntryCount"] == 3
        assert data["targetLogDamagedLineCount"] == 1

        rebuilt = JsonLogFileEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonLogFileEvent
        assert rebuilt.targetLogEntryCount == 3

        assert "targetLogIsValid: True" in str(rebuilt)
        assert "targetLogEntryCount: 3" in str(rebuilt)
        assert "targetLogDamagedLineCount: 1" in str(rebuilt)


    def test_target_log_refusals(self):
        data = self.jsonLogFileEvent.to_dict()
        checksum = self.jsonLogFileEvent.checksum

        assert self.jsonLogFileEvent.update("not_a_dict") == False
        assert self.jsonLogFileEvent.update({"unknownKey": 1}) == False
        assert self.jsonLogFileEvent.from_dict("not_a_dict") == False
        assert self.jsonLogFileEvent.from_dict({"targetLogIsValid": False}) == False
        assert self.jsonLogFileEvent.checksum == checksum

        with mock.patch.object(JsonFileEvent, "to_dict", return_value=False):
            assert self.jsonLogFileEvent.to_dict() == {}
        with mock.patch.object(JsonFileEvent, "from_dict", return_value=False):
            assert self.jsonLogFileEvent.from_dict(data) == False
        with mock.patch.object(JsonFileEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonLogFileEvent.check_attributes_conformity() == False

        self.jsonLogFileEvent.lock()
        assert self.jsonLogFileEvent.update({"targetLogIsValid": False}) == False
        assert self.jsonLogFileEvent.from_dict(data) == False