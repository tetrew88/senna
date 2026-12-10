"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classUnlocked import *

class Test_classUnlocked_u(unittest.TestCase):
    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classUnlocked = ClassUnlocked(
            id=1,
            stateName="readOnly",
            oldState="True",
            newState="False",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classUnlocked",
            event="class unlocked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassUnlocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassUnlocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classUnlockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classUnlocked, ClassUnlocked)
        assert isinstance(self.classUnlocked, ClassStateChanged)
        assert isinstance(self.classUnlocked, ClassStateEvent)
        assert isinstance(self.classUnlocked, ClassEvent)
        assert isinstance(self.classUnlocked, Event)
        assert isinstance(self.classUnlocked, MainClass)
        assert isinstance(self.classUnlocked, Exception)

        assert self.classUnlocked.stateName == "readOnly"
        assert self.classUnlocked.oldState == "True"
        assert self.classUnlocked.newState == "False"
        assert self.classUnlocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassUnlocked(readOnly=False)
        assert defaultEvt.stateName == "readOnly"
        assert defaultEvt.oldState == "True"
        assert defaultEvt.newState == "False"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassUnlocked):
            raise defaultEvt
        with self.assertRaises(ClassStateChanged):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassUnlocked(stateName=123)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        created = ClassUnlocked.__init_from_dict__(self.classUnlocked.to_dict())
        assert isinstance(created, ClassUnlocked)
        assert created.stateName == "readOnly"
        with self.assertRaises(TypeError):
            ClassUnlocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassUnlocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        created = ClassUnlocked.__init_from_json__(self.classUnlocked.to_json())
        assert isinstance(created, ClassUnlocked)
        with self.assertRaises(TypeError):
            ClassUnlocked.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        created = ClassUnlocked.__init_from_bytes__(self.classUnlocked.to_bytes())
        assert isinstance(created, ClassUnlocked)
        with self.assertRaises(TypeError):
            ClassUnlocked.__init_from_bytes__(False)