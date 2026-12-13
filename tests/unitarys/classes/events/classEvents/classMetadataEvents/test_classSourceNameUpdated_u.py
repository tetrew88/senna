"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classSourceNameUpdated import *

class Test_classSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the ClassSourceNameUpdated

            attribute:
                classSourceNameUpdated: class to test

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
        self.classSourceNameUpdated = ClassSourceNameUpdated(
            id=1,
            metadataField="sourceName",
            modifiedKeys=[],
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classMetadataEvent",
            event="class source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassSourceNameUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassSourceNameUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classSourceNameUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classSourceNameUpdated, ClassSourceNameUpdated)
        assert isinstance(self.classSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.classSourceNameUpdated, ClassEvent)
        assert isinstance(self.classSourceNameUpdated, Event)
        assert isinstance(self.classSourceNameUpdated, MainClass)
        assert isinstance(self.classSourceNameUpdated, Exception)

        assert self.classSourceNameUpdated.id == 1
        assert self.classSourceNameUpdated.metadataField == "sourceName"
        assert self.classSourceNameUpdated.modifiedKeys == []
        assert self.classSourceNameUpdated.targetId == 42
        assert self.classSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.classSourceNameUpdated.eventType == "classMetadataEvent"
        assert self.classSourceNameUpdated.event == "class source name updated"
        assert self.classSourceNameUpdated.classType == "ClassSourceNameUpdated"
        assert self.classSourceNameUpdated.className == "ClassSourceNameUpdated"
        assert self.classSourceNameUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassSourceNameUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "sourceName"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classMetadataEvent"
        assert defaultEvt.event == "class source name updated"
        assert defaultEvt.classType == "ClassSourceNameUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassSourceNameUpdated):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassSourceNameUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            ClassSourceNameUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ClassSourceNameUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classSourceNameUpdated.to_dict()
        createdEvent = ClassSourceNameUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassSourceNameUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassSourceNameUpdated.__init_from_dict__({"metadataField": "sourceName"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classSourceNameUpdated.to_json()
        createdEvent = ClassSourceNameUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassSourceNameUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassSourceNameUpdated.__init_from_json__(json.dumps({"metadataField": "sourceName"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classSourceNameUpdated.to_bytes()
        createdEvent = ClassSourceNameUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassSourceNameUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.metadataField == "sourceName"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassSourceNameUpdated.__init_from_bytes__(json.dumps({"metadataField": "sourceName"}).encode(BYTES_ENCODING))