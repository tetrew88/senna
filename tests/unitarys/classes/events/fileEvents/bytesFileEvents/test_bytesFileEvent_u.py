"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileEvent import *

class Test_bytesFileEvent_u(unittest.TestCase):
    """
        testing class of the BytesFileEvent

            attribute:
                bytesFileEvent: class to test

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
        self.bytesFileEvent = BytesFileEvent(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetFilePath="data/sensor.bin",
            targetFileName="sensor.bin",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="target-file-uuid-1234",
            targetClassName="SensorFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="bytesFileEvent",
            event="bytes file event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesFileEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileEvent",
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
        assert isinstance(self.bytesFileEvent, BytesFileEvent)
        assert isinstance(self.bytesFileEvent, ClassEvent)
        assert isinstance(self.bytesFileEvent, Event)
        assert isinstance(self.bytesFileEvent, MainClass)
        assert isinstance(self.bytesFileEvent, Exception)

        assert self.bytesFileEvent.targetFilePath == "data/sensor.bin"
        assert self.bytesFileEvent.targetFileName == "sensor.bin"
        assert self.bytesFileEvent.targetFileSize == 100
        assert self.bytesFileEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesFileEvent.targetId == 42
        assert self.bytesFileEvent.targetClassUuid == "target-file-uuid-1234"
        assert self.bytesFileEvent.eventType == "bytesFileEvent"
        assert self.bytesFileEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesFileEvent(readOnly=False)
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.targetFileName == ""
        assert defaultEvt.targetFileSize == -1
        assert defaultEvt.targetFileChecksum == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "bytesFileEvent"
        assert defaultEvt.event == "bytes file event"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesFileEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesFileEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesFileEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesFileEvent(targetFileChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.bytesFileEvent.targetFileSize = 200
        assert self.bytesFileEvent.targetFileSize == 200
        with self.assertRaises(TypeError):
            self.bytesFileEvent.targetFileSize = "bad"

        self.bytesFileEvent.targetFilePath = "error"
        assert self.bytesFileEvent.targetFilePath == "error"
        with self.assertRaises(TypeError):
            self.bytesFileEvent.targetFilePath = 123

        self.bytesFileEvent.targetFileName = "system error"
        assert self.bytesFileEvent.targetFileName == "system error"
        with self.assertRaises(TypeError):
            self.bytesFileEvent.targetFileName = 123

        self.bytesFileEvent.targetFileChecksum = "5.0.0"
        assert self.bytesFileEvent.targetFileChecksum == "5.0.0"
        with self.assertRaises(TypeError):
            self.bytesFileEvent.targetFileChecksum = 123

        self.bytesFileEvent.lock()
        for attr, val in [("targetFileSize", 1), ("targetFilePath", "x"), ("targetFileName", "x"), ("targetFileChecksum", "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2")]:
            with self.assertRaises(PermissionError):
                setattr(self.bytesFileEvent, attr, val)
                
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileEvent.to_dict()
        createdEvt = BytesFileEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvt, BytesFileEvent)
        assert isinstance(createdEvt, ClassEvent)
        assert isinstance(createdEvt, Event)
        assert createdEvt.uuid == self.bytesFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        assert createdEvt.targetClassUuid == "target-file-uuid-1234"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            BytesFileEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileEvent.__init_from_dict__({"targetFileSize": 100})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = BytesFileEvent.__init_from_json__(self.bytesFileEvent.to_json())
        assert isinstance(createdEvt, BytesFileEvent)
        assert createdEvt.uuid == self.bytesFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            BytesFileEvent.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = BytesFileEvent.__init_from_bytes__(self.bytesFileEvent.to_bytes())
        assert isinstance(createdEvt, BytesFileEvent)
        assert createdEvt.uuid == self.bytesFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            BytesFileEvent.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_set_target_from_instance(self):
        sourceFile = BytesFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.bytesFileEvent.set_target_from_instance(sourceFile) == True
        assert self.bytesFileEvent.targetId == 55
        assert self.bytesFileEvent.targetClassUuid == sourceFile.uuid
        assert self.bytesFileEvent.targetFilePath == sourceFile.filePath
        assert self.bytesFileEvent.targetFileName == sourceFile.fileName
        assert self.bytesFileEvent.targetFileSize == sourceFile.fileSize
        assert self.bytesFileEvent.targetFileChecksum == sourceFile.fileChecksum

        assert self.bytesFileEvent.set_target_from_instance(MainClass(id=9)) == False
        assert self.bytesFileEvent.set_target_from_instance("not_an_instance") == False
        assert self.bytesFileEvent.targetId == 55
        assert self.bytesFileEvent.targetFileSize == sourceFile.fileSize

        self.bytesFileEvent.lock()
        assert self.bytesFileEvent.set_target_from_instance(sourceFile) == False

    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.bytesFileEvent.check_targetFilePath_conformity() == True
        assert self.bytesFileEvent.check_targetFileName_conformity() == True
        assert self.bytesFileEvent.check_targetFileSize_conformity() == True
        assert self.bytesFileEvent.check_targetFileChecksum_conformity() == True
        assert self.bytesFileEvent.check_attributes_conformity() == True

        sourceFile = BytesFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.bytesFileEvent.set_target_from_file(sourceFile) == True
        assert self.bytesFileEvent.targetId == 55
        assert self.bytesFileEvent.targetClassUuid == sourceFile.uuid
        assert self.bytesFileEvent.targetClassName == "CustomFile"
        assert self.bytesFileEvent.targetFilePath == sourceFile.filePath
        assert self.bytesFileEvent.targetFileName == sourceFile.fileName
        assert self.bytesFileEvent.targetFileSize == sourceFile.fileSize
        assert self.bytesFileEvent.targetFileChecksum == sourceFile.fileChecksum
        assert self.bytesFileEvent.set_target_from_file("not_a_file") == False

        assert self.bytesFileEvent.update({"targetFileSize": 88, "targetFilePath": "t2", "targetFileName": "n2", "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"}) == True
        assert self.bytesFileEvent.targetFileSize == 88
        assert self.bytesFileEvent.update({"subEvent": "parentUpdated"}) == True
        assert self.bytesFileEvent.subEvent == "parentUpdated"

        exported = self.bytesFileEvent.to_dict()
        rebuilt = BytesFileEvent(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.bytesFileEvent
        assert rebuilt.from_dict({"targetFileSize": 1, "targetFilePath": "t", "targetFileName": "n", "targetFileChecksum": "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2"}) == False
        assert rebuilt.from_dict({}) == False

        assert "targetFileSize: 88" in str(self.bytesFileEvent)
        self.bytesFileEvent._targetFileSize = "invalid"
        assert self.bytesFileEvent.check_targetFileSize_conformity() == False
        assert self.bytesFileEvent.check_attributes_conformity() == False
        assert str(self.bytesFileEvent) == "class not conform"


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesFileEvent, FileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.bytesFileEvent.set_target_from_file, self.bytesFileEvent.set_target_from_instance):
            self.bytesFileEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesFileEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesFileEvent.targetFilePath == sourceFile.filePath
            assert self.bytesFileEvent.targetBytesIsAnalyzed == True
            assert self.bytesFileEvent.targetBytesFormat == "png"
            assert self.bytesFileEvent.targetBytesIsBinary == True

            checksum = self.bytesFileEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesFileEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesFileEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesFileEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesFileEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesFileEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesFileEvent, attrName, newValue)
            assert getattr(self.bytesFileEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesFileEvent, attrName, badValue)

            assert getattr(self.bytesFileEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesFileEvent, attrName)
            assert getattr(self.bytesFileEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesFileEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesFileEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesFileEvent.check_attributes_conformity() == False
            assert self.bytesFileEvent.to_dict() == {}
            assert str(self.bytesFileEvent) == "class not conform"

            setattr(self.bytesFileEvent, f"_{attrName}", goodValue)
            assert self.bytesFileEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesFileEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesFileEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesFileEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesFileEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    def test_target_bytes_refusals(self):
        data = self.bytesFileEvent.to_dict()
        checksum = self.bytesFileEvent.checksum

        assert self.bytesFileEvent.update("not_a_dict") == False
        assert self.bytesFileEvent.update({"unknownKey": 1}) == False
        assert self.bytesFileEvent.from_dict("not_a_dict") == False
        assert self.bytesFileEvent.from_dict({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileEvent.checksum == checksum

        with mock.patch.object(FileEvent, "to_dict", return_value=False):
            assert self.bytesFileEvent.to_dict() == {}
        with mock.patch.object(FileEvent, "from_dict", return_value=False):
            assert self.bytesFileEvent.from_dict(data) == False
        with mock.patch.object(FileEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesFileEvent.check_attributes_conformity() == False

        self.bytesFileEvent.lock()
        assert self.bytesFileEvent.update({"targetBytesIsAnalyzed": False}) == False
        assert self.bytesFileEvent.from_dict(data) == False
