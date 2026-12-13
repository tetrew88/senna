"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classConformityChecked import *

class Test_classConformityChecked_u(unittest.TestCase):
    """
        testing class of the ClassConformityChecked

            attribute:
                classConformityChecked: class to test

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
        self.classConformityChecked = ClassConformityChecked(
            id=1,
            stateName="isConform",
            oldState="False",
            newState="True",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStateEvent",
            event="class conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassConformityChecked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassConformityChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classConformityCheckedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classConformityChecked, ClassConformityChecked)
        assert isinstance(self.classConformityChecked, ClassStateChanged)
        assert isinstance(self.classConformityChecked, ClassStateEvent)
        assert isinstance(self.classConformityChecked, ClassEvent)
        assert isinstance(self.classConformityChecked, Event)
        assert isinstance(self.classConformityChecked, MainClass)
        assert isinstance(self.classConformityChecked, Exception)

        assert self.classConformityChecked.id == 1
        assert self.classConformityChecked.stateName == "isConform"
        assert self.classConformityChecked.oldState == "False"
        assert self.classConformityChecked.newState == "True"
        assert self.classConformityChecked.targetId == 42
        assert self.classConformityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.classConformityChecked.eventType == "classStateEvent"
        assert self.classConformityChecked.event == "class conformity checked"
        assert self.classConformityChecked.classType == "ClassConformityChecked"
        assert self.classConformityChecked.className == "ClassConformityChecked"
        assert self.classConformityChecked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassConformityChecked(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.stateName == "isConform"
        assert defaultEvt.oldState == "False"
        assert defaultEvt.newState == "True"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classStateEvent"
        assert defaultEvt.event == "class conformity checked"
        assert defaultEvt.classType == "ClassConformityChecked"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassConformityChecked):
            raise defaultEvt
        with self.assertRaises(ClassStateChanged):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassConformityChecked(stateName=123)
        with self.assertRaises(TypeError):
            ClassConformityChecked(oldState=123)
        with self.assertRaises(TypeError):
            ClassConformityChecked(newState=123)
        with self.assertRaises(TypeError):
            ClassConformityChecked(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classConformityChecked.to_dict()
        createdEvent = ClassConformityChecked.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassConformityChecked)
        assert isinstance(createdEvent, ClassStateChanged)
        assert isinstance(createdEvent, ClassStateEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.stateName == "isConform"
        assert createdEvent.oldState == "False"
        assert createdEvent.newState == "True"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassConformityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassConformityChecked.__init_from_dict__({"stateName": "isConform"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classConformityChecked.to_json()
        createdEvent = ClassConformityChecked.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassConformityChecked)
        assert isinstance(createdEvent, ClassStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassConformityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassConformityChecked.__init_from_json__(json.dumps({"stateName": "isConform"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classConformityChecked.to_bytes()
        createdEvent = ClassConformityChecked.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassConformityChecked)
        assert isinstance(createdEvent, ClassStateChanged)
        assert createdEvent.stateName == "isConform"
        assert createdEvent.newState == "True"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassConformityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassConformityChecked.__init_from_bytes__(json.dumps({"stateName": "isConform"}).encode(BYTES_ENCODING))
