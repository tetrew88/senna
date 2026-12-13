"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagsUpdated import *

class Test_classTagsUpdated_u(unittest.TestCase):
    """
        testing class of the ClassTagsUpdated

            attribute:
                classTagsUpdated: class to test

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
        self.classTagsUpdated = ClassTagsUpdated(
            id=1,
            tagAction="updated",
            targetTag="production",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classTagsEvent",
            event="class tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassTagsUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassTagsUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classTagsUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classTagsUpdated, ClassTagsUpdated)
        assert isinstance(self.classTagsUpdated, ClassTagsEvent)
        assert isinstance(self.classTagsUpdated, ClassEvent)
        assert isinstance(self.classTagsUpdated, Event)
        assert isinstance(self.classTagsUpdated, MainClass)
        assert isinstance(self.classTagsUpdated, Exception)

        assert self.classTagsUpdated.id == 1
        assert self.classTagsUpdated.tagAction == "updated"
        assert self.classTagsUpdated.targetTag == "production"
        assert self.classTagsUpdated.targetId == 42
        assert self.classTagsUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.classTagsUpdated.eventType == "classTagsEvent"
        assert self.classTagsUpdated.event == "class tags updated"
        assert self.classTagsUpdated.classType == "ClassTagsUpdated"
        assert self.classTagsUpdated.className == "ClassTagsUpdated"
        assert self.classTagsUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassTagsUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.tagAction == "updated"
        assert defaultEvt.targetTag == ""
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classTagsEvent"
        assert defaultEvt.event == "class tags updated"
        assert defaultEvt.classType == "ClassTagsUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassTagsUpdated):
            raise defaultEvt
        with self.assertRaises(ClassTagsEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassTagsUpdated(tagAction=123)
        with self.assertRaises(TypeError):
            ClassTagsUpdated(targetTag=123)
        with self.assertRaises(TypeError):
            ClassTagsUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classTagsUpdated.to_dict()
        createdEvent = ClassTagsUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassTagsUpdated)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagsUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassTagsUpdated.__init_from_dict__({"tagAction": "updated"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classTagsUpdated.to_json()
        createdEvent = ClassTagsUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassTagsUpdated)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagsUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassTagsUpdated.__init_from_json__(json.dumps({"tagAction": "updated"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classTagsUpdated.to_bytes()
        createdEvent = ClassTagsUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassTagsUpdated)
        assert isinstance(createdEvent, ClassTagsEvent)
        assert createdEvent.tagAction == "updated"
        assert createdEvent.targetTag == "production"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTagsUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassTagsUpdated.__init_from_bytes__(json.dumps({"tagAction": "updated"}).encode(BYTES_ENCODING))
