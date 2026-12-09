"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagRemoved import *

class Test_classTagRemoved_u(unittest.TestCase):
    """
        testing class of the ClassTagRemoved

            attribute:
                classTagRemoved: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classTagRemoved = ClassTagRemoved(
            id=1,
            targetTag="deprecated_tag",
            tagAction="removed",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classTagRemoved",
            event="class tag removed",
            subEvent="tagRemoved",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassTagRemoved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassTagRemoved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classTagRemovedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classTagRemoved, ClassTagRemoved)
        assert isinstance(self.classTagRemoved, ClassTagsEvent)
        assert isinstance(self.classTagRemoved, ClassEvent)
        assert isinstance(self.classTagRemoved, Event)
        assert isinstance(self.classTagRemoved, MainClass)
        assert isinstance(self.classTagRemoved, Exception)

        assert self.classTagRemoved.id == 1
        assert self.classTagRemoved.targetTag == "deprecated_tag"
        assert self.classTagRemoved.tagAction == "removed"
        assert self.classTagRemoved.targetId == 42
        assert self.classTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.classTagRemoved.targetClassName == "TestTargetClass"
        assert self.classTagRemoved.targetClassId == 10
        assert self.classTagRemoved.targetClassCode == 0x100
        assert self.classTagRemoved.eventType == "classTagRemoved"
        assert self.classTagRemoved.event == "class tag removed"
        assert self.classTagRemoved.classType == "ClassTagRemoved"
        assert self.classTagRemoved.className == "ClassTagRemoved"
        assert self.classTagRemoved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassTagRemoved = ClassTagRemoved(readOnly=False)
        assert defaultClassTagRemoved.id == 0
        assert defaultClassTagRemoved.targetTag == ""
        assert defaultClassTagRemoved.tagAction == "removed"
        assert defaultClassTagRemoved.targetId == 0
        assert defaultClassTagRemoved.targetClassUuid == ""
        assert defaultClassTagRemoved.eventType == "classTagRemoved"
        assert defaultClassTagRemoved.event == "class tag removed"
        assert defaultClassTagRemoved.classType == "ClassTagRemoved"
        assert defaultClassTagRemoved.className == "ClassTagRemoved"
        assert defaultClassTagRemoved.isConform == True

        with self.assertRaises(ClassTagRemoved):
            raise defaultClassTagRemoved

        with self.assertRaises(ClassTagsEvent):
            raise defaultClassTagRemoved

        with self.assertRaises(ClassEvent):
            raise defaultClassTagRemoved

        with self.assertRaises(Event):
            raise defaultClassTagRemoved

        with self.assertRaises(TypeError):
            ClassTagRemoved(targetTag=123)
        with self.assertRaises(TypeError):
            ClassTagRemoved(tagAction=123)
        with self.assertRaises(TypeError):
            ClassTagRemoved(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classTagRemoved.to_dict()
        createdEvent = ClassTagRemoved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassTagRemoved)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTag == validDict["targetTag"]
        assert createdEvent.tagAction == validDict["tagAction"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "classTagRemoved"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagRemoved.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassTagRemoved.__init_from_dict__({"targetTag": "deprecated_tag"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classTagRemoved.to_json()
        createdEvent = ClassTagRemoved.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassTagRemoved)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert createdEvent.id == self.classTagRemoved.id
        assert createdEvent.targetTag == self.classTagRemoved.targetTag
        assert createdEvent.tagAction == self.classTagRemoved.tagAction
        assert createdEvent.targetId == self.classTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagRemoved.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassTagRemoved.__init_from_json__(json.dumps({"targetTag": "deprecated_tag"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classTagRemoved.to_bytes()
        createdEvent = ClassTagRemoved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassTagRemoved)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert createdEvent.id == self.classTagRemoved.id
        assert createdEvent.targetTag == self.classTagRemoved.targetTag
        assert createdEvent.tagAction == self.classTagRemoved.tagAction
        assert createdEvent.targetId == self.classTagRemoved.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagRemoved.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassTagRemoved.__init_from_bytes__(json.dumps({"targetTag": "deprecated_tag"}).encode(BYTES_ENCODING))