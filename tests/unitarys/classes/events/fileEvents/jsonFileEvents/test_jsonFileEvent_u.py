"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileEvent import *

class Test_jsonFileEvent_u(unittest.TestCase):
    """
        testing class of the JsonFileEvent

            attribute:
                jsonFileEvent: class to test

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
        self.jsonFileEvent = JsonFileEvent(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetFilePath="data/sensor.json",
            targetFileName="sensor.json",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="target-file-uuid-1234",
            targetClassName="SensorFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="jsonFileEvent",
            event="json file event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonFileEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileEvent",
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
        assert isinstance(self.jsonFileEvent, JsonFileEvent)
        assert isinstance(self.jsonFileEvent, ClassEvent)
        assert isinstance(self.jsonFileEvent, Event)
        assert isinstance(self.jsonFileEvent, MainClass)
        assert isinstance(self.jsonFileEvent, Exception)

        assert self.jsonFileEvent.targetFilePath == "data/sensor.json"
        assert self.jsonFileEvent.targetFileName == "sensor.json"
        assert self.jsonFileEvent.targetFileSize == 100
        assert self.jsonFileEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonFileEvent.targetId == 42
        assert self.jsonFileEvent.targetClassUuid == "target-file-uuid-1234"
        assert self.jsonFileEvent.eventType == "jsonFileEvent"
        assert self.jsonFileEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonFileEvent(readOnly=False)
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.targetFileName == ""
        assert defaultEvt.targetFileSize == -1
        assert defaultEvt.targetFileChecksum == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "jsonFileEvent"
        assert defaultEvt.event == "json file event"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonFileEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonFileEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonFileEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonFileEvent(targetFileChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.jsonFileEvent.targetFileSize = 200
        assert self.jsonFileEvent.targetFileSize == 200
        with self.assertRaises(TypeError):
            self.jsonFileEvent.targetFileSize = "bad"

        self.jsonFileEvent.targetFilePath = "error"
        assert self.jsonFileEvent.targetFilePath == "error"
        with self.assertRaises(TypeError):
            self.jsonFileEvent.targetFilePath = 123

        self.jsonFileEvent.targetFileName = "system error"
        assert self.jsonFileEvent.targetFileName == "system error"
        with self.assertRaises(TypeError):
            self.jsonFileEvent.targetFileName = 123

        self.jsonFileEvent.targetFileChecksum = "5.0.0"
        assert self.jsonFileEvent.targetFileChecksum == "5.0.0"
        with self.assertRaises(TypeError):
            self.jsonFileEvent.targetFileChecksum = 123

        self.jsonFileEvent.lock()
        for attr, val in [("targetFileSize", 1), ("targetFilePath", "x"), ("targetFileName", "x"), ("targetFileChecksum", "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2")]:
            with self.assertRaises(PermissionError):
                setattr(self.jsonFileEvent, attr, val)
                
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileEvent.to_dict()
        createdEvt = JsonFileEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvt, JsonFileEvent)
        assert isinstance(createdEvt, ClassEvent)
        assert isinstance(createdEvt, Event)
        assert createdEvt.uuid == self.jsonFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        assert createdEvt.targetClassUuid == "target-file-uuid-1234"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            JsonFileEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileEvent.__init_from_dict__({"targetFileSize": 100})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = JsonFileEvent.__init_from_json__(self.jsonFileEvent.to_json())
        assert isinstance(createdEvt, JsonFileEvent)
        assert createdEvt.uuid == self.jsonFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            JsonFileEvent.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = JsonFileEvent.__init_from_bytes__(self.jsonFileEvent.to_bytes())
        assert isinstance(createdEvt, JsonFileEvent)
        assert createdEvt.uuid == self.jsonFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            JsonFileEvent.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_set_target_from_instance(self):
        sourceFile = JsonFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.jsonFileEvent.set_target_from_instance(sourceFile) == True
        assert self.jsonFileEvent.targetId == 55
        assert self.jsonFileEvent.targetClassUuid == sourceFile.uuid
        assert self.jsonFileEvent.targetFilePath == sourceFile.filePath
        assert self.jsonFileEvent.targetFileName == sourceFile.fileName
        assert self.jsonFileEvent.targetFileSize == sourceFile.fileSize
        assert self.jsonFileEvent.targetFileChecksum == sourceFile.fileChecksum

        assert self.jsonFileEvent.set_target_from_instance(MainClass(id=9)) == False
        assert self.jsonFileEvent.set_target_from_instance("not_an_instance") == False
        assert self.jsonFileEvent.targetId == 55
        assert self.jsonFileEvent.targetFileSize == sourceFile.fileSize

        self.jsonFileEvent.lock()
        assert self.jsonFileEvent.set_target_from_instance(sourceFile) == False

    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.jsonFileEvent.check_targetFilePath_conformity() == True
        assert self.jsonFileEvent.check_targetFileName_conformity() == True
        assert self.jsonFileEvent.check_targetFileSize_conformity() == True
        assert self.jsonFileEvent.check_targetFileChecksum_conformity() == True
        assert self.jsonFileEvent.check_attributes_conformity() == True

        sourceFile = JsonFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.jsonFileEvent.set_target_from_file(sourceFile) == True
        assert self.jsonFileEvent.targetId == 55
        assert self.jsonFileEvent.targetClassUuid == sourceFile.uuid
        assert self.jsonFileEvent.targetClassName == "CustomFile"
        assert self.jsonFileEvent.targetFilePath == sourceFile.filePath
        assert self.jsonFileEvent.targetFileName == sourceFile.fileName
        assert self.jsonFileEvent.targetFileSize == sourceFile.fileSize
        assert self.jsonFileEvent.targetFileChecksum == sourceFile.fileChecksum
        assert self.jsonFileEvent.set_target_from_file("not_a_file") == False

        assert self.jsonFileEvent.update({"targetFileSize": 88, "targetFilePath": "t2", "targetFileName": "n2", "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"}) == True
        assert self.jsonFileEvent.targetFileSize == 88
        assert self.jsonFileEvent.update({"subEvent": "parentUpdated"}) == True
        assert self.jsonFileEvent.subEvent == "parentUpdated"

        exported = self.jsonFileEvent.to_dict()
        rebuilt = JsonFileEvent(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.jsonFileEvent
        assert rebuilt.from_dict({"targetFileSize": 1, "targetFilePath": "t", "targetFileName": "n", "targetFileChecksum": "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2"}) == False
        assert rebuilt.from_dict({}) == False

        assert "targetFileSize: 88" in str(self.jsonFileEvent)
        self.jsonFileEvent._targetFileSize = "invalid"
        assert self.jsonFileEvent.check_targetFileSize_conformity() == False
        assert self.jsonFileEvent.check_attributes_conformity() == False
        assert str(self.jsonFileEvent) == "class not conform"


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonFileEvent, FileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.jsonFileEvent.set_target_from_file, self.jsonFileEvent.set_target_from_instance):
            self.jsonFileEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonFileEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonFileEvent.targetFilePath == sourceFile.filePath
            assert self.jsonFileEvent.targetJsonIsValid == True
            assert self.jsonFileEvent.targetJsonRootType == "object"
            assert self.jsonFileEvent.targetJsonLength == 2

            checksum = self.jsonFileEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonFileEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonFileEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonFileEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonFileEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonFileEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonFileEvent, attrName, newValue)
            assert getattr(self.jsonFileEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonFileEvent, attrName, badValue)

            assert getattr(self.jsonFileEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonFileEvent, attrName)
            assert getattr(self.jsonFileEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonFileEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonFileEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonFileEvent.check_attributes_conformity() == False
            assert self.jsonFileEvent.to_dict() == {}
            assert str(self.jsonFileEvent) == "class not conform"

            setattr(self.jsonFileEvent, f"_{attrName}", goodValue)
            assert self.jsonFileEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonFileEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonFileEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonFileEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonFileEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    def test_target_json_refusals(self):
        data = self.jsonFileEvent.to_dict()
        checksum = self.jsonFileEvent.checksum

        assert self.jsonFileEvent.update("not_a_dict") == False
        assert self.jsonFileEvent.update({"unknownKey": 1}) == False
        assert self.jsonFileEvent.from_dict("not_a_dict") == False
        assert self.jsonFileEvent.from_dict({"targetJsonIsValid": False}) == False
        assert self.jsonFileEvent.checksum == checksum

        with mock.patch.object(FileEvent, "to_dict", return_value=False):
            assert self.jsonFileEvent.to_dict() == {}
        with mock.patch.object(FileEvent, "from_dict", return_value=False):
            assert self.jsonFileEvent.from_dict(data) == False
        with mock.patch.object(FileEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonFileEvent.check_attributes_conformity() == False

        self.jsonFileEvent.lock()
        assert self.jsonFileEvent.update({"targetJsonIsValid": False}) == False
        assert self.jsonFileEvent.from_dict(data) == False
