"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveResetted import *

class Test_classTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the ClassTimeToLiveResetted

            attribute:
                classTimeToLiveResetted: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    set methods:
                        set_target_from_instance
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classTimeToLiveResetted = ClassTimeToLiveResetted(
            id=1,
            oldTimeToLive=120,
            newTimeToLive=120,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLifeCycleEvent",
            event="class time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassTimeToLiveResetted",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassTimeToLiveResetted",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classTimeToLiveResettedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classTimeToLiveResetted, ClassTimeToLiveResetted)
        assert isinstance(self.classTimeToLiveResetted, ClassTimeToLiveUpdated)
        assert isinstance(self.classTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.classTimeToLiveResetted, ClassEvent)
        assert isinstance(self.classTimeToLiveResetted, Event)
        assert isinstance(self.classTimeToLiveResetted, MainClass)
        assert isinstance(self.classTimeToLiveResetted, Exception)

        assert self.classTimeToLiveResetted.id == 1
        assert self.classTimeToLiveResetted.oldTimeToLive == 120
        assert self.classTimeToLiveResetted.newTimeToLive == 120
        assert self.classTimeToLiveResetted.targetId == 42
        assert self.classTimeToLiveResetted.eventType == "classLifeCycleEvent"
        assert self.classTimeToLiveResetted.event == "class time to live resetted"
        assert self.classTimeToLiveResetted.classType == "ClassTimeToLiveResetted"
        assert self.classTimeToLiveResetted.className == "ClassTimeToLiveResetted"
        assert self.classTimeToLiveResetted.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassTimeToLiveResetted(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.oldTimeToLive == 0
        assert defaultEvt.newTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classLifeCycleEvent"
        assert defaultEvt.event == "class time to live resetted"
        assert defaultEvt.classType == "ClassTimeToLiveResetted"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassTimeToLiveResetted):
            raise defaultEvt
        with self.assertRaises(ClassTimeToLiveUpdated):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassTimeToLiveResetted(oldTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ClassTimeToLiveResetted(newTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ClassTimeToLiveResetted(targetId="bad_int")

    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classTimeToLiveResetted.to_dict()
        createdEvent = ClassTimeToLiveResetted.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassTimeToLiveResetted)
        assert isinstance(createdEvent, ClassTimeToLiveUpdated)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassTimeToLiveResetted.__init_from_dict__({"oldTimeToLive": 120})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classTimeToLiveResetted.to_json()
        createdEvent = ClassTimeToLiveResetted.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassTimeToLiveResetted)
        assert isinstance(createdEvent, ClassTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassTimeToLiveResetted.__init_from_json__(json.dumps({"oldTimeToLive": 120}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classTimeToLiveResetted.to_bytes()
        createdEvent = ClassTimeToLiveResetted.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassTimeToLiveResetted)
        assert isinstance(createdEvent, ClassTimeToLiveUpdated)
        assert createdEvent.oldTimeToLive == 120
        assert createdEvent.newTimeToLive == 120
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassTimeToLiveResetted.__init_from_bytes__(json.dumps({"oldTimeToLive": 120}).encode(BYTES_ENCODING))

    ###methods###
    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = MainClass(id=77, className="SessionToken", classId=14, classCode=0x140, timeToLive=3600)
        assert self.classTimeToLiveResetted.set_target_from_instance(targetObj) == True
        assert self.classTimeToLiveResetted.targetId == 77
        assert self.classTimeToLiveResetted.targetClassUuid == targetObj.uuid
        assert self.classTimeToLiveResetted.targetClassName == "SessionToken"
        assert self.classTimeToLiveResetted.oldTimeToLive == 3600
        assert self.classTimeToLiveResetted.newTimeToLive == 3600

        assert self.classTimeToLiveResetted.set_target_from_instance("not_a_mainclass") == False

        self.classTimeToLiveResetted._readOnly = True
        assert self.classTimeToLiveResetted.set_target_from_instance(targetObj) == False
        self.classTimeToLiveResetted._readOnly = False