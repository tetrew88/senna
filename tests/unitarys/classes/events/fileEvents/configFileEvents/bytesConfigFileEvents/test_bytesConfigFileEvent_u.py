"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileEvent import *

class Test_bytesConfigFileEvent_u(unittest.TestCase):
    """
        testing class of the BytesConfigFileEvent

            attribute:
                bytesConfigFileEvent: class to test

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
        self.bytesConfigFileEvent = BytesConfigFileEvent(
            id=1,
            targetBytesIsAnalyzed=True,
            targetBytesFormat="png",
            targetBytesIsBinary=True,
            targetConfigIsValid=True,
            targetConfigFormat="bytes",
            targetConfigIsComplete=True,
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
            eventType="bytesConfigFileEvent",
            event="bytes config file event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="BytesConfigFileEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesConfigFileEvent",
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
        assert isinstance(self.bytesConfigFileEvent, BytesConfigFileEvent)
        assert isinstance(self.bytesConfigFileEvent, ClassEvent)
        assert isinstance(self.bytesConfigFileEvent, Event)
        assert isinstance(self.bytesConfigFileEvent, MainClass)
        assert isinstance(self.bytesConfigFileEvent, Exception)

        assert self.bytesConfigFileEvent.targetFilePath == "data/sensor.bin"
        assert self.bytesConfigFileEvent.targetFileName == "sensor.bin"
        assert self.bytesConfigFileEvent.targetFileSize == 100
        assert self.bytesConfigFileEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.bytesConfigFileEvent.targetId == 42
        assert self.bytesConfigFileEvent.targetClassUuid == "target-file-uuid-1234"
        assert self.bytesConfigFileEvent.eventType == "bytesConfigFileEvent"
        assert self.bytesConfigFileEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = BytesConfigFileEvent(readOnly=False)
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.targetFileName == ""
        assert defaultEvt.targetFileSize == -1
        assert defaultEvt.targetFileChecksum == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "bytesConfigFileEvent"
        assert defaultEvt.event == "bytes config file event"
        assert defaultEvt.isConform == True

        with self.assertRaises(BytesConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            BytesConfigFileEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            BytesConfigFileEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            BytesConfigFileEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            BytesConfigFileEvent(targetFileChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.bytesConfigFileEvent.targetFileSize = 200
        assert self.bytesConfigFileEvent.targetFileSize == 200
        with self.assertRaises(TypeError):
            self.bytesConfigFileEvent.targetFileSize = "bad"

        self.bytesConfigFileEvent.targetFilePath = "error"
        assert self.bytesConfigFileEvent.targetFilePath == "error"
        with self.assertRaises(TypeError):
            self.bytesConfigFileEvent.targetFilePath = 123

        self.bytesConfigFileEvent.targetFileName = "system error"
        assert self.bytesConfigFileEvent.targetFileName == "system error"
        with self.assertRaises(TypeError):
            self.bytesConfigFileEvent.targetFileName = 123

        self.bytesConfigFileEvent.targetFileChecksum = "5.0.0"
        assert self.bytesConfigFileEvent.targetFileChecksum == "5.0.0"
        with self.assertRaises(TypeError):
            self.bytesConfigFileEvent.targetFileChecksum = 123

        self.bytesConfigFileEvent.lock()
        for attr, val in [("targetFileSize", 1), ("targetFilePath", "x"), ("targetFileName", "x"), ("targetFileChecksum", "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2")]:
            with self.assertRaises(PermissionError):
                setattr(self.bytesConfigFileEvent, attr, val)
                
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesConfigFileEvent.to_dict()
        createdEvt = BytesConfigFileEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvt, BytesConfigFileEvent)
        assert isinstance(createdEvt, ClassEvent)
        assert isinstance(createdEvt, Event)
        assert createdEvt.uuid == self.bytesConfigFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        assert createdEvt.targetClassUuid == "target-file-uuid-1234"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            BytesConfigFileEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesConfigFileEvent.__init_from_dict__({"targetFileSize": 100})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = BytesConfigFileEvent.__init_from_json__(self.bytesConfigFileEvent.to_json())
        assert isinstance(createdEvt, BytesConfigFileEvent)
        assert createdEvt.uuid == self.bytesConfigFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            BytesConfigFileEvent.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = BytesConfigFileEvent.__init_from_bytes__(self.bytesConfigFileEvent.to_bytes())
        assert isinstance(createdEvt, BytesConfigFileEvent)
        assert createdEvt.uuid == self.bytesConfigFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            BytesConfigFileEvent.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_set_target_from_instance(self):
        sourceFile = BytesConfigFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.bytesConfigFileEvent.set_target_from_instance(sourceFile) == True
        assert self.bytesConfigFileEvent.targetId == 55
        assert self.bytesConfigFileEvent.targetClassUuid == sourceFile.uuid
        assert self.bytesConfigFileEvent.targetFilePath == sourceFile.filePath
        assert self.bytesConfigFileEvent.targetFileName == sourceFile.fileName
        assert self.bytesConfigFileEvent.targetFileSize == sourceFile.fileSize
        assert self.bytesConfigFileEvent.targetFileChecksum == sourceFile.fileChecksum

        assert self.bytesConfigFileEvent.set_target_from_instance(MainClass(id=9)) == False
        assert self.bytesConfigFileEvent.set_target_from_instance("not_an_instance") == False
        assert self.bytesConfigFileEvent.targetId == 55
        assert self.bytesConfigFileEvent.targetFileSize == sourceFile.fileSize

        self.bytesConfigFileEvent.lock()
        assert self.bytesConfigFileEvent.set_target_from_instance(sourceFile) == False

    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.bytesConfigFileEvent.check_targetFilePath_conformity() == True
        assert self.bytesConfigFileEvent.check_targetFileName_conformity() == True
        assert self.bytesConfigFileEvent.check_targetFileSize_conformity() == True
        assert self.bytesConfigFileEvent.check_targetFileChecksum_conformity() == True
        assert self.bytesConfigFileEvent.check_attributes_conformity() == True

        sourceFile = BytesConfigFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.bytesConfigFileEvent.set_target_from_file(sourceFile) == True
        assert self.bytesConfigFileEvent.targetId == 55
        assert self.bytesConfigFileEvent.targetClassUuid == sourceFile.uuid
        assert self.bytesConfigFileEvent.targetClassName == "CustomFile"
        assert self.bytesConfigFileEvent.targetFilePath == sourceFile.filePath
        assert self.bytesConfigFileEvent.targetFileName == sourceFile.fileName
        assert self.bytesConfigFileEvent.targetFileSize == sourceFile.fileSize
        assert self.bytesConfigFileEvent.targetFileChecksum == sourceFile.fileChecksum
        assert self.bytesConfigFileEvent.set_target_from_file("not_a_file") == False

        assert self.bytesConfigFileEvent.update({"targetFileSize": 88, "targetFilePath": "t2", "targetFileName": "n2", "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"}) == True
        assert self.bytesConfigFileEvent.targetFileSize == 88
        assert self.bytesConfigFileEvent.update({"subEvent": "parentUpdated"}) == True
        assert self.bytesConfigFileEvent.subEvent == "parentUpdated"

        exported = self.bytesConfigFileEvent.to_dict()
        rebuilt = BytesConfigFileEvent(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.bytesConfigFileEvent
        assert rebuilt.from_dict({"targetFileSize": 1, "targetFilePath": "t", "targetFileName": "n", "targetFileChecksum": "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2"}) == False
        assert rebuilt.from_dict({}) == False

        assert "targetFileSize: 88" in str(self.bytesConfigFileEvent)
        self.bytesConfigFileEvent._targetFileSize = "invalid"
        assert self.bytesConfigFileEvent.check_targetFileSize_conformity() == False
        assert self.bytesConfigFileEvent.check_attributes_conformity() == False
        assert str(self.bytesConfigFileEvent) == "class not conform"


    """target bytes tests"""
    def test_file_heritage(self):
        assert isinstance(self.bytesConfigFileEvent, FileEvent)
        assert isinstance(self.bytesConfigFileEvent, BytesFileEvent)
        assert isinstance(self.bytesConfigFileEvent, ConfigFileEvent)


    def test_set_target_from_bytes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = BytesFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileEvent.set_target_from_file, self.bytesConfigFileEvent.set_target_from_instance):
            self.bytesConfigFileEvent.update({"targetBytesIsAnalyzed": False, "targetBytesFormat": "", "targetBytesIsBinary": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileEvent.targetBytesIsAnalyzed == True
            assert self.bytesConfigFileEvent.targetBytesFormat == "png"
            assert self.bytesConfigFileEvent.targetBytesIsBinary == True

            checksum = self.bytesConfigFileEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileEvent.checksum == checksum


    def test_target_bytes_creation(self):
        defaultInstance = BytesConfigFileEvent()
        assert defaultInstance.targetBytesIsAnalyzed == False
        assert defaultInstance.targetBytesFormat == ""
        assert defaultInstance.targetBytesIsBinary == False

        with self.assertRaises(TypeError):
            BytesConfigFileEvent(targetBytesIsAnalyzed="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileEvent(targetBytesFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileEvent(targetBytesIsBinary="bad_bool")


    def test_target_bytes_properties(self):
        for attrName, newValue, badValue in [
            ("targetBytesIsAnalyzed", False, "bad_bool"),
            ("targetBytesFormat", "pdf", 123),
            ("targetBytesIsBinary", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileEvent, attrName) == newValue


    def test_target_bytes_conformity(self):
        for attrName, badValue in [
            ("targetBytesIsAnalyzed", "bad_bool"),
            ("targetBytesFormat", 123),
            ("targetBytesIsBinary", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileEvent, attrName)
            assert getattr(self.bytesConfigFileEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileEvent.to_dict() == {}
            assert str(self.bytesConfigFileEvent) == "class not conform"

            setattr(self.bytesConfigFileEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileEvent.check_attributes_conformity() == True


    def test_target_bytes_transfer_and_update(self):
        assert self.bytesConfigFileEvent.update({"targetBytesIsAnalyzed": True, "targetBytesFormat": "pdf", "targetBytesIsBinary": True}) == True

        data = self.bytesConfigFileEvent.to_dict()
        assert data["targetBytesIsAnalyzed"] == True
        assert data["targetBytesFormat"] == "pdf"
        assert data["targetBytesIsBinary"] == True

        rebuilt = BytesConfigFileEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileEvent
        assert rebuilt.targetBytesFormat == "pdf"

        assert "targetBytesIsAnalyzed: True" in str(rebuilt)
        assert "targetBytesFormat: pdf" in str(rebuilt)
        assert "targetBytesIsBinary: True" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.bin")
            BytesFileTool.write_bytes_file(filePath, b'{"name": "senna", "level": 3}')
            sourceFile = BytesConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.bytesConfigFileEvent.set_target_from_file, self.bytesConfigFileEvent.set_target_from_instance):
            self.bytesConfigFileEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.bytesConfigFileEvent.targetClassUuid == sourceFile.uuid
            assert self.bytesConfigFileEvent.targetFilePath == sourceFile.filePath
            assert self.bytesConfigFileEvent.targetConfigIsValid == True
            assert self.bytesConfigFileEvent.targetConfigFormat == "bytes"
            assert self.bytesConfigFileEvent.targetConfigIsComplete == True

            checksum = self.bytesConfigFileEvent.checksum
            assert setTarget(basicFile) == False
            assert self.bytesConfigFileEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = BytesConfigFileEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            BytesConfigFileEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            BytesConfigFileEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            BytesConfigFileEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.bytesConfigFileEvent, attrName, newValue)
            assert getattr(self.bytesConfigFileEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.bytesConfigFileEvent, attrName, badValue)

            assert getattr(self.bytesConfigFileEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.bytesConfigFileEvent, attrName)
            assert getattr(self.bytesConfigFileEvent, f"check_{attrName}_conformity")() == True

            setattr(self.bytesConfigFileEvent, f"_{attrName}", badValue)
            assert getattr(self.bytesConfigFileEvent, f"check_{attrName}_conformity")() == False
            assert self.bytesConfigFileEvent.check_attributes_conformity() == False
            assert self.bytesConfigFileEvent.to_dict() == {}
            assert str(self.bytesConfigFileEvent) == "class not conform"

            setattr(self.bytesConfigFileEvent, f"_{attrName}", goodValue)
            assert self.bytesConfigFileEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.bytesConfigFileEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.bytesConfigFileEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = BytesConfigFileEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.bytesConfigFileEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.bytesConfigFileEvent.to_dict()
        checksum = self.bytesConfigFileEvent.checksum

        assert self.bytesConfigFileEvent.update("not_a_dict") == False
        assert self.bytesConfigFileEvent.update({"unknownKey": 1}) == False
        assert self.bytesConfigFileEvent.from_dict("not_a_dict") == False
        assert self.bytesConfigFileEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileEvent.checksum == checksum

        with mock.patch.object(BytesFileEvent, "to_dict", return_value=False):
            assert self.bytesConfigFileEvent.to_dict() == {}
        with mock.patch.object(BytesFileEvent, "from_dict", return_value=False):
            assert self.bytesConfigFileEvent.from_dict(data) == False
        with mock.patch.object(BytesFileEvent, "check_attributes_conformity", return_value=False):
            assert self.bytesConfigFileEvent.check_attributes_conformity() == False

        self.bytesConfigFileEvent.lock()
        assert self.bytesConfigFileEvent.update({"targetConfigIsValid": False}) == False
        assert self.bytesConfigFileEvent.from_dict(data) == False