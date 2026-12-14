"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classModificationDenied import *

class Test_classModificationDenied_u(unittest.TestCase):
    """
        testing class of the ClassModificationDenied

            attribute:
                classModificationDenied: class to test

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
        self.classModificationDenied = ClassModificationDenied(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="True",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStateEvent",
            event="class modification denied",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=403,
            eventLevel=2,
            processed=False,
            readOnly=False,
            classType="ClassModificationDenied",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassModificationDenied",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classModificationDeniedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classModificationDenied, ClassModificationDenied)
        assert isinstance(self.classModificationDenied, ClassStateEvent)
        assert isinstance(self.classModificationDenied, ClassEvent)
        assert isinstance(self.classModificationDenied, Event)
        assert isinstance(self.classModificationDenied, MainClass)
        assert isinstance(self.classModificationDenied, Exception)

        assert self.classModificationDenied.id == 1
        assert self.classModificationDenied.stateName == "readOnly"
        assert self.classModificationDenied.oldState == "True"
        assert self.classModificationDenied.newState == "True"
        assert self.classModificationDenied.targetId == 42
        assert self.classModificationDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.classModificationDenied.eventType == "classStateEvent"
        assert self.classModificationDenied.event == "class modification denied"
        assert self.classModificationDenied.classType == "ClassModificationDenied"
        assert self.classModificationDenied.className == "ClassModificationDenied"
        assert self.classModificationDenied.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassModificationDenied(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "readOnly"
        assert defaultEvt.oldState == "True"
        assert defaultEvt.newState == "True"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classStateEvent"
        assert defaultEvt.event == "class modification denied"
        assert defaultEvt.eventLevel == 2
        assert defaultEvt.classType == "ClassModificationDenied"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassModificationDenied):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassModificationDenied(stateName=123)
        with self.assertRaises(TypeError):
            ClassModificationDenied(oldState=123)
        with self.assertRaises(TypeError):
            ClassModificationDenied(newState=123)
        with self.assertRaises(TypeError):
            ClassModificationDenied(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classModificationDenied.to_dict()
        createdEvent = ClassModificationDenied.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassModificationDenied)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.oldState == "True"
        assert createdEvent.newState == "True"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassModificationDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassModificationDenied.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classModificationDenied.to_json()
        createdEvent = ClassModificationDenied.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassModificationDenied)
        assert isinstance(createdEvent, ClassStateEvent)
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassModificationDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassModificationDenied.__init_from_json__(json.dumps({"stateName": "readOnly"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classModificationDenied.to_bytes()
        createdEvent = ClassModificationDenied.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassModificationDenied)
        assert isinstance(createdEvent, ClassStateEvent)
        assert createdEvent.stateName == "readOnly"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassModificationDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassModificationDenied.__init_from_bytes__(json.dumps({"stateName": "readOnly"}).encode(BYTES_ENCODING))