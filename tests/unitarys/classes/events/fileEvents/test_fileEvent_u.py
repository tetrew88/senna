"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.fileEvents.fileEvent import *

class Test_fileEvent_u(unittest.TestCase):
    """
        testing class of the FileEvent

            attribute:
                fileEvent: class to test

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
        self.fileEvent = FileEvent(
            id=1,
            targetFilePath="data/sensor.txt",
            targetFileName="sensor.txt",
            targetFileSize=100,
            targetFileChecksum="845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917",
            targetId=42,
            targetClassUuid="target-file-uuid-1234",
            targetClassName="SensorFile",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="fileEvent",
            event="file event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FileEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileEvent",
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
        assert isinstance(self.fileEvent, FileEvent)
        assert isinstance(self.fileEvent, ClassEvent)
        assert isinstance(self.fileEvent, Event)
        assert isinstance(self.fileEvent, MainClass)
        assert isinstance(self.fileEvent, Exception)

        assert self.fileEvent.targetFilePath == "data/sensor.txt"
        assert self.fileEvent.targetFileName == "sensor.txt"
        assert self.fileEvent.targetFileSize == 100
        assert self.fileEvent.targetFileChecksum == "845e91831319e89c4d656bdb80c278ac09a7230d61e5dfd2e1b1fbb436ac8917"
        assert self.fileEvent.targetId == 42
        assert self.fileEvent.targetClassUuid == "target-file-uuid-1234"
        assert self.fileEvent.eventType == "fileEvent"
        assert self.fileEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FileEvent(readOnly=False)
        assert defaultEvt.targetFilePath == ""
        assert defaultEvt.targetFileName == ""
        assert defaultEvt.targetFileSize == -1
        assert defaultEvt.targetFileChecksum == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "fileEvent"
        assert defaultEvt.event == "file event"
        assert defaultEvt.isConform == True

        with self.assertRaises(FileEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FileEvent(targetFileSize="bad_int")
        with self.assertRaises(TypeError):
            FileEvent(targetFilePath=123)
        with self.assertRaises(TypeError):
            FileEvent(targetFileName=123)
        with self.assertRaises(TypeError):
            FileEvent(targetFileChecksum=123)

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.fileEvent.targetFileSize = 200
        assert self.fileEvent.targetFileSize == 200
        with self.assertRaises(TypeError):
            self.fileEvent.targetFileSize = "bad"

        self.fileEvent.targetFilePath = "error"
        assert self.fileEvent.targetFilePath == "error"
        with self.assertRaises(TypeError):
            self.fileEvent.targetFilePath = 123

        self.fileEvent.targetFileName = "system error"
        assert self.fileEvent.targetFileName == "system error"
        with self.assertRaises(TypeError):
            self.fileEvent.targetFileName = 123

        self.fileEvent.targetFileChecksum = "5.0.0"
        assert self.fileEvent.targetFileChecksum == "5.0.0"
        with self.assertRaises(TypeError):
            self.fileEvent.targetFileChecksum = 123

        self.fileEvent.lock()
        for attr, val in [("targetFileSize", 1), ("targetFilePath", "x"), ("targetFileName", "x"), ("targetFileChecksum", "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2")]:
            with self.assertRaises(PermissionError):
                setattr(self.fileEvent, attr, val)
                
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileEvent.to_dict()
        createdEvt = FileEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvt, FileEvent)
        assert isinstance(createdEvt, ClassEvent)
        assert isinstance(createdEvt, Event)
        assert createdEvt.uuid == self.fileEvent.uuid
        assert createdEvt.targetFileSize == 100
        assert createdEvt.targetClassUuid == "target-file-uuid-1234"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            FileEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileEvent.__init_from_dict__({"targetFileSize": 100})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = FileEvent.__init_from_json__(self.fileEvent.to_json())
        assert isinstance(createdEvt, FileEvent)
        assert createdEvt.uuid == self.fileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            FileEvent.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = FileEvent.__init_from_bytes__(self.fileEvent.to_bytes())
        assert isinstance(createdEvt, FileEvent)
        assert createdEvt.uuid == self.fileEvent.uuid
        assert createdEvt.targetFileSize == 100
        with self.assertRaises(TypeError):
            FileEvent.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_set_target_from_instance(self):
        sourceFile = File(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.fileEvent.set_target_from_instance(sourceFile) == True
        assert self.fileEvent.targetId == 55
        assert self.fileEvent.targetClassUuid == sourceFile.uuid
        assert self.fileEvent.targetFilePath == sourceFile.filePath
        assert self.fileEvent.targetFileName == sourceFile.fileName
        assert self.fileEvent.targetFileSize == sourceFile.fileSize
        assert self.fileEvent.targetFileChecksum == sourceFile.fileChecksum

        assert self.fileEvent.set_target_from_instance(MainClass(id=9)) == False
        assert self.fileEvent.set_target_from_instance("not_an_instance") == False
        assert self.fileEvent.targetId == 55
        assert self.fileEvent.targetFileSize == sourceFile.fileSize

        self.fileEvent.lock()
        assert self.fileEvent.set_target_from_instance(sourceFile) == False

    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.fileEvent.check_targetFilePath_conformity() == True
        assert self.fileEvent.check_targetFileName_conformity() == True
        assert self.fileEvent.check_targetFileSize_conformity() == True
        assert self.fileEvent.check_targetFileChecksum_conformity() == True
        assert self.fileEvent.check_attributes_conformity() == True

        sourceFile = File(id=55, className="CustomFile", classId=12, classCode=0x120, filePath=__file__, readOnly=False)
        assert self.fileEvent.set_target_from_file(sourceFile) == True
        assert self.fileEvent.targetId == 55
        assert self.fileEvent.targetClassUuid == sourceFile.uuid
        assert self.fileEvent.targetClassName == "CustomFile"
        assert self.fileEvent.targetFilePath == sourceFile.filePath
        assert self.fileEvent.targetFileName == sourceFile.fileName
        assert self.fileEvent.targetFileSize == sourceFile.fileSize
        assert self.fileEvent.targetFileChecksum == sourceFile.fileChecksum
        assert self.fileEvent.set_target_from_file("not_a_file") == False

        assert self.fileEvent.update({"targetFileSize": 88, "targetFilePath": "t2", "targetFileName": "n2", "targetFileChecksum": "27eb5e51506c911f6fc4bb345c0d9db6f60415fceab7c18e1e9b862637415777"}) == True
        assert self.fileEvent.targetFileSize == 88
        assert self.fileEvent.update({"subEvent": "parentUpdated"}) == True
        assert self.fileEvent.subEvent == "parentUpdated"

        exported = self.fileEvent.to_dict()
        rebuilt = FileEvent(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.fileEvent
        assert rebuilt.from_dict({"targetFileSize": 1, "targetFilePath": "t", "targetFileName": "n", "targetFileChecksum": "cae662172fd450bb0cd710a769079c05bfc5d8e35efa6576edc7d0377afdd4a2"}) == False
        assert rebuilt.from_dict({}) == False

        assert "targetFileSize: 88" in str(self.fileEvent)
        self.fileEvent._targetFileSize = "invalid"
        assert self.fileEvent.check_targetFileSize_conformity() == False
        assert self.fileEvent.check_attributes_conformity() == False
        assert str(self.fileEvent) == "class not conform"