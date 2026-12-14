"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classAccessEvents.classInspected import *

class Test_classInspected_u(unittest.TestCase):
    """
        testing class of the ClassInspected

            attribute:
                classInspected: class to test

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
        self.classInspected = ClassInspected(
            id=1,
            accessorName="debug_console",
            accessType="inspect",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classAccessEvent",
            event="class inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassInspected",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassInspected",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classInspectedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classInspected, ClassInspected)
        assert isinstance(self.classInspected, ClassAccessEvent)
        assert isinstance(self.classInspected, ClassEvent)
        assert isinstance(self.classInspected, Event)
        assert isinstance(self.classInspected, MainClass)
        assert isinstance(self.classInspected, Exception)

        assert self.classInspected.id == 1
        assert self.classInspected.accessorName == "debug_console"
        assert self.classInspected.accessType == "inspect"
        assert self.classInspected.targetId == 42
        assert self.classInspected.targetClassUuid == "test-target-uuid-1234"
        assert self.classInspected.eventType == "classAccessEvent"
        assert self.classInspected.event == "class inspected"
        assert self.classInspected.classType == "ClassInspected"
        assert self.classInspected.className == "ClassInspected"
        assert self.classInspected.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassInspected(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.accessorName == ""
        assert defaultEvt.accessType == "inspect"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classAccessEvent"
        assert defaultEvt.event == "class inspected"
        assert defaultEvt.classType == "ClassInspected"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassInspected):
            raise defaultEvt
        with self.assertRaises(ClassAccessEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassInspected(accessorName=123)
        with self.assertRaises(TypeError):
            ClassInspected(accessType=123)
        with self.assertRaises(TypeError):
            ClassInspected(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classInspected.to_dict()
        createdEvent = ClassInspected.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassInspected)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassInspected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassInspected.__init_from_dict__({"accessorName": "debug_console"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classInspected.to_json()
        createdEvent = ClassInspected.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassInspected)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassInspected.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassInspected.__init_from_json__(json.dumps({"accessorName": "debug_console"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classInspected.to_bytes()
        createdEvent = ClassInspected.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassInspected)
        assert isinstance(createdEvent, ClassAccessEvent)
        assert createdEvent.accessorName == "debug_console"
        assert createdEvent.accessType == "inspect"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassInspected.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassInspected.__init_from_bytes__(json.dumps({"accessorName": "debug_console"}).encode(BYTES_ENCODING))
