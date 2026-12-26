"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileEvent import *

class Test_jsonConfigFileEvent_u(unittest.TestCase):
    """
        testing class of the JsonConfigFileEvent

            attribute:
                jsonConfigFileEvent: class to test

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
        self.jsonConfigFileEvent = JsonConfigFileEvent(
            id=1,
            targetJsonIsValid=True,
            targetJsonRootType="object",
            targetJsonLength=2,
            targetConfigIsValid=True,
            targetConfigFormat="json",
            targetConfigIsComplete=True,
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
            eventType="jsonConfigFileEvent",
            event="json config file event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="JsonConfigFileEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonConfigFileEvent",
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
        assert isinstance(self.jsonConfigFileEvent, JsonConfigFileEvent)
        assert isinstance(self.jsonConfigFileEvent, ClassEvent)
        assert isinstance(self.jsonConfigFileEvent, Event)
        assert isinstance(self.jsonConfigFileEvent, MainClass)
        assert isinstance(self.jsonConfigFileEvent, Exception)

        assert self.jsonConfigFileEvent.targetFilePath == "data/sensor.json"
        assert self.jsonConfigFileEvent.targetFileName == "sensor.json"
        assert self.jsonConfigFileEvent.targetFileSize == 100
        assert self.jsonConfigFileEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.jsonConfigFileEvent.targetId == 42
        assert self.jsonConfigFileEvent.targetClassUuid == "target-file-uuid-1234"
        assert self.jsonConfigFileEvent.eventType == "jsonConfigFileEvent"
        assert self.jsonConfigFileEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = JsonConfigFileEvent(readOnly=False)
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.targetFileName == ""
        assert defaultEvt.targetFileSize == -1
        assert defaultEvt.targetFileChecksum == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "jsonConfigFileEvent"
        assert defaultEvt.event == "json config file event"
        assert defaultEvt.isConform == True

        with self.assertRaises(JsonConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            JsonConfigFileEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            JsonConfigFileEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            JsonConfigFileEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            JsonConfigFileEvent(targetFileChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.jsonConfigFileEvent.targetFileSize = 200
        assert self.jsonConfigFileEvent.targetFileSize == 200
        with self.assertRaises(TypeError):
            self.jsonConfigFileEvent.targetFileSize = "bad"

        self.jsonConfigFileEvent.targetFilePath = "error"
        assert self.jsonConfigFileEvent.targetFilePath == "error"
        with self.assertRaises(TypeError):
            self.jsonConfigFileEvent.targetFilePath = 123

        self.jsonConfigFileEvent.targetFileName = "system error"
        assert self.jsonConfigFileEvent.targetFileName == "system error"
        with self.assertRaises(TypeError):
            self.jsonConfigFileEvent.targetFileName = 123

        self.jsonConfigFileEvent.targetFileChecksum = "5.0.0"
        assert self.jsonConfigFileEvent.targetFileChecksum == "5.0.0"
        with self.assertRaises(TypeError):
            self.jsonConfigFileEvent.targetFileChecksum = 123

        self.jsonConfigFileEvent.lock()
        for attr, val in [("targetFileSize", 1), ("targetFilePath", "x"), ("targetFileName", "x"), ("targetFileChecksum", "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2")]:
            with self.assertRaises(PermissionError):
                setattr(self.jsonConfigFileEvent, attr, val)
                
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonConfigFileEvent.to_dict()
        createdEvt = JsonConfigFileEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvt, JsonConfigFileEvent)
        assert isinstance(createdEvt, ClassEvent)
        assert isinstance(createdEvt, Event)
        assert createdEvt.uuid == self.jsonConfigFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        assert createdEvt.targetClassUuid == "target-file-uuid-1234"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            JsonConfigFileEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonConfigFileEvent.__init_from_dict__({"targetFileSize": 100})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = JsonConfigFileEvent.__init_from_json__(self.jsonConfigFileEvent.to_json())
        assert isinstance(createdEvt, JsonConfigFileEvent)
        assert createdEvt.uuid == self.jsonConfigFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            JsonConfigFileEvent.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = JsonConfigFileEvent.__init_from_bytes__(self.jsonConfigFileEvent.to_bytes())
        assert isinstance(createdEvt, JsonConfigFileEvent)
        assert createdEvt.uuid == self.jsonConfigFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            JsonConfigFileEvent.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_set_target_from_instance(self):
        sourceFile = JsonConfigFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.jsonConfigFileEvent.set_target_from_instance(sourceFile) == True
        assert self.jsonConfigFileEvent.targetId == 55
        assert self.jsonConfigFileEvent.targetClassUuid == sourceFile.uuid
        assert self.jsonConfigFileEvent.targetFilePath == sourceFile.filePath
        assert self.jsonConfigFileEvent.targetFileName == sourceFile.fileName
        assert self.jsonConfigFileEvent.targetFileSize == sourceFile.fileSize
        assert self.jsonConfigFileEvent.targetFileChecksum == sourceFile.fileChecksum

        assert self.jsonConfigFileEvent.set_target_from_instance(MainClass(id=9)) == False
        assert self.jsonConfigFileEvent.set_target_from_instance("not_an_instance") == False
        assert self.jsonConfigFileEvent.targetId == 55
        assert self.jsonConfigFileEvent.targetFileSize == sourceFile.fileSize

        self.jsonConfigFileEvent.lock()
        assert self.jsonConfigFileEvent.set_target_from_instance(sourceFile) == False

    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.jsonConfigFileEvent.check_targetFilePath_conformity() == True
        assert self.jsonConfigFileEvent.check_targetFileName_conformity() == True
        assert self.jsonConfigFileEvent.check_targetFileSize_conformity() == True
        assert self.jsonConfigFileEvent.check_targetFileChecksum_conformity() == True
        assert self.jsonConfigFileEvent.check_attributes_conformity() == True

        sourceFile = JsonConfigFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.jsonConfigFileEvent.set_target_from_file(sourceFile) == True
        assert self.jsonConfigFileEvent.targetId == 55
        assert self.jsonConfigFileEvent.targetClassUuid == sourceFile.uuid
        assert self.jsonConfigFileEvent.targetClassName == "CustomFile"
        assert self.jsonConfigFileEvent.targetFilePath == sourceFile.filePath
        assert self.jsonConfigFileEvent.targetFileName == sourceFile.fileName
        assert self.jsonConfigFileEvent.targetFileSize == sourceFile.fileSize
        assert self.jsonConfigFileEvent.targetFileChecksum == sourceFile.fileChecksum
        assert self.jsonConfigFileEvent.set_target_from_file("not_a_file") == False

        assert self.jsonConfigFileEvent.update({"targetFileSize": 88, "targetFilePath": "t2", "targetFileName": "n2", "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"}) == True
        assert self.jsonConfigFileEvent.targetFileSize == 88
        assert self.jsonConfigFileEvent.update({"subEvent": "parentUpdated"}) == True
        assert self.jsonConfigFileEvent.subEvent == "parentUpdated"

        exported = self.jsonConfigFileEvent.to_dict()
        rebuilt = JsonConfigFileEvent(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.jsonConfigFileEvent
        assert rebuilt.from_dict({"targetFileSize": 1, "targetFilePath": "t", "targetFileName": "n", "targetFileChecksum": "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2"}) == False
        assert rebuilt.from_dict({}) == False

        assert "targetFileSize: 88" in str(self.jsonConfigFileEvent)
        self.jsonConfigFileEvent._targetFileSize = "invalid"
        assert self.jsonConfigFileEvent.check_targetFileSize_conformity() == False
        assert self.jsonConfigFileEvent.check_attributes_conformity() == False
        assert str(self.jsonConfigFileEvent) == "class not conform"


    """target json tests"""
    def test_file_heritage(self):
        assert isinstance(self.jsonConfigFileEvent, FileEvent)
        assert isinstance(self.jsonConfigFileEvent, JsonFileEvent)
        assert isinstance(self.jsonConfigFileEvent, ConfigFileEvent)


    def test_set_target_from_json_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = JsonFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileEvent.set_target_from_file, self.jsonConfigFileEvent.set_target_from_instance):
            self.jsonConfigFileEvent.update({"targetJsonIsValid": False, "targetJsonRootType": "", "targetJsonLength": -1})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileEvent.targetJsonIsValid == True
            assert self.jsonConfigFileEvent.targetJsonRootType == "object"
            assert self.jsonConfigFileEvent.targetJsonLength == 2

            checksum = self.jsonConfigFileEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileEvent.checksum == checksum


    def test_target_json_creation(self):
        defaultInstance = JsonConfigFileEvent()
        assert defaultInstance.targetJsonIsValid == False
        assert defaultInstance.targetJsonRootType == ""
        assert defaultInstance.targetJsonLength == -1

        with self.assertRaises(TypeError):
            JsonConfigFileEvent(targetJsonIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileEvent(targetJsonRootType=123)
        with self.assertRaises(TypeError):
            JsonConfigFileEvent(targetJsonLength="bad_int")


    def test_target_json_properties(self):
        for attrName, newValue, badValue in [
            ("targetJsonIsValid", False, "bad_bool"),
            ("targetJsonRootType", "array", 123),
            ("targetJsonLength", 5, "bad_int"),
        ]:
            setattr(self.jsonConfigFileEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileEvent, attrName) == newValue


    def test_target_json_conformity(self):
        for attrName, badValue in [
            ("targetJsonIsValid", "bad_bool"),
            ("targetJsonRootType", 123),
            ("targetJsonLength", "bad_int"),
        ]:
            goodValue = getattr(self.jsonConfigFileEvent, attrName)
            assert getattr(self.jsonConfigFileEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileEvent.to_dict() == {}
            assert str(self.jsonConfigFileEvent) == "class not conform"

            setattr(self.jsonConfigFileEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileEvent.check_attributes_conformity() == True


    def test_target_json_transfer_and_update(self):
        assert self.jsonConfigFileEvent.update({"targetJsonIsValid": True, "targetJsonRootType": "array", "targetJsonLength": 7}) == True

        data = self.jsonConfigFileEvent.to_dict()
        assert data["targetJsonIsValid"] == True
        assert data["targetJsonRootType"] == "array"
        assert data["targetJsonLength"] == 7

        rebuilt = JsonConfigFileEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileEvent
        assert rebuilt.targetJsonRootType == "array"

        assert "targetJsonIsValid: True" in str(rebuilt)
        assert "targetJsonRootType: array" in str(rebuilt)
        assert "targetJsonLength: 7" in str(rebuilt)


    """target config tests"""
    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.json")
            FileTool.write_file(filePath, '{"name": "senna", "level": 3}')
            sourceFile = JsonConfigFile(filePath=filePath)
            basicFile = ConfigFile(filePath=filePath)

        for setTarget in (self.jsonConfigFileEvent.set_target_from_file, self.jsonConfigFileEvent.set_target_from_instance):
            self.jsonConfigFileEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.jsonConfigFileEvent.targetClassUuid == sourceFile.uuid
            assert self.jsonConfigFileEvent.targetFilePath == sourceFile.filePath
            assert self.jsonConfigFileEvent.targetConfigIsValid == True
            assert self.jsonConfigFileEvent.targetConfigFormat == "json"
            assert self.jsonConfigFileEvent.targetConfigIsComplete == True

            checksum = self.jsonConfigFileEvent.checksum
            assert setTarget(basicFile) == False
            assert self.jsonConfigFileEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = JsonConfigFileEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            JsonConfigFileEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            JsonConfigFileEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            JsonConfigFileEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.jsonConfigFileEvent, attrName, newValue)
            assert getattr(self.jsonConfigFileEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.jsonConfigFileEvent, attrName, badValue)

            assert getattr(self.jsonConfigFileEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.jsonConfigFileEvent, attrName)
            assert getattr(self.jsonConfigFileEvent, f"check_{attrName}_conformity")() == True

            setattr(self.jsonConfigFileEvent, f"_{attrName}", badValue)
            assert getattr(self.jsonConfigFileEvent, f"check_{attrName}_conformity")() == False
            assert self.jsonConfigFileEvent.check_attributes_conformity() == False
            assert self.jsonConfigFileEvent.to_dict() == {}
            assert str(self.jsonConfigFileEvent) == "class not conform"

            setattr(self.jsonConfigFileEvent, f"_{attrName}", goodValue)
            assert self.jsonConfigFileEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.jsonConfigFileEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.jsonConfigFileEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = JsonConfigFileEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.jsonConfigFileEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.jsonConfigFileEvent.to_dict()
        checksum = self.jsonConfigFileEvent.checksum

        assert self.jsonConfigFileEvent.update("not_a_dict") == False
        assert self.jsonConfigFileEvent.update({"unknownKey": 1}) == False
        assert self.jsonConfigFileEvent.from_dict("not_a_dict") == False
        assert self.jsonConfigFileEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileEvent.checksum == checksum

        with mock.patch.object(JsonFileEvent, "to_dict", return_value=False):
            assert self.jsonConfigFileEvent.to_dict() == {}
        with mock.patch.object(JsonFileEvent, "from_dict", return_value=False):
            assert self.jsonConfigFileEvent.from_dict(data) == False
        with mock.patch.object(JsonFileEvent, "check_attributes_conformity", return_value=False):
            assert self.jsonConfigFileEvent.check_attributes_conformity() == False

        self.jsonConfigFileEvent.lock()
        assert self.jsonConfigFileEvent.update({"targetConfigIsValid": False}) == False
        assert self.jsonConfigFileEvent.from_dict(data) == False