"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStorageEvents.classRegistered import *

class Test_classRegistered_u(unittest.TestCase):
    """
        testing class of the ClassRegistered

            attribute:
                classRegistered: class to test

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
        self.classRegistered = ClassRegistered(
            id=1,
            storageName="memory_registry",
            storageAction="register",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStorageEvent",
            event="class registered",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassRegistered",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassRegistered",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classRegisteredTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classRegistered, ClassRegistered)
        assert isinstance(self.classRegistered, ClassStorageEvent)
        assert isinstance(self.classRegistered, ClassEvent)
        assert isinstance(self.classRegistered, Event)
        assert isinstance(self.classRegistered, MainClass)
        assert isinstance(self.classRegistered, Exception)

        assert self.classRegistered.id == 1
        assert self.classRegistered.storageName == "memory_registry"
        assert self.classRegistered.storageAction == "register"
        assert self.classRegistered.targetId == 42
        assert self.classRegistered.targetClassUuid == "test-target-uuid-1234"
        assert self.classRegistered.eventType == "classStorageEvent"
        assert self.classRegistered.event == "class registered"
        assert self.classRegistered.classType == "ClassRegistered"
        assert self.classRegistered.className == "ClassRegistered"
        assert self.classRegistered.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassRegistered(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "register"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classStorageEvent"
        assert defaultEvt.event == "class registered"
        assert defaultEvt.classType == "ClassRegistered"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassRegistered):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassRegistered(storageName=123)
        with self.assertRaises(TypeError):
            ClassRegistered(storageAction=123)
        with self.assertRaises(TypeError):
            ClassRegistered(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classRegistered.to_dict()
        createdEvent = ClassRegistered.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassRegistered)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassRegistered.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassRegistered.__init_from_dict__({"storageName": "memory_registry"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classRegistered.to_json()
        createdEvent = ClassRegistered.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassRegistered)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassRegistered.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassRegistered.__init_from_json__(json.dumps({"storageName": "memory_registry"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classRegistered.to_bytes()
        createdEvent = ClassRegistered.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassRegistered)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == "memory_registry"
        assert createdEvent.storageAction == "register"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassRegistered.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassRegistered.__init_from_bytes__(json.dumps({"storageName": "memory_registry"}).encode(BYTES_ENCODING))