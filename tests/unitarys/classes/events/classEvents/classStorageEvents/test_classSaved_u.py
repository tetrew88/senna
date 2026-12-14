"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStorageEvents.classSaved import *

class Test_classSaved_u(unittest.TestCase):
    """
        testing class of the ClassSaved

            attribute:
                classSaved: class to test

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
        self.classSaved = ClassSaved(
            id=1,
            storageName="sqlite_store",
            storageAction="save",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classStorageEvent",
            event="class saved",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassSaved",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassSaved",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classSavedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classSaved, ClassSaved)
        assert isinstance(self.classSaved, ClassStorageEvent)
        assert isinstance(self.classSaved, ClassEvent)
        assert isinstance(self.classSaved, Event)
        assert isinstance(self.classSaved, MainClass)
        assert isinstance(self.classSaved, Exception)

        assert self.classSaved.id == 1
        assert self.classSaved.storageName == "sqlite_store"
        assert self.classSaved.storageAction == "save"
        assert self.classSaved.targetId == 42
        assert self.classSaved.targetClassUuid == "test-target-uuid-1234"
        assert self.classSaved.eventType == "classStorageEvent"
        assert self.classSaved.event == "class saved"
        assert self.classSaved.classType == "ClassSaved"
        assert self.classSaved.className == "ClassSaved"
        assert self.classSaved.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassSaved(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.storageName == ""
        assert defaultEvt.storageAction == "save"
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classStorageEvent"
        assert defaultEvt.event == "class saved"
        assert defaultEvt.classType == "ClassSaved"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassSaved):
            raise defaultEvt
        with self.assertRaises(ClassStorageEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassSaved(storageName=123)
        with self.assertRaises(TypeError):
            ClassSaved(storageAction=123)
        with self.assertRaises(TypeError):
            ClassSaved(targetId="bad_int")
            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classSaved.to_dict()
        createdEvent = ClassSaved.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassSaved)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSaved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassSaved.__init_from_dict__({"storageName": "sqlite_store"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classSaved.to_json()
        createdEvent = ClassSaved.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassSaved)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSaved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassSaved.__init_from_json__(json.dumps({"storageName": "sqlite_store"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classSaved.to_bytes()
        createdEvent = ClassSaved.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassSaved)
        assert isinstance(createdEvent, ClassStorageEvent)
        assert createdEvent.storageName == "sqlite_store"
        assert createdEvent.storageAction == "save"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSaved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassSaved.__init_from_bytes__(json.dumps({"storageName": "sqlite_store"}).encode(BYTES_ENCODING))