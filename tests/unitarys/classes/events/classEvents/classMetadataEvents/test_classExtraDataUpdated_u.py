"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classExtraDataUpdated import *

class Test_classExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the ClassExtraDataUpdated

            attribute:
                classExtraDataUpdated: class to test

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
        self.classExtraDataUpdated = ClassExtraDataUpdated(
            id=1,
            metadataField="extraData",
            modifiedKeys=["timeout", "retries"],
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classMetadataEvent",
            event="class extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassExtraDataUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassExtraDataUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classExtraDataUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classExtraDataUpdated, ClassExtraDataUpdated)
        assert isinstance(self.classExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.classExtraDataUpdated, ClassEvent)
        assert isinstance(self.classExtraDataUpdated, Event)
        assert isinstance(self.classExtraDataUpdated, MainClass)
        assert isinstance(self.classExtraDataUpdated, Exception)

        assert self.classExtraDataUpdated.id == 1
        assert self.classExtraDataUpdated.metadataField == "extraData"
        assert self.classExtraDataUpdated.modifiedKeys == ["timeout", "retries"]
        assert self.classExtraDataUpdated.targetId == 42
        assert self.classExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.classExtraDataUpdated.targetClassName == "TestTargetClass"
        assert self.classExtraDataUpdated.targetClassId == 10
        assert self.classExtraDataUpdated.targetClassCode == 0x100
        assert self.classExtraDataUpdated.eventType == "classMetadataEvent"
        assert self.classExtraDataUpdated.event == "class extra data updated"
        assert self.classExtraDataUpdated.classType == "ClassExtraDataUpdated"
        assert self.classExtraDataUpdated.className == "ClassExtraDataUpdated"
        assert self.classExtraDataUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassExtraDataUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "extraData"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.targetClassUuid == ""
        assert defaultEvt.eventType == "classMetadataEvent"
        assert defaultEvt.event == "class extra data updated"
        assert defaultEvt.classType == "ClassExtraDataUpdated"
        assert defaultEvt.className == "ClassExtraDataUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassExtraDataUpdated):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassExtraDataUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            ClassExtraDataUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ClassExtraDataUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classExtraDataUpdated.to_dict()
        createdEvent = ClassExtraDataUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassExtraDataUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert isinstance(createdEvent, Event)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == validDict["metadataField"]
        assert createdEvent.modifiedKeys == validDict["modifiedKeys"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.eventType == "classMetadataEvent"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassExtraDataUpdated.__init_from_dict__({"modifiedKeys": ["a"]})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classExtraDataUpdated.to_json()
        createdEvent = ClassExtraDataUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassExtraDataUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.id == self.classExtraDataUpdated.id
        assert createdEvent.metadataField == self.classExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.classExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassExtraDataUpdated.__init_from_json__(json.dumps({"modifiedKeys": ["a"]}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classExtraDataUpdated.to_bytes()
        createdEvent = ClassExtraDataUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassExtraDataUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.id == self.classExtraDataUpdated.id
        assert createdEvent.metadataField == self.classExtraDataUpdated.metadataField
        assert createdEvent.modifiedKeys == self.classExtraDataUpdated.modifiedKeys
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassExtraDataUpdated.__init_from_bytes__(json.dumps({"modifiedKeys": ["a"]}).encode(BYTES_ENCODING))