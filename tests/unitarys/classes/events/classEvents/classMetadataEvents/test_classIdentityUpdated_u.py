"""extra import"""
import json
import unittest

from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classIdentityUpdated import *

class Test_classIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the ClassIdentityUpdated

            attribute:
                classIdentityUpdated: class to test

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
        self.classIdentityUpdated = ClassIdentityUpdated(
            id=1,
            metadataField="identity",
            modifiedKeys=["className", "classCode"],
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=20,
            eventType="classMetadataEvent",
            event="class identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=False,
            classType="ClassIdentityUpdated",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="ClassIdentityUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["classIdentityUpdatedTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.classIdentityUpdated, ClassIdentityUpdated)
        assert isinstance(self.classIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.classIdentityUpdated, ClassEvent)
        assert isinstance(self.classIdentityUpdated, Event)
        assert isinstance(self.classIdentityUpdated, MainClass)
        assert isinstance(self.classIdentityUpdated, Exception)

        assert self.classIdentityUpdated.id == 1
        assert self.classIdentityUpdated.metadataField == "identity"
        assert self.classIdentityUpdated.modifiedKeys == ["className", "classCode"]
        assert self.classIdentityUpdated.targetId == 42
        assert self.classIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.classIdentityUpdated.eventType == "classMetadataEvent"
        assert self.classIdentityUpdated.event == "class identity updated"
        assert self.classIdentityUpdated.classType == "ClassIdentityUpdated"
        assert self.classIdentityUpdated.className == "ClassIdentityUpdated"
        assert self.classIdentityUpdated.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultEvt = ClassIdentityUpdated(readOnly=False)
        assert defaultEvt.id == 0
        assert defaultEvt.metadataField == "identity"
        assert defaultEvt.modifiedKeys == []
        assert defaultEvt.targetId == 0
        assert defaultEvt.eventType == "classMetadataEvent"
        assert defaultEvt.event == "class identity updated"
        assert defaultEvt.classType == "ClassIdentityUpdated"
        assert defaultEvt.isConform == True

        with self.assertRaises(ClassIdentityUpdated):
            raise defaultEvt
        with self.assertRaises(ClassMetadataEvent):
            raise defaultEvt
        with self.assertRaises(ClassEvent):
            raise defaultEvt
        with self.assertRaises(Event):
            raise defaultEvt

        with self.assertRaises(TypeError):
            ClassIdentityUpdated(metadataField=123)
        with self.assertRaises(TypeError):
            ClassIdentityUpdated(modifiedKeys="not_a_list")
        with self.assertRaises(TypeError):
            ClassIdentityUpdated(targetId="bad_int")

            
    ###static methods###
    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.classIdentityUpdated.to_dict()
        createdEvent = ClassIdentityUpdated.__init_from_dict__(validDict)

        assert isinstance(createdEvent, ClassIdentityUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert isinstance(createdEvent, ClassEvent)
        assert createdEvent.id == validDict["id"]
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.targetId == validDict["targetId"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ClassIdentityUpdated.__init_from_dict__({"metadataField": "identity"})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        validJson = self.classIdentityUpdated.to_json()
        createdEvent = ClassIdentityUpdated.__init_from_json__(validJson)

        assert isinstance(createdEvent, ClassIdentityUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ClassIdentityUpdated.__init_from_json__(json.dumps({"metadataField": "identity"}))

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        validBytes = self.classIdentityUpdated.to_bytes()
        createdEvent = ClassIdentityUpdated.__init_from_bytes__(validBytes)

        assert isinstance(createdEvent, ClassIdentityUpdated)
        assert isinstance(createdEvent, ClassMetadataEvent)
        assert createdEvent.metadataField == "identity"
        assert createdEvent.modifiedKeys == ["className", "classCode"]
        assert createdEvent.isConform == True

        with self.assertRaises(TypeError):
            ClassIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ClassIdentityUpdated.__init_from_bytes__(json.dumps({"metadataField": "identity"}).encode(BYTES_ENCODING))
