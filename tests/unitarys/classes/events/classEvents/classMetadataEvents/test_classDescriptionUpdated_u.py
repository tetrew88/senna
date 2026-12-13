"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classDescriptionUpdated import *

class Test_classDescriptionUpdated_u(unittest.TestCase):
    """
        testing class of the ClassDescriptionUpdated

            attribute:
                classDescriptionUpdated: class to test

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
        self.classDescriptionUpdated = ClassDescriptionUpdated(
            id=1,
            metadataField="description",
            modifiedKeys=[],
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classMetadataEvent",
            event="class description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassDescriptionUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassDescriptionUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classDescriptionUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classDescriptionUpdated, ClassDescriptionUpdated)
        assert isinstance(self.classDescriptionUpdated, ClassMetadataEvent)
        assert isinstance(self.classDescriptionUpdated, ClassEvent)
        assert isinstance(self.classDescriptionUpdated, Event)
        assert isinstance(self.classDescriptionUpdated, MainClass)
        assert isinstance(self.classDescriptionUpdated, Exception)

        assert self.classDescriptionUpdated.id == 1
        assert self.classDescriptionUpdated.metadataField == "description"
        assert self.classDescriptionUpdated.modifiedKeys == []
        assert self.classDescriptionUpdated.targetId == 42
        assert self.classDescriptionUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.classDescriptionUpdated.eventType == "classMetadataEvent"
        assert self.classDescriptionUpdated.event == "class description updated"
        assert self.classDescriptionUpdated.classType == "ClassDescriptionUpdated"
        assert self.classDescriptionUpdated.className == "ClassDescriptionUpdated"
        assert self.classDescriptionUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassDescriptionUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "description"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classMetadataEvent"
        assert defaultEvt.event == "class description updated"
        assert defaultEvt.classType == "ClassDescriptionUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassDescriptionUpdated):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassDescriptionUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            ClassDescriptionUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ClassDescriptionUpdated(targetId="bad_int")


    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classDescriptionUpdated.to_dict()
        createdEvent = ClassDescriptionUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassDescriptionUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "description"
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDescriptionUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassDescriptionUpdated.__init_from_dict__({"metadataField": "description"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classDescriptionUpdated.to_json()
        createdEvent = ClassDescriptionUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassDescriptionUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDescriptionUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassDescriptionUpdated.__init_from_json__(json.dumps({"metadataField": "description"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classDescriptionUpdated.to_bytes()
        createdEvent = ClassDescriptionUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassDescriptionUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.metadataField == "description"
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassDescriptionUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassDescriptionUpdated.__init_from_bytes__(json.dumps({"metadataField": "description"}).encode(BYTES_ENCODING))