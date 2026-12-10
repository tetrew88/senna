"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classLocked import *

class Test_classLocked_u(unittest.TestCase):
    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classLocked = ClassLocked(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classLocked",
            event="class locked",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassLocked",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassLocked",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classLockedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classLocked, ClassLocked)
        assert isinstance(self.classLocked, ClassStateChanged)
        assert isinstance(self.classLocked, ClassStateEvent)
        assert isinstance(self.classLocked, ClassEvent)
        assert isinstance(self.classLocked, Event)
        assert isinstance(self.classLocked, MainClass)
        assert isinstance(self.classLocked, Exception)

        assert self.classLocked.stateName == "readOnly"
        assert self.classLocked.oldState == "False"
        assert self.classLocked.newState == "True"
        assert self.classLocked.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassLocked(readOnly=False)
        assert defaultEvt.stateName == "readOnly"
        assert defaultEvt.oldState == "False"
        assert defaultEvt.newState == "True"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassLocked):
            raise defaultEvt
        with self.assertRaises(ClassStateChanged):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassLocked(stateName=123)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        created = ClassLocked.__init_from_dict__(self.classLocked.to_dict())
        assert isinstance(created, ClassLocked)
        assert created.stateName == "readOnly"
        with self.assertRaises(TypeError):
            ClassLocked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassLocked.__init_from_dict__({"stateName": "readOnly"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        created = ClassLocked.__init_from_json__(self.classLocked.to_json())
        assert isinstance(created, ClassLocked)
        with self.assertRaises(TypeError):
            ClassLocked.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        created = ClassLocked.__init_from_bytes__(self.classLocked.to_bytes())
        assert isinstance(created, ClassLocked)
        with self.assertRaises(TypeError):
            ClassLocked.__init_from_bytes__(False)