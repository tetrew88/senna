"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classDisabled import *

class Test_classDisabled_u(unittest.TestCase):
    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classDisabled = ClassDisabled(
            id=1,
            stateName="isActive",
            oldState="True",
            newState="False",
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classDisabled",
            event="class disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassDisabled",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassDisabled",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classDisabledTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classDisabled, ClassDisabled)
        assert isinstance(self.classDisabled, ClassStateChanged)
        assert isinstance(self.classDisabled, ClassStateEvent)
        assert isinstance(self.classDisabled, ClassEvent)
        assert isinstance(self.classDisabled, Event)
        assert isinstance(self.classDisabled, MainClass)
        assert isinstance(self.classDisabled, Exception)

        assert self.classDisabled.id == 1
        assert self.classDisabled.stateName == "isActive"
        assert self.classDisabled.oldState == "True"
        assert self.classDisabled.newState == "False"
        assert self.classDisabled.targetId == 42
        assert self.classDisabled.eventType == "classDisabled"
        assert self.classDisabled.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassDisabled(readOnly=False)
        assert defaultEvt.stateName == "isActive"
        assert defaultEvt.oldState == "True"
        assert defaultEvt.newState == "False"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassDisabled):
            raise defaultEvt
        with self.assertRaises(ClassStateChanged):
            raise defaultEvt
        with self.assertRaises(ClassStateEvent):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassDisabled(stateName=123)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classDisabled.to_dict()
        created = ClassDisabled.__init_from_dict__(validDict)
        assert isinstance(created, ClassDisabled)
        assert created.stateName == "isActive"
        assert created.oldState == "True"
        assert created.newState == "False"

        with self.assertRaises(TypeError):
            ClassDisabled.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassDisabled.__init_from_dict__({"stateName": "isActive"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        created = ClassDisabled.__init_from_json__(self.classDisabled.to_json())
        assert isinstance(created, ClassDisabled)
        assert created.isConform == True
        with self.assertRaises(TypeError):
            ClassDisabled.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        created = ClassDisabled.__init_from_bytes__(self.classDisabled.to_bytes())
        assert isinstance(created, ClassDisabled)
        assert created.isConform == True
        with self.assertRaises(TypeError):
            ClassDisabled.__init_from_bytes__(False)