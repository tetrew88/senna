"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classUpdated import *

class Test_classUpdated_u(unittest.TestCase):
    """
        testing class of the ClassUpdated

            attribute:
                classUpdated: class to test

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
        self.classUpdated = ClassUpdated(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classUpdated",
            event="class updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classUpdated, ClassUpdated)
        assert isinstance(self.classUpdated, ClassEvent)
        assert isinstance(self.classUpdated, Event)
        assert isinstance(self.classUpdated, MainClass)
        assert isinstance(self.classUpdated, Exception)

        assert self.classUpdated.id == 1
        assert self.classUpdated.targetId == 42
        assert self.classUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.classUpdated.targetClassName == "TestTargetClass"
        assert self.classUpdated.targetClassId == 10
        assert self.classUpdated.targetClassCode == 0x100
        assert self.classUpdated.eventType == "classUpdated"
        assert self.classUpdated.event == "class updated"
        assert self.classUpdated.classType == "ClassUpdated"
        assert self.classUpdated.className == "ClassUpdated"
        assert self.classUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassUpdated = ClassUpdated(readOnly=False)
        assert defaultClassUpdated.id == 0
        assert defaultClassUpdated.targetId == 0
        assert defaultClassUpdated.targetClassUuid == ""
        assert defaultClassUpdated.targetClassName == ""
        assert defaultClassUpdated.targetClassId == 0
        assert defaultClassUpdated.targetClassCode == 0
        assert defaultClassUpdated.eventType == "classUpdated"
        assert defaultClassUpdated.event == "class updated"
        assert defaultClassUpdated.classType == "ClassUpdated"
        assert defaultClassUpdated.className == "ClassUpdated"
        assert defaultClassUpdated.isConform == True

        with self.assertRaises(ClassUpdated):
            raise defaultClassUpdated

        with self.assertRaises(ClassEvent):
            raise defaultClassUpdated

        with self.assertRaises(Event):
            raise defaultClassUpdated

        with self.assertRaises(TypeError):
            ClassUpdated(id="bad_int")
        with self.assertRaises(TypeError):
            ClassUpdated(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassUpdated(targetClassUuid=123)
        with self.assertRaises(TypeError):
            ClassUpdated(targetClassName=123)
        with self.assertRaises(TypeError):
            ClassUpdated(targetClassId="bad_int")
        with self.assertRaises(TypeError):
            ClassUpdated(targetClassCode="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classUpdated.to_dict()
        createdEvent = ClassUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassUpdated)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.targetClassName == validDict["targetClassName"]
        assert createdEvent.targetClassId == validDict["targetClassId"]
        assert createdEvent.targetClassCode == validDict["targetClassCode"]
        assert createdEvent.eventType == "classUpdated"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUpdated.__init_from_dict__(False)

        with self.assertRaises(KeyError):
            ClassUpdated.__init_from_dict__({"targetId": 1})


    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classUpdated.to_json()
        createdEvent = ClassUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassUpdated)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classUpdated.id
        assert createdEvent.targetId == self.classUpdated.targetId
        assert createdEvent.targetClassUuid == self.classUpdated.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUpdated.__init_from_json__(False)

        with self.assertRaises(KeyError):
            ClassUpdated.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classUpdated.to_bytes()
        createdEvent = ClassUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassUpdated)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == self.classUpdated.id
        assert createdEvent.targetId == self.classUpdated.targetId
        assert createdEvent.targetClassUuid == self.classUpdated.targetClassUuid
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUpdated.__init_from_bytes__(False)

        with self.assertRaises(KeyError):
            ClassUpdated.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))
