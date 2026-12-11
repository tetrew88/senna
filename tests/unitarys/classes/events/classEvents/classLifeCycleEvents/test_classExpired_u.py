"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classExpired import *

class Test_classExpired_u(unittest.TestCase):
    """
        testing class of the ClassExpired

            attribute:
                classExpired: class to test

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
        self.classExpired = ClassExpired(
            id=1,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classExpired",
            event="class expired",
            subEvent="ttlElapsed",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassExpired",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassExpired",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classExpiredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classExpired, ClassExpired)
        assert isinstance(self.classExpired, ClassLifeCycleEvent)
        assert isinstance(self.classExpired, ClassEvent)
        assert isinstance(self.classExpired, Event)
        assert isinstance(self.classExpired, MainClass)
        assert isinstance(self.classExpired, Exception)

        assert self.classExpired.id == 1
        assert self.classExpired.targetId == 42
        assert self.classExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.classExpired.targetClassName == "TestTargetClass"
        assert self.classExpired.targetClassId == 10
        assert self.classExpired.targetClassCode == 0x100
        assert self.classExpired.eventType == "classExpired"
        assert self.classExpired.event == "class expired"
        assert self.classExpired.classType == "ClassExpired"
        assert self.classExpired.className == "ClassExpired"
        assert self.classExpired.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultClassExpired = ClassExpired(readOnly=False)
        assert defaultClassExpired.id == 0
        assert defaultClassExpired.targetId == 0
        assert defaultClassExpired.targetClassUuid == ""
        assert defaultClassExpired.eventType == "classExpired"
        assert defaultClassExpired.event == "class expired"
        assert defaultClassExpired.classType == "ClassExpired"
        assert defaultClassExpired.className == "ClassExpired"
        assert defaultClassExpired.isConform == True

        with self.assertRaises(ClassExpired):
            raise defaultClassExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultClassExpired
        with self.assertRaises(ClassEvent):
            raise defaultClassExpired
        with self.assertRaises(Event):
            raise defaultClassExpired

        with self.assertRaises(TypeError):
            ClassExpired(id="bad_int")
        with self.assertRaises(TypeError):
            ClassExpired(targetId="bad_int")
        with self.assertRaises(TypeError):
            ClassExpired(targetClassUuid=123)

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classExpired.to_dict()
        createdEvent = ClassExpired.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassExpired)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.targetClassUuid == validDict["targetClassUuid"]
        assert createdEvent.eventType == "classExpired"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassExpired.__init_from_dict__({"targetId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classExpired.to_json()
        createdEvent = ClassExpired.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassExpired)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert createdEvent.id == self.classExpired.id
        assert createdEvent.targetId == self.classExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassExpired.__init_from_json__(json.dumps({"targetId": 1}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classExpired.to_bytes()
        createdEvent = ClassExpired.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassExpired)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert createdEvent.id == self.classExpired.id
        assert createdEvent.targetId == self.classExpired.targetId
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassExpired.__init_from_bytes__(json.dumps({"targetId": 1}).encode(BYTES_ENCODING))