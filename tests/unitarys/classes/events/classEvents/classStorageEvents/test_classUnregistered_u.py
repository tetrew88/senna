"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStorageEvents.classUnregistered import *

class Test_classUnregistered_u(unittest.TestCase):
    """
        testing class of the ClassUnregistered

            attribute:
                classUnregistered: class to test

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
        self.classUnregistered = ClassUnregistered(
            id=1,
            storageName="memory_registry",
            storageAction="unregister",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStorageEvent",
            event="class unregistered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassUnregistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassUnregistered",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classUnregisteredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classUnregistered, ClassUnregistered)
        assert isinstance(self.classUnregistered, ClassStorageEvent)
        assert isinstance(self.classUnregistered, ClassEvent)
        assert isinstance(self.classUnregistered, Event)
        assert isinstance(self.classUnregistered, MainClass)
        assert isinstance(self.classUnregistered, Exception)

        assert self.classUnregistered.id == 1
        assert self.classUnregistered.storageName == "memory_registry"
        assert self.classUnregistered.storageAction == "unregister"
        assert self.classUnregistered.targetId == 42
        assert self.classUnregistered.targetClassUuid == "test-target-uuid-1234"
        assert self.classUnregistered.eventType == "classStorageEvent"
        assert self.classUnregistered.event == "class unregistered"
        assert self.classUnregistered.classType == "ClassUnregistered"
        assert self.classUnregistered.className == "ClassUnregistered"
        assert self.classUnregistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassUnregistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "unregister"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classStorageEvent"
        assert defaultEvt.event == "class unregistered"
        assert defaultEvt.classType == "ClassUnregistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassUnregistered):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassUnregistered(storageName=123)
        with self.assertRaises(TypeError):
            ClassUnregistered(storageAction=123)
        with self.assertRaises(TypeError):
            ClassUnregistered(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classUnregistered.to_dict()
        createdEvent = ClassUnregistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassUnregistered)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUnregistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassUnregistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classUnregistered.to_json()
        createdEvent = ClassUnregistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassUnregistered)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUnregistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassUnregistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classUnregistered.to_bytes()
        createdEvent = ClassUnregistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassUnregistered)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "unregister"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassUnregistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassUnregistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))
