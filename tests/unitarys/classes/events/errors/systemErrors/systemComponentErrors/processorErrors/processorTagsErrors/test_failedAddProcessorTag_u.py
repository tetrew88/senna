"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorTagsErrors.failedAddProcessorTag import *

class Test_failedAddProcessorTag_u(unittest.TestCase):
    """
        testing class of the FailedAddProcessorTag

            attribute:
                failedAddProcessorTag: class to test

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

    def build_failedAddProcessorTag(self, readOnly: bool = False):
        return FailedAddProcessorTag(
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
            eventType="failedAddProcessorTag",
            event="failed add processor tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddProcessorTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddProcessorTag",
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
            self.failedAddProcessorTag = self.build_failedAddProcessorTag()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedAddProcessorTag, FailedAddProcessorTag)
        assert isinstance(self.failedAddProcessorTag, ProcessorTagsError)
        assert isinstance(self.failedAddProcessorTag, ProcessorError)
        assert isinstance(self.failedAddProcessorTag, ProcessorEvent)
        assert isinstance(self.failedAddProcessorTag, FailedAddSystemComponentTag)
        assert isinstance(self.failedAddProcessorTag, SystemComponentTagsError)
        assert isinstance(self.failedAddProcessorTag, SystemComponentError)
        assert isinstance(self.failedAddProcessorTag, SystemComponentEvent)
        assert isinstance(self.failedAddProcessorTag, ClassTagsError)
        assert isinstance(self.failedAddProcessorTag, ClassTagsEvent)
        assert isinstance(self.failedAddProcessorTag, ClassError)
        assert isinstance(self.failedAddProcessorTag, ClassEvent)
        assert isinstance(self.failedAddProcessorTag, Error)
        assert isinstance(self.failedAddProcessorTag, Event)
        assert isinstance(self.failedAddProcessorTag, MainClass)
        assert isinstance(self.failedAddProcessorTag, Exception)

        assert self.failedAddProcessorTag.id == 1
        assert self.failedAddProcessorTag.targetTag == "office"
        assert self.failedAddProcessorTag.tagAction == "added"
        assert self.failedAddProcessorTag.targetProcessorCurrentFrequency == 3600.0
        assert self.failedAddProcessorTag.targetProcessorUsagePercentage == 12.5
        assert self.failedAddProcessorTag.targetComponentName == "test component"
        assert self.failedAddProcessorTag.targetComponentType == "graphicCard"
        assert self.failedAddProcessorTag.targetSystemId == 7
        assert self.failedAddProcessorTag.targetId == 42
        assert self.failedAddProcessorTag.targetClassUuid == "test-target-uuid-1234"
        assert self.failedAddProcessorTag.targetClassName == "TestTarget"
        assert self.failedAddProcessorTag.targetClassId == 10
        assert self.failedAddProcessorTag.targetClassCode == 256
        assert self.failedAddProcessorTag.eventType == "failedAddProcessorTag"
        assert self.failedAddProcessorTag.event == "failed add processor tag"
        assert self.failedAddProcessorTag.classType == "FailedAddProcessorTag"
        assert self.failedAddProcessorTag.className == "FailedAddProcessorTag"
        assert self.failedAddProcessorTag.isConform == True

    def test_creation(self):
        defaultFailedAddProcessorTag = FailedAddProcessorTag()
        assert defaultFailedAddProcessorTag.id == 0
        assert defaultFailedAddProcessorTag.readOnly == True
        assert defaultFailedAddProcessorTag.targetTag == ""
        assert defaultFailedAddProcessorTag.tagAction == "add"
        assert defaultFailedAddProcessorTag.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedAddProcessorTag.targetProcessorUsagePercentage == -1.0
        assert defaultFailedAddProcessorTag.targetComponentName == ""
        assert defaultFailedAddProcessorTag.targetComponentType == ""
        assert defaultFailedAddProcessorTag.targetSystemId == 0
        assert defaultFailedAddProcessorTag.targetId == 0
        assert defaultFailedAddProcessorTag.targetClassUuid == ""
        assert defaultFailedAddProcessorTag.targetClassName == ""
        assert defaultFailedAddProcessorTag.targetClassId == 0
        assert defaultFailedAddProcessorTag.targetClassCode == 0
        assert defaultFailedAddProcessorTag.eventType == "processorTagsError"
        assert defaultFailedAddProcessorTag.event == "failed add processor tag"
        assert defaultFailedAddProcessorTag.eventCode == 500
        assert defaultFailedAddProcessorTag.eventLevel == 2
        assert defaultFailedAddProcessorTag.classType == "FailedAddProcessorTag"
        assert defaultFailedAddProcessorTag.className == "FailedAddProcessorTag"
        assert defaultFailedAddProcessorTag.isConform == True

        with self.assertRaises(FailedAddProcessorTag):
            raise defaultFailedAddProcessorTag
        with self.assertRaises(ProcessorTagsError):
            raise defaultFailedAddProcessorTag
        with self.assertRaises(ProcessorError):
            raise defaultFailedAddProcessorTag
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedAddProcessorTag
        with self.assertRaises(FailedAddSystemComponentTag):
            raise defaultFailedAddProcessorTag
        with self.assertRaises(SystemComponentTagsError):
            raise defaultFailedAddProcessorTag
        with self.assertRaises(SystemComponentError):
            raise defaultFailedAddProcessorTag
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedAddProcessorTag
        with self.assertRaises(ClassTagsError):
            raise defaultFailedAddProcessorTag
        with self.assertRaises(ClassTagsEvent):
            raise defaultFailedAddProcessorTag
        with self.assertRaises(ClassError):
            raise defaultFailedAddProcessorTag
        with self.assertRaises(ClassEvent):
            raise defaultFailedAddProcessorTag
        with self.assertRaises(Error):
            raise defaultFailedAddProcessorTag
        with self.assertRaises(Event):
            raise defaultFailedAddProcessorTag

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
                FailedAddProcessorTag(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedAddProcessorTag.to_dict()
        createdFailedAddProcessorTag = FailedAddProcessorTag.__init_from_dict__(validDict)
        assert isinstance(createdFailedAddProcessorTag, FailedAddProcessorTag)
        assert createdFailedAddProcessorTag == self.failedAddProcessorTag
        assert createdFailedAddProcessorTag.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedAddProcessorTag.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedAddProcessorTag.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedAddProcessorTag = FailedAddProcessorTag.__init_from_json__(self.failedAddProcessorTag.to_json())
        assert isinstance(createdFailedAddProcessorTag, FailedAddProcessorTag)
        assert createdFailedAddProcessorTag == self.failedAddProcessorTag

        with self.assertRaises(TypeError):
            FailedAddProcessorTag.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedAddProcessorTag.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedAddProcessorTag = FailedAddProcessorTag.__init_from_bytes__(self.failedAddProcessorTag.to_bytes())
        assert isinstance(createdFailedAddProcessorTag, FailedAddProcessorTag)
        assert createdFailedAddProcessorTag == self.failedAddProcessorTag

        with self.assertRaises(TypeError):
            FailedAddProcessorTag.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedAddProcessorTag.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedAddProcessorTag, attributeName, newValue)
            assert getattr(self.failedAddProcessorTag, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedAddProcessorTag, attributeName, badValue)
            assert getattr(self.failedAddProcessorTag, attributeName) == newValue

            self.failedAddProcessorTag.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedAddProcessorTag, attributeName, newValue)
            self.failedAddProcessorTag.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedAddProcessorTag.check_attributes_conformity() == True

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
            value = getattr(self.failedAddProcessorTag, attributeName)
            setattr(self.failedAddProcessorTag, f"_{attributeName}", badValue)
            assert getattr(self.failedAddProcessorTag, f"check_{attributeName}_conformity")() == False
            assert self.failedAddProcessorTag.check_attributes_conformity() == False
            assert self.failedAddProcessorTag.isConform == False
            assert str(self.failedAddProcessorTag) == NOT_CONFORM_TEXT

            setattr(self.failedAddProcessorTag, f"_{attributeName}", value)
            assert getattr(self.failedAddProcessorTag, f"check_{attributeName}_conformity")() == True
            assert self.failedAddProcessorTag.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedAddProcessorTag.set_target_from_instance(source) == True
        assert self.failedAddProcessorTag.targetId == 55
        assert self.failedAddProcessorTag.targetClassUuid == source.uuid
        assert self.failedAddProcessorTag.targetClassName == source.className
        assert self.failedAddProcessorTag.targetClassId == 12
        assert self.failedAddProcessorTag.targetClassCode == 0x120
        assert self.failedAddProcessorTag.targetComponentName == source.componentName
        assert self.failedAddProcessorTag.targetComponentType == source.componentType
        assert self.failedAddProcessorTag.targetSystemId == source.systemId
        assert self.failedAddProcessorTag.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedAddProcessorTag.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedAddProcessorTag.set_target_from_instance(badSource) == False
        assert self.failedAddProcessorTag.targetId == 55

        source._componentName = 123
        assert self.failedAddProcessorTag.set_target_from_instance(source) == False

        self.failedAddProcessorTag.lock()
        assert self.failedAddProcessorTag.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedAddProcessorTag.set_target_from_component(source) == True
        assert self.failedAddProcessorTag.targetId == 55
        assert self.failedAddProcessorTag.targetClassUuid == source.uuid
        assert self.failedAddProcessorTag.targetClassName == source.className
        assert self.failedAddProcessorTag.targetClassId == 12
        assert self.failedAddProcessorTag.targetClassCode == 0x120
        assert self.failedAddProcessorTag.targetComponentName == source.componentName
        assert self.failedAddProcessorTag.targetComponentType == source.componentType
        assert self.failedAddProcessorTag.targetSystemId == source.systemId
        assert self.failedAddProcessorTag.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedAddProcessorTag.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedAddProcessorTag.set_target_from_component(badSource) == False
        assert self.failedAddProcessorTag.targetId == 55

        source._componentName = 123
        assert self.failedAddProcessorTag.set_target_from_component(source) == False

        self.failedAddProcessorTag.lock()
        assert self.failedAddProcessorTag.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedAddProcessorTag.update({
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
        assert self.failedAddProcessorTag.targetTag == "home"
        assert self.failedAddProcessorTag.tagAction == "removed"
        assert self.failedAddProcessorTag.targetProcessorCurrentFrequency == 4200.5
        assert self.failedAddProcessorTag.targetProcessorUsagePercentage == 95.5
        assert self.failedAddProcessorTag.targetComponentName == "new component"
        assert self.failedAddProcessorTag.targetComponentType == "soundCard"
        assert self.failedAddProcessorTag.targetSystemId == 8
        assert self.failedAddProcessorTag.targetId == 43
        assert self.failedAddProcessorTag.targetClassUuid == "new-target-uuid"
        assert self.failedAddProcessorTag.targetClassName == "NewTarget"
        assert self.failedAddProcessorTag.targetClassId == 11
        assert self.failedAddProcessorTag.targetClassCode == 257
        assert self.failedAddProcessorTag.description == "updated"

        assert self.failedAddProcessorTag.update({"unknownKey": 1}) == False
        assert self.failedAddProcessorTag.update("not_a_dict") == False
        assert self.failedAddProcessorTag.update({"readOnly": True}) == True
        assert self.failedAddProcessorTag.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedAddProcessorTag.to_dict()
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
        assert data["checksum"] == self.failedAddProcessorTag.checksum
        assert "checksum" not in self.failedAddProcessorTag.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedAddProcessorTag(readOnly=False)
        assert target.from_dict(self.failedAddProcessorTag.to_dict()) == True
        assert target == self.failedAddProcessorTag

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedAddProcessorTag.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedAddProcessorTag.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedAddProcessorTag)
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
        assert self.failedAddProcessorTag.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedAddProcessorTag.uuid == "restored-uuid"
        assert self.failedAddProcessorTag.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedAddProcessorTag.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedAddProcessorTag.checksum
        assert self.failedAddProcessorTag.restore_identity({}) == False
        assert self.failedAddProcessorTag.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedAddProcessorTag.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedAddProcessorTag.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedAddProcessorTag.clone()
            assert clone.uuid != self.failedAddProcessorTag.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedAddProcessorTag.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedAddProcessorTag = self.build_failedAddProcessorTag(readOnly=True)
        assert lockedFailedAddProcessorTag.unlock() == True
        assert lockedFailedAddProcessorTag.instanceVersion == 2
        assert lockedFailedAddProcessorTag.unlock() == False
        assert lockedFailedAddProcessorTag.instanceVersion == 2
