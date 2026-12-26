"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedRemoveProcessorTag import *

class Test_failedRemoveProcessorTag_u(unittest.TestCase):
    """
        testing class of the FailedRemoveProcessorTag

            attribute:
                failedRemoveProcessorTag: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_component
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_failedRemoveProcessorTag(self, readOnly: bool = False):
        return FailedRemoveProcessorTag(
            id=1,
            targetTag="office",
            tagAction="added",
            targetProcessorCurrentFrequency=3600.0,
            targetProcessorUsagePercentage=12.5,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedRemoveProcessorTag",
            event="failed remove processor tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedRemoveProcessorTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedRemoveProcessorTag",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.failedRemoveProcessorTag = self.build_failedRemoveProcessorTag()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedRemoveProcessorTag, FailedRemoveProcessorTag)
        assert isinstance(self.failedRemoveProcessorTag, ProcessorTagsError)
        assert isinstance(self.failedRemoveProcessorTag, ProcessorError)
        assert isinstance(self.failedRemoveProcessorTag, ProcessorEvent)
        assert isinstance(self.failedRemoveProcessorTag, FailedRemoveSystemComponentTag)
        assert isinstance(self.failedRemoveProcessorTag, SystemComponentTagsError)
        assert isinstance(self.failedRemoveProcessorTag, SystemComponentError)
        assert isinstance(self.failedRemoveProcessorTag, SystemComponentEvent)
        assert isinstance(self.failedRemoveProcessorTag, ClassTagsError)
        assert isinstance(self.failedRemoveProcessorTag, ClassTagsEvent)
        assert isinstance(self.failedRemoveProcessorTag, ClassError)
        assert isinstance(self.failedRemoveProcessorTag, ClassEvent)
        assert isinstance(self.failedRemoveProcessorTag, Error)
        assert isinstance(self.failedRemoveProcessorTag, Event)
        assert isinstance(self.failedRemoveProcessorTag, MainClass)
        assert isinstance(self.failedRemoveProcessorTag, Exception)

        assert self.failedRemoveProcessorTag.id == 1
        assert self.failedRemoveProcessorTag.targetTag == "office"
        assert self.failedRemoveProcessorTag.tagAction == "added"
        assert self.failedRemoveProcessorTag.targetProcessorCurrentFrequency == 3600.0
        assert self.failedRemoveProcessorTag.targetProcessorUsagePercentage == 12.5
        assert self.failedRemoveProcessorTag.targetComponentName == "test component"
        assert self.failedRemoveProcessorTag.targetComponentType == "graphicCard"
        assert self.failedRemoveProcessorTag.targetSystemId == 7
        assert self.failedRemoveProcessorTag.targetId == 42
        assert self.failedRemoveProcessorTag.targetClassUuid == "test-target-uuid-1234"
        assert self.failedRemoveProcessorTag.targetClassName == "TestTarget"
        assert self.failedRemoveProcessorTag.targetClassId == 10
        assert self.failedRemoveProcessorTag.targetClassCode == 256
        assert self.failedRemoveProcessorTag.eventType == "failedRemoveProcessorTag"
        assert self.failedRemoveProcessorTag.event == "failed remove processor tag"
        assert self.failedRemoveProcessorTag.classType == "FailedRemoveProcessorTag"
        assert self.failedRemoveProcessorTag.className == "FailedRemoveProcessorTag"
        assert self.failedRemoveProcessorTag.isConform == True

    def test_creation(self):
        defaultFailedRemoveProcessorTag = FailedRemoveProcessorTag()
        assert defaultFailedRemoveProcessorTag.id == 0
        assert defaultFailedRemoveProcessorTag.readOnly == True
        assert defaultFailedRemoveProcessorTag.targetTag == ""
        assert defaultFailedRemoveProcessorTag.tagAction == "remove"
        assert defaultFailedRemoveProcessorTag.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedRemoveProcessorTag.targetProcessorUsagePercentage == -1.0
        assert defaultFailedRemoveProcessorTag.targetComponentName == ""
        assert defaultFailedRemoveProcessorTag.targetComponentType == ""
        assert defaultFailedRemoveProcessorTag.targetSystemId == 0
        assert defaultFailedRemoveProcessorTag.targetId == 0
        assert defaultFailedRemoveProcessorTag.targetClassUuid == ""
        assert defaultFailedRemoveProcessorTag.targetClassName == ""
        assert defaultFailedRemoveProcessorTag.targetClassId == 0
        assert defaultFailedRemoveProcessorTag.targetClassCode == 0
        assert defaultFailedRemoveProcessorTag.eventType == "processorTagsError"
        assert defaultFailedRemoveProcessorTag.event == "failed remove processor tag"
        assert defaultFailedRemoveProcessorTag.eventCode == 500
        assert defaultFailedRemoveProcessorTag.eventLevel == 2
        assert defaultFailedRemoveProcessorTag.classType == "FailedRemoveProcessorTag"
        assert defaultFailedRemoveProcessorTag.className == "FailedRemoveProcessorTag"
        assert defaultFailedRemoveProcessorTag.isConform == True

        with self.assertRaises(FailedRemoveProcessorTag):
            raise defaultFailedRemoveProcessorTag
        with self.assertRaises(ProcessorTagsError):
            raise defaultFailedRemoveProcessorTag
        with self.assertRaises(ProcessorError):
            raise defaultFailedRemoveProcessorTag
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedRemoveProcessorTag
        with self.assertRaises(FailedRemoveSystemComponentTag):
            raise defaultFailedRemoveProcessorTag
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedRemoveProcessorTag
        with self.assertRaises(SystemComponentError):
            raise defaultFailedRemoveProcessorTag
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedRemoveProcessorTag
        with self.assertRaises(ClassTagsError):
            raise defaultFailedRemoveProcessorTag
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedRemoveProcessorTag
        with self.assertRaises(ClassError):
            raise defaultFailedRemoveProcessorTag
        with self.assertRaises(ClassEvent):
            raise defaultFailedRemoveProcessorTag
        with self.assertRaises(Error):
            raise defaultFailedRemoveProcessorTag
        with self.assertRaises(Event):
            raise defaultFailedRemoveProcessorTag

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
            ("targetProcessorCurrentFrequency", "bad_float"),
            ("targetProcessorUsagePercentage", "bad_float"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                FailedRemoveProcessorTag(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedRemoveProcessorTag.to_dict()
        createdFailedRemoveProcessorTag = FailedRemoveProcessorTag.__init_from_dict__(validDict)
        assert isinstance(createdFailedRemoveProcessorTag, FailedRemoveProcessorTag)
        assert createdFailedRemoveProcessorTag == self.failedRemoveProcessorTag
        assert createdFailedRemoveProcessorTag.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedRemoveProcessorTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedRemoveProcessorTag.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedRemoveProcessorTag = FailedRemoveProcessorTag.__init_from_json__(self.failedRemoveProcessorTag.to_json())
        assert isinstance(createdFailedRemoveProcessorTag, FailedRemoveProcessorTag)
        assert createdFailedRemoveProcessorTag == self.failedRemoveProcessorTag

        with self.assertRaises(TypeError):
            FailedRemoveProcessorTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedRemoveProcessorTag.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedRemoveProcessorTag = FailedRemoveProcessorTag.__init_from_bytes__(self.failedRemoveProcessorTag.to_bytes())
        assert isinstance(createdFailedRemoveProcessorTag, FailedRemoveProcessorTag)
        assert createdFailedRemoveProcessorTag == self.failedRemoveProcessorTag

        with self.assertRaises(TypeError):
            FailedRemoveProcessorTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedRemoveProcessorTag.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetTag", "home", 123),
            ("tagAction", "removed", 123),
            ("targetProcessorCurrentFrequency", 4200.5, "bad_float"),
            ("targetProcessorUsagePercentage", 95.5, "bad_float"),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedRemoveProcessorTag, attributeName, newValue)
            assert getattr(self.failedRemoveProcessorTag, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedRemoveProcessorTag, attributeName, badValue)
            assert getattr(self.failedRemoveProcessorTag, attributeName) == newValue

            self.failedRemoveProcessorTag.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedRemoveProcessorTag, attributeName, newValue)
            self.failedRemoveProcessorTag.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedRemoveProcessorTag.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetTag", 123),
            ("tagAction", 123),
            ("targetProcessorCurrentFrequency", "bad_float"),
            ("targetProcessorUsagePercentage", "bad_float"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedRemoveProcessorTag, attributeName)
            setattr(self.failedRemoveProcessorTag, f"_{attributeName}", badValue)
            assert getattr(self.failedRemoveProcessorTag, f"check_{attributeName}_conformity")() == False
            assert self.failedRemoveProcessorTag.check_attributes_conformity() == False
            assert self.failedRemoveProcessorTag.isConform == False
            assert str(self.failedRemoveProcessorTag) == NOT_CONFORM_TEXT

            setattr(self.failedRemoveProcessorTag, f"_{attributeName}", value)
            assert getattr(self.failedRemoveProcessorTag, f"check_{attributeName}_conformity")() == True
            assert self.failedRemoveProcessorTag.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedRemoveProcessorTag.set_target_from_instance(source) == True
        assert self.failedRemoveProcessorTag.targetId == 55
        assert self.failedRemoveProcessorTag.targetClassUuid == source.uuid
        assert self.failedRemoveProcessorTag.targetClassName == source.className
        assert self.failedRemoveProcessorTag.targetClassId == 12
        assert self.failedRemoveProcessorTag.targetClassCode == 0x120
        assert self.failedRemoveProcessorTag.targetComponentName == source.componentName
        assert self.failedRemoveProcessorTag.targetComponentType == source.componentType
        assert self.failedRemoveProcessorTag.targetSystemId == source.systemId
        assert self.failedRemoveProcessorTag.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedRemoveProcessorTag.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedRemoveProcessorTag.set_target_from_instance(badSource) == False
        assert self.failedRemoveProcessorTag.targetId == 55

        source._componentName = 123
        assert self.failedRemoveProcessorTag.set_target_from_instance(source) == False

        self.failedRemoveProcessorTag.lock()
        assert self.failedRemoveProcessorTag.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedRemoveProcessorTag.set_target_from_component(source) == True
        assert self.failedRemoveProcessorTag.targetId == 55
        assert self.failedRemoveProcessorTag.targetClassUuid == source.uuid
        assert self.failedRemoveProcessorTag.targetClassName == source.className
        assert self.failedRemoveProcessorTag.targetClassId == 12
        assert self.failedRemoveProcessorTag.targetClassCode == 0x120
        assert self.failedRemoveProcessorTag.targetComponentName == source.componentName
        assert self.failedRemoveProcessorTag.targetComponentType == source.componentType
        assert self.failedRemoveProcessorTag.targetSystemId == source.systemId
        assert self.failedRemoveProcessorTag.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedRemoveProcessorTag.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedRemoveProcessorTag.set_target_from_component(badSource) == False
        assert self.failedRemoveProcessorTag.targetId == 55

        source._componentName = 123
        assert self.failedRemoveProcessorTag.set_target_from_component(source) == False

        self.failedRemoveProcessorTag.lock()
        assert self.failedRemoveProcessorTag.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedRemoveProcessorTag.update({
            "targetTag": "home",
            "tagAction": "removed",
            "targetProcessorCurrentFrequency": 4200.5,
            "targetProcessorUsagePercentage": 95.5,
            "targetComponentName": "new component",
            "targetComponentType": "soundCard",
            "targetSystemId": 8,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.failedRemoveProcessorTag.targetTag == "home"
        assert self.failedRemoveProcessorTag.tagAction == "removed"
        assert self.failedRemoveProcessorTag.targetProcessorCurrentFrequency == 4200.5
        assert self.failedRemoveProcessorTag.targetProcessorUsagePercentage == 95.5
        assert self.failedRemoveProcessorTag.targetComponentName == "new component"
        assert self.failedRemoveProcessorTag.targetComponentType == "soundCard"
        assert self.failedRemoveProcessorTag.targetSystemId == 8
        assert self.failedRemoveProcessorTag.targetId == 43
        assert self.failedRemoveProcessorTag.targetClassUuid == "new-target-uuid"
        assert self.failedRemoveProcessorTag.targetClassName == "NewTarget"
        assert self.failedRemoveProcessorTag.targetClassId == 11
        assert self.failedRemoveProcessorTag.targetClassCode == 257
        assert self.failedRemoveProcessorTag.description == "updated"

        assert self.failedRemoveProcessorTag.update({"unknownKey": 1}) == False
        assert self.failedRemoveProcessorTag.update("not_a_dict") == False
        assert self.failedRemoveProcessorTag.update({"readOnly": True}) == True
        assert self.failedRemoveProcessorTag.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedRemoveProcessorTag.to_dict()
        assert data["targetTag"] == "office"
        assert data["tagAction"] == "added"
        assert data["targetProcessorCurrentFrequency"] == 3600.0
        assert data["targetProcessorUsagePercentage"] == 12.5
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedRemoveProcessorTag.checksum
        assert "checksum" not in self.failedRemoveProcessorTag.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedRemoveProcessorTag(readOnly=False)
        assert target.from_dict(self.failedRemoveProcessorTag.to_dict()) == True
        assert target == self.failedRemoveProcessorTag

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedRemoveProcessorTag.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedRemoveProcessorTag.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedRemoveProcessorTag)
        assert "targetTag: office" in text
        assert "tagAction: added" in text
        assert "targetProcessorCurrentFrequency: 3600.0" in text
        assert "targetProcessorUsagePercentage: 12.5" in text
        assert "targetComponentName: test component" in text
        assert "targetComponentType: graphicCard" in text
        assert "targetSystemId: 7" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.failedRemoveProcessorTag.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedRemoveProcessorTag.uuid == "restored-uuid"
        assert self.failedRemoveProcessorTag.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedRemoveProcessorTag.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedRemoveProcessorTag.checksum
        assert self.failedRemoveProcessorTag.restore_identity({}) == False
        assert self.failedRemoveProcessorTag.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedRemoveProcessorTag.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedRemoveProcessorTag.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedRemoveProcessorTag.clone()
            assert clone.uuid != self.failedRemoveProcessorTag.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedRemoveProcessorTag.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedRemoveProcessorTag = self.build_failedRemoveProcessorTag(readOnly=True)
        assert lockedFailedRemoveProcessorTag.unlock() == True
        assert lockedFailedRemoveProcessorTag.instanceVersion == 2
        assert lockedFailedRemoveProcessorTag.unlock() == False
        assert lockedFailedRemoveProcessorTag.instanceVersion == 2
