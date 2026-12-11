"""extra import"""
import json
import unittest
from unittest import mock
from unittest.mock import patch

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classLifeCycleEvents.classTimeToLiveReset import *

class Test_classTimeToLiveReset_u(unittest.TestCase):
    """
        testing class of the ClassTimeToLiveReset

            attribute:
                classTimeToLiveReset: class to test

            test list:
                class conformity
                creation

                properties:
                    targetTimeToLive

                methods:
                    static methods:
                        __init_from_dict__
                        __init_from_json__
                        __init_from_bytes__

                    check methods:
                        check_targetTimeToLive_conformity
                        check_attributes_conformity

                    set methods:
                        set_target_from_instance

                    update methods:
                        update

                    trans type methods:
                        to_dict
                        from_dict

                    base methods:
                        __str__
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.classTimeToLiveReset = ClassTimeToLiveReset(
            id=1,
            targetTimeToLive=300,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classTimeToLiveReset",
            event="class time to live reset",
            subEvent="ttlRenewed",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassTimeToLiveReset",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassTimeToLiveReset",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classTimeToLiveResetTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classTimeToLiveReset, ClassTimeToLiveReset)
        assert isinstance(self.classTimeToLiveReset, ClassLifeCycleEvent)
        assert isinstance(self.classTimeToLiveReset, ClassEvent)
        assert isinstance(self.classTimeToLiveReset, Event)
        assert isinstance(self.classTimeToLiveReset, MainClass)
        assert isinstance(self.classTimeToLiveReset, Exception)

        assert self.classTimeToLiveReset.id == 1
        assert self.classTimeToLiveReset.targetTimeToLive == 300
        assert self.classTimeToLiveReset.targetId == 42
        assert self.classTimeToLiveReset.targetClassUuid == "test-target-uuid-1234"
        assert self.classTimeToLiveReset.eventType == "classTimeToLiveReset"
        assert self.classTimeToLiveReset.event == "class time to live reset"
        assert self.classTimeToLiveReset.classType == "ClassTimeToLiveReset"
        assert self.classTimeToLiveReset.className == "ClassTimeToLiveReset"
        assert self.classTimeToLiveReset.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassTimeToLiveReset(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.targetTimeToLive == 0
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "classTimeToLiveReset"
        assert defaultEvt.event == "class time to live reset"
        assert defaultEvt.classType == "ClassTimeToLiveReset"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassTimeToLiveReset):
            raise defaultEvt
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassTimeToLiveReset(targetTimeToLive="bad_int")
        with self.assertRaises(TypeError):
            ClassTimeToLiveReset(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classTimeToLiveReset.to_dict()
        createdEvent = ClassTimeToLiveReset.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassTimeToLiveReset)
        assert isinstance(createdEvent, ClassLifeCycleEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.targetTimeToLive == validDict["targetTimeToLive"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTimeToLiveReset.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassTimeToLiveReset.__init_from_dict__({"targetTimeToLive": 300})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classTimeToLiveReset.to_json()
        createdEvent = ClassTimeToLiveReset.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassTimeToLiveReset)
        assert createdEvent.targetTimeToLive == self.classTimeToLiveReset.targetTimeToLive
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTimeToLiveReset.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassTimeToLiveReset.__init_from_json__(json.dumps({"targetTimeToLive": 300}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classTimeToLiveReset.to_bytes()
        createdEvent = ClassTimeToLiveReset.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassTimeToLiveReset)
        assert createdEvent.targetTimeToLive == self.classTimeToLiveReset.targetTimeToLive
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassTimeToLiveReset.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassTimeToLiveReset.__init_from_bytes__(json.dumps({"targetTimeToLive": 300}).encode(BYTES_ENCODING))


    ###properties###
    def test_targetTimeToLive(self):
        assert self.classTimeToLiveReset.targetTimeToLive == 300

    def test_targetTimeToLive_setter(self):
        self.classTimeToLiveReset.targetTimeToLive = 600
        assert self.classTimeToLiveReset.targetTimeToLive == 600

        self.classTimeToLiveReset._readOnly = True
        with self.assertRaises(PermissionError):
            self.classTimeToLiveReset.targetTimeToLive = 900
        self.classTimeToLiveReset._readOnly = False

        with self.assertRaises(TypeError):
            self.classTimeToLiveReset.targetTimeToLive = "invalid"


    ###methods###
    """check methods"""
    def test_check_targetTimeToLive_conformity(self):
        assert self.classTimeToLiveReset.check_targetTimeToLive_conformity() == True
        with mock.patch.object(self.classTimeToLiveReset, "_targetTimeToLive", new="bad"):
            assert self.classTimeToLiveReset.check_targetTimeToLive_conformity() == False

    def test_check_attributes_conformity(self):
        assert self.classTimeToLiveReset.check_attributes_conformity() == True

        with patch.object(ClassLifeCycleEvent, 'check_attributes_conformity', return_value=False):
            assert self.classTimeToLiveReset.check_attributes_conformity() == False

        with patch.object(self.classTimeToLiveReset, 'check_targetTimeToLive_conformity', return_value=False):
            assert self.classTimeToLiveReset.check_attributes_conformity() == False


    """set methods"""
    def test_set_target_from_instance(self):
        targetObj = MainClass(id=88, className="SensorDevice", classId=12, classCode=0x120, timeToLive=450)
        assert self.classTimeToLiveReset.set_target_from_instance(targetObj) == True
        assert self.classTimeToLiveReset.targetId == 88
        assert self.classTimeToLiveReset.targetClassUuid == targetObj.uuid
        assert self.classTimeToLiveReset.targetTimeToLive == 450

        assert self.classTimeToLiveReset.set_target_from_instance("not_a_mainclass") == False

        self.classTimeToLiveReset._readOnly = True
        assert self.classTimeToLiveReset.set_target_from_instance(targetObj) == False
        self.classTimeToLiveReset._readOnly = False


    """update methods"""
    def test_update(self):
        updateData = {
            "id": 99,
            "targetTimeToLive": 1200,
            "targetId": 88,
            "unknownKey": "ignored"
        }

        assert self.classTimeToLiveReset.update(updateData) == True
        assert self.classTimeToLiveReset.id == 99
        assert self.classTimeToLiveReset.targetTimeToLive == 1200
        assert self.classTimeToLiveReset.targetId == 88

        assert self.classTimeToLiveReset.update(False) == False
        assert self.classTimeToLiveReset.update({"unknownOnly": 123}) == False

        self.classTimeToLiveReset._readOnly = True
        assert self.classTimeToLiveReset.update(updateData) == False
        self.classTimeToLiveReset._readOnly = False


    """trans type methods"""
    def test_to_dict(self):
        data = self.classTimeToLiveReset.to_dict()
        assert data["id"] == 1
        assert data["targetTimeToLive"] == 300
        assert data["targetId"] == 42
        assert "checksum" in data

        dataNoChecksum = self.classTimeToLiveReset.to_dict(excludeChecksum=True)
        assert "checksum" not in dataNoChecksum

        with patch.object(self.classTimeToLiveReset, 'check_conformity', return_value=False):
            assert self.classTimeToLiveReset.to_dict() == {}

    def test_from_dict(self):
        data = self.classTimeToLiveReset.to_dict()
        data["targetTimeToLive"] = 900
        data["targetId"] = 77
        assert self.classTimeToLiveReset.from_dict(data) == True
        assert self.classTimeToLiveReset.targetTimeToLive == 900
        assert self.classTimeToLiveReset.targetId == 77

        assert self.classTimeToLiveReset.from_dict(False) == False
        assert self.classTimeToLiveReset.from_dict({"bad": "dict"}) == False

        self.classTimeToLiveReset._readOnly = True
        assert self.classTimeToLiveReset.from_dict(data) == False
        self.classTimeToLiveReset._readOnly = False

    """base methods"""
    def test___str__(self):
        strOutput = str(self.classTimeToLiveReset)
        assert "id: 1" in strOutput
        assert "targetTimeToLive: 300" in strOutput
        assert "targetId: 42" in strOutput

        with patch.object(self.classTimeToLiveReset, 'check_conformity', return_value=False):
            assert str(self.classTimeToLiveReset) == "class not conform"