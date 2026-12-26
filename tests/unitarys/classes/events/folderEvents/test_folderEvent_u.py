"""extra import"""
import json
import unittest
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderEvent import *

class Test_folderEvent_u(unittest.TestCase):
    """
        testing class of the FolderEvent

            attribute:
                folderEvent: class to test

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
                        check_targetFolderPath_conformity
                        check_targetFolderName_conformity
                        check_targetFolderSize_conformity
                        check_targetFolderFileCount_conformity
                        check_attributes_conformity
                    set methods:
                        set_target_from_instance
                        set_target_from_folder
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
        self.folderEvent = FolderEvent(
            id=1,
            targetFolderPath="data/sensor",
            targetFolderName="sensor",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetId=42,
            targetClassUuid="target-folder-uuid-1234",
            targetClassName="SensorFolder",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="folderEvent",
            event="folder event",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=0,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="FolderEvent",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderEventTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderEvent, FolderEvent)
        assert isinstance(self.folderEvent, ClassEvent)
        assert isinstance(self.folderEvent, Event)
        assert isinstance(self.folderEvent, MainClass)
        assert isinstance(self.folderEvent, Exception)

        assert self.folderEvent.targetFolderPath == "data/sensor"
        assert self.folderEvent.targetFolderName == "sensor"
        assert self.folderEvent.targetFolderSize == 100
        assert self.folderEvent.targetFolderFileCount == 12
        assert self.folderEvent.targetId == 42
        assert self.folderEvent.targetClassUuid == "target-folder-uuid-1234"
        assert self.folderEvent.eventType == "folderEvent"
        assert self.folderEvent.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = FolderEvent(readOnly=False)
        assert defaultEvt.targetFolderPath == ""
        assert defaultEvt.targetFolderName == ""
        assert defaultEvt.targetFolderSize == -1
        assert defaultEvt.targetFolderFileCount == -1
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "folderEvent"
        assert defaultEvt.event == "folder event"
        assert defaultEvt.isConform == True

        with self.assertRaises(FolderEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            FolderEvent(targetFolderSize="bad_int")
        with self.assertRaises(TypeError):
            FolderEvent(targetFolderPath=123)
        with self.assertRaises(TypeError):
            FolderEvent(targetFolderName=123)
        with self.assertRaises(TypeError):
            FolderEvent(targetFolderFileCount="bad")

    @freeze_time("0001-01-01 01:01:01")
    def test_properties(self):
        self.folderEvent.targetFolderSize = 200
        assert self.folderEvent.targetFolderSize == 200
        with self.assertRaises(TypeError):
            self.folderEvent.targetFolderSize = "bad"

        self.folderEvent.targetFolderPath = "error"
        assert self.folderEvent.targetFolderPath == "error"
        with self.assertRaises(TypeError):
            self.folderEvent.targetFolderPath = 123

        self.folderEvent.targetFolderName = "system error"
        assert self.folderEvent.targetFolderName == "system error"
        with self.assertRaises(TypeError):
            self.folderEvent.targetFolderName = 123

        self.folderEvent.targetFolderFileCount = 5
        assert self.folderEvent.targetFolderFileCount == 5
        with self.assertRaises(TypeError):
            self.folderEvent.targetFolderFileCount = "bad"

        self.folderEvent.lock()
        for attr, val in [("targetFolderSize", 1), ("targetFolderPath", "x"), ("targetFolderName", "x"), ("targetFolderFileCount", 3)]:
            with self.assertRaises(PermissionError):
                setattr(self.folderEvent, attr, val)
                
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderEvent.to_dict()
        createdEvt = FolderEvent.__init_from_dict__(validDict)

        assert isinstance(createdEvt, FolderEvent)
        assert isinstance(createdEvt, ClassEvent)
        assert isinstance(createdEvt, Event)
        assert createdEvt.uuid == self.folderEvent.uuid
        assert createdEvt.targetFolderSize == 100
        assert createdEvt.targetClassUuid == "target-folder-uuid-1234"
        assert createdEvt.isConform == True

        with self.assertRaises(TypeError):
            FolderEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderEvent.__init_from_dict__({"targetFolderSize": 100})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdEvt = FolderEvent.__init_from_json__(self.folderEvent.to_json())
        assert isinstance(createdEvt, FolderEvent)
        assert createdEvt.uuid == self.folderEvent.uuid
        assert createdEvt.targetFolderSize == 100
        with self.assertRaises(TypeError):
            FolderEvent.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdEvt = FolderEvent.__init_from_bytes__(self.folderEvent.to_bytes())
        assert isinstance(createdEvt, FolderEvent)
        assert createdEvt.uuid == self.folderEvent.uuid
        assert createdEvt.targetFolderSize == 100
        with self.assertRaises(TypeError):
            FolderEvent.__init_from_bytes__(False)

    ###methods###
    @freeze_time("0001-01-01 01:01:01")
    def test_set_target_from_instance(self):
        sourceFolder = Folder(id=55, className="CustomFolder", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), includeContent=True, readOnly=False)
        assert self.folderEvent.set_target_from_instance(sourceFolder) == True
        assert self.folderEvent.targetId == 55
        assert self.folderEvent.targetClassUuid == sourceFolder.uuid
        assert self.folderEvent.targetFolderPath == sourceFolder.folderPath
        assert self.folderEvent.targetFolderName == sourceFolder.folderName
        assert self.folderEvent.targetFolderSize == sourceFolder.folderSize
        assert self.folderEvent.targetFolderFileCount == sourceFolder.folderFileCount

        assert self.folderEvent.set_target_from_instance(MainClass(id=9)) == False
        assert self.folderEvent.set_target_from_instance("not_an_instance") == False
        assert self.folderEvent.targetId == 55
        assert self.folderEvent.targetFolderSize == sourceFolder.folderSize

        self.folderEvent.lock()
        assert self.folderEvent.set_target_from_instance(sourceFolder) == False

    @freeze_time("0001-01-01 01:01:01")
    def test_methods_and_str(self):
        assert self.folderEvent.check_targetFolderPath_conformity() == True
        assert self.folderEvent.check_targetFolderName_conformity() == True
        assert self.folderEvent.check_targetFolderSize_conformity() == True
        assert self.folderEvent.check_targetFolderFileCount_conformity() == True
        assert self.folderEvent.check_attributes_conformity() == True

        sourceFolder = Folder(id=55, className="CustomFolder", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), includeContent=True, readOnly=False)
        assert self.folderEvent.set_target_from_folder(sourceFolder) == True
        assert self.folderEvent.targetId == 55
        assert self.folderEvent.targetClassUuid == sourceFolder.uuid
        assert self.folderEvent.targetClassName == "CustomFolder"
        assert self.folderEvent.targetFolderPath == sourceFolder.folderPath
        assert self.folderEvent.targetFolderName == sourceFolder.folderName
        assert self.folderEvent.targetFolderSize == sourceFolder.folderSize
        assert self.folderEvent.targetFolderFileCount == sourceFolder.folderFileCount
        assert self.folderEvent.set_target_from_folder("not_a_folder") == False

        assert self.folderEvent.update({"targetFolderSize": 88, "targetFolderPath": "t2", "targetFolderName": "n2", "targetFolderFileCount": 8}) == True
        assert self.folderEvent.targetFolderSize == 88
        assert self.folderEvent.update({"subEvent": "parentUpdated"}) == True
        assert self.folderEvent.subEvent == "parentUpdated"

        exported = self.folderEvent.to_dict()
        rebuilt = FolderEvent(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.folderEvent
        assert rebuilt.from_dict({"targetFolderSize": 1, "targetFolderPath": "t", "targetFolderName": "n", "targetFolderFileCount": 3}) == False
        assert rebuilt.from_dict({}) == False

        assert "targetFolderSize: 88" in str(self.folderEvent)
        self.folderEvent._targetFolderSize = "invalid"
        assert self.folderEvent.check_targetFolderSize_conformity() == False
        assert self.folderEvent.check_attributes_conformity() == False
        assert str(self.folderEvent) == "class not conform"