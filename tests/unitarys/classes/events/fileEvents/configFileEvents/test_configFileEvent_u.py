"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileEvent import *

class Test_configFileEvent_u(unittest.TestCase):
    """
        testing class of the ConfigFileEvent

            attribute:
                configFileEvent: class to test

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
        self.configFileEvent = ConfigFileEvent(
            id=1,
            targetConfigIsValid=True,
            targetConfigFormat="toml",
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
            eventType="configFileEvent",
            event="config file event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ConfigFileEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ConfigFileEvent",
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
        assert isinstance(self.configFileEvent, ConfigFileEvent)
        assert isinstance(self.configFileEvent, ClassEvent)
        assert isinstance(self.configFileEvent, Event)
        assert isinstance(self.configFileEvent, MainClass)
        assert isinstance(self.configFileEvent, Exception)

        assert self.configFileEvent.targetFilePath == "data/sensor.json"
        assert self.configFileEvent.targetFileName == "sensor.json"
        assert self.configFileEvent.targetFileSize == 100
        assert self.configFileEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.configFileEvent.targetId == 42
        assert self.configFileEvent.targetClassUuid == "target-file-uuid-1234"
        assert self.configFileEvent.eventType == "configFileEvent"
        assert self.configFileEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ConfigFileEvent(readOnly=False)
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.targetFileName == ""
        assert defaultEvt.targetFileSize == -1
        assert defaultEvt.targetFileChecksum == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "configFileEvent"
        assert defaultEvt.event == "config file event"
        assert defaultEvt.isConform == True

        with self.assertRaises(ConfigFileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ConfigFileEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            ConfigFileEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            ConfigFileEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            ConfigFileEvent(targetFileChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.configFileEvent.targetFileSize = 200
        assert self.configFileEvent.targetFileSize == 200
        with self.assertRaises(TypeError):
            self.configFileEvent.targetFileSize = "bad"

        self.configFileEvent.targetFilePath = "error"
        assert self.configFileEvent.targetFilePath == "error"
        with self.assertRaises(TypeError):
            self.configFileEvent.targetFilePath = 123

        self.configFileEvent.targetFileName = "system error"
        assert self.configFileEvent.targetFileName == "system error"
        with self.assertRaises(TypeError):
            self.configFileEvent.targetFileName = 123

        self.configFileEvent.targetFileChecksum = "5.0.0"
        assert self.configFileEvent.targetFileChecksum == "5.0.0"
        with self.assertRaises(TypeError):
            self.configFileEvent.targetFileChecksum = 123

        self.configFileEvent.lock()
        for attr, val in [("targetFileSize", 1), ("targetFilePath", "x"), ("targetFileName", "x"), ("targetFileChecksum", "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2")]:
            with self.assertRaises(PermissionError):
                setattr(self.configFileEvent, attr, val)
                
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.configFileEvent.to_dict()
        createdEvt = ConfigFileEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvt, ConfigFileEvent)
        assert isinstance(createdEvt, ClassEvent)
        assert isinstance(createdEvt, Event)
        assert createdEvt.uuid == self.configFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        assert createdEvt.targetClassUuid == "target-file-uuid-1234"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            ConfigFileEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ConfigFileEvent.__init_from_dict__({"targetFileSize": 100})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = ConfigFileEvent.__init_from_json__(self.configFileEvent.to_json())
        assert isinstance(createdEvt, ConfigFileEvent)
        assert createdEvt.uuid == self.configFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            ConfigFileEvent.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = ConfigFileEvent.__init_from_bytes__(self.configFileEvent.to_bytes())
        assert isinstance(createdEvt, ConfigFileEvent)
        assert createdEvt.uuid == self.configFileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            ConfigFileEvent.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_set_target_from_instance(self):
        sourceFile = ConfigFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.configFileEvent.set_target_from_instance(sourceFile) == True
        assert self.configFileEvent.targetId == 55
        assert self.configFileEvent.targetClassUuid == sourceFile.uuid
        assert self.configFileEvent.targetFilePath == sourceFile.filePath
        assert self.configFileEvent.targetFileName == sourceFile.fileName
        assert self.configFileEvent.targetFileSize == sourceFile.fileSize
        assert self.configFileEvent.targetFileChecksum == sourceFile.fileChecksum

        assert self.configFileEvent.set_target_from_instance(MainClass(id=9)) == False
        assert self.configFileEvent.set_target_from_instance("not_an_instance") == False
        assert self.configFileEvent.targetId == 55
        assert self.configFileEvent.targetFileSize == sourceFile.fileSize

        self.configFileEvent.lock()
        assert self.configFileEvent.set_target_from_instance(sourceFile) == False

    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.configFileEvent.check_targetFilePath_conformity() == True
        assert self.configFileEvent.check_targetFileName_conformity() == True
        assert self.configFileEvent.check_targetFileSize_conformity() == True
        assert self.configFileEvent.check_targetFileChecksum_conformity() == True
        assert self.configFileEvent.check_attributes_conformity() == True

        sourceFile = ConfigFile(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.configFileEvent.set_target_from_file(sourceFile) == True
        assert self.configFileEvent.targetId == 55
        assert self.configFileEvent.targetClassUuid == sourceFile.uuid
        assert self.configFileEvent.targetClassName == "CustomFile"
        assert self.configFileEvent.targetFilePath == sourceFile.filePath
        assert self.configFileEvent.targetFileName == sourceFile.fileName
        assert self.configFileEvent.targetFileSize == sourceFile.fileSize
        assert self.configFileEvent.targetFileChecksum == sourceFile.fileChecksum
        assert self.configFileEvent.set_target_from_file("not_a_file") == False

        assert self.configFileEvent.update({"targetFileSize": 88, "targetFilePath": "t2", "targetFileName": "n2", "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"}) == True
        assert self.configFileEvent.targetFileSize == 88
        assert self.configFileEvent.update({"subEvent": "parentUpdated"}) == True
        assert self.configFileEvent.subEvent == "parentUpdated"

        exported = self.configFileEvent.to_dict()
        rebuilt = ConfigFileEvent(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.configFileEvent
        assert rebuilt.from_dict({"targetFileSize": 1, "targetFilePath": "t", "targetFileName": "n", "targetFileChecksum": "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2"}) == False
        assert rebuilt.from_dict({}) == False

        assert "targetFileSize: 88" in str(self.configFileEvent)
        self.configFileEvent._targetFileSize = "invalid"
        assert self.configFileEvent.check_targetFileSize_conformity() == False
        assert self.configFileEvent.check_attributes_conformity() == False
        assert str(self.configFileEvent) == "class not conform"


    """target config tests"""
    def test_file_heritage(self):
        assert isinstance(self.configFileEvent, FileEvent)


    def test_set_target_from_config_file(self):
        with tempfile.TemporaryDirectory() as directory:
            filePath = str(Path(directory) / "sample.toml")
            FileTool.write_file(filePath, 'name = "senna"\nlevel = 3\n')
            sourceFile = ConfigFile(filePath=filePath)
            basicFile = File(filePath=filePath)

        for setTarget in (self.configFileEvent.set_target_from_file, self.configFileEvent.set_target_from_instance):
            self.configFileEvent.update({"targetConfigIsValid": False, "targetConfigFormat": "", "targetConfigIsComplete": False})

            assert setTarget(sourceFile) == True
            assert self.configFileEvent.targetClassUuid == sourceFile.uuid
            assert self.configFileEvent.targetFilePath == sourceFile.filePath
            assert self.configFileEvent.targetConfigIsValid == True
            assert self.configFileEvent.targetConfigFormat == "toml"
            assert self.configFileEvent.targetConfigIsComplete == True

            checksum = self.configFileEvent.checksum
            assert setTarget(basicFile) == False
            assert self.configFileEvent.checksum == checksum


    def test_target_config_creation(self):
        defaultInstance = ConfigFileEvent()
        assert defaultInstance.targetConfigIsValid == False
        assert defaultInstance.targetConfigFormat == ""
        assert defaultInstance.targetConfigIsComplete == False

        with self.assertRaises(TypeError):
            ConfigFileEvent(targetConfigIsValid="bad_bool")
        with self.assertRaises(TypeError):
            ConfigFileEvent(targetConfigFormat=123)
        with self.assertRaises(TypeError):
            ConfigFileEvent(targetConfigIsComplete="bad_bool")


    def test_target_config_properties(self):
        for attrName, newValue, badValue in [
            ("targetConfigIsValid", False, "bad_bool"),
            ("targetConfigFormat", "ini", 123),
            ("targetConfigIsComplete", False, "bad_bool"),
        ]:
            setattr(self.configFileEvent, attrName, newValue)
            assert getattr(self.configFileEvent, attrName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.configFileEvent, attrName, badValue)

            assert getattr(self.configFileEvent, attrName) == newValue


    def test_target_config_conformity(self):
        for attrName, badValue in [
            ("targetConfigIsValid", "bad_bool"),
            ("targetConfigFormat", 123),
            ("targetConfigIsComplete", "bad_bool"),
        ]:
            goodValue = getattr(self.configFileEvent, attrName)
            assert getattr(self.configFileEvent, f"check_{attrName}_conformity")() == True

            setattr(self.configFileEvent, f"_{attrName}", badValue)
            assert getattr(self.configFileEvent, f"check_{attrName}_conformity")() == False
            assert self.configFileEvent.check_attributes_conformity() == False
            assert self.configFileEvent.to_dict() == {}
            assert str(self.configFileEvent) == "class not conform"

            setattr(self.configFileEvent, f"_{attrName}", goodValue)
            assert self.configFileEvent.check_attributes_conformity() == True


    def test_target_config_transfer_and_update(self):
        assert self.configFileEvent.update({"targetConfigIsValid": True, "targetConfigFormat": "ini", "targetConfigIsComplete": True}) == True

        data = self.configFileEvent.to_dict()
        assert data["targetConfigIsValid"] == True
        assert data["targetConfigFormat"] == "ini"
        assert data["targetConfigIsComplete"] == True

        rebuilt = ConfigFileEvent(readOnly=False)
        assert rebuilt.from_dict(data) == True
        assert rebuilt == self.configFileEvent
        assert rebuilt.targetConfigFormat == "ini"

        assert "targetConfigIsValid: True" in str(rebuilt)
        assert "targetConfigFormat: ini" in str(rebuilt)
        assert "targetConfigIsComplete: True" in str(rebuilt)


    def test_target_config_refusals(self):
        data = self.configFileEvent.to_dict()
        checksum = self.configFileEvent.checksum

        assert self.configFileEvent.update("not_a_dict") == False
        assert self.configFileEvent.update({"unknownKey": 1}) == False
        assert self.configFileEvent.from_dict("not_a_dict") == False
        assert self.configFileEvent.from_dict({"targetConfigIsValid": False}) == False
        assert self.configFileEvent.checksum == checksum

        with mock.patch.object(FileEvent, "to_dict", return_value=False):
            assert self.configFileEvent.to_dict() == {}
        with mock.patch.object(FileEvent, "from_dict", return_value=False):
            assert self.configFileEvent.from_dict(data) == False
        with mock.patch.object(FileEvent, "check_attributes_conformity", return_value=False):
            assert self.configFileEvent.check_attributes_conformity() == False

        self.configFileEvent.lock()
        assert self.configFileEvent.update({"targetConfigIsValid": False}) == False
        assert self.configFileEvent.from_dict(data) == False