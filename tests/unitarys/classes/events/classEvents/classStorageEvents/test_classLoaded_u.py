"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStorageEvents.classLoaded import *

class Test_classLoaded_u(unittest.TestCase):
    """
        testing class of the ClassLoaded

            attribute:
                classLoaded: class to test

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
        self.classLoaded = ClassLoaded(
            id=1,
            storageName="sqlite_store",
            storageAction="load",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStorageEvent",
            event="class loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassLoaded",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassLoaded",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classLoadedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classLoaded, ClassLoaded)
        assert isinstance(self.classLoaded, ClassStorageEvent)
        assert isinstance(self.classLoaded, ClassEvent)
        assert isinstance(self.classLoaded, Event)
        assert isinstance(self.classLoaded, MainClass)
        assert isinstance(self.classLoaded, Exception)

        assert self.classLoaded.id == 1
        assert self.classLoaded.storageName == "sqlite_store"
        assert self.classLoaded.storageAction == "load"
        assert self.classLoaded.targetId == 42
        assert self.classLoaded.targetClassUuid == "test-target-uuid-1234"
        assert self.classLoaded.eventType == "classStorageEvent"
        assert self.classLoaded.event == "class loaded"
        assert self.classLoaded.classType == "ClassLoaded"
        assert self.classLoaded.className == "ClassLoaded"
        assert self.classLoaded.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassLoaded(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "load"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classStorageEvent"
        assert defaultEvt.event == "class loaded"
        assert defaultEvt.classType == "ClassLoaded"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassLoaded):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassLoaded(storageName=123)
        with self.assertRaises(TypeError):
            ClassLoaded(storageAction=123)
        with self.assertRaises(TypeError):
            ClassLoaded(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classLoaded.to_dict()
        createdEvent = ClassLoaded.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassLoaded)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassLoaded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassLoaded.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classLoaded.to_json()
        createdEvent = ClassLoaded.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassLoaded)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassLoaded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassLoaded.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classLoaded.to_bytes()
        createdEvent = ClassLoaded.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassLoaded)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "load"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassLoaded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassLoaded.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))