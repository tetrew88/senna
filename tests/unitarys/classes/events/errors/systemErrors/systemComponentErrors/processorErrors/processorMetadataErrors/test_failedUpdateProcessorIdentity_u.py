"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorIdentity import *

class Test_failedUpdateProcessorIdentity_u(unittest.TestCase):
    """
        testing class of the FailedUpdateProcessorIdentity

            attribute:
                failedUpdateProcessorIdentity: class to test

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

    def build_failedUpdateProcessorIdentity(self, readOnly: bool = False):
        return FailedUpdateProcessorIdentity(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="failedUpdateProcessorIdentity",
            event="failed update processor identity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessorIdentity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessorIdentity",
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
            self.failedUpdateProcessorIdentity = self.build_failedUpdateProcessorIdentity()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateProcessorIdentity, FailedUpdateProcessorIdentity)
        assert isinstance(self.failedUpdateProcessorIdentity, ProcessorMetadataError)
        assert isinstance(self.failedUpdateProcessorIdentity, ProcessorError)
        assert isinstance(self.failedUpdateProcessorIdentity, ProcessorEvent)
        assert isinstance(self.failedUpdateProcessorIdentity, FailedUpdateSystemComponentIdentity)
        assert isinstance(self.failedUpdateProcessorIdentity, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateProcessorIdentity, SystemComponentError)
        assert isinstance(self.failedUpdateProcessorIdentity, SystemComponentEvent)
        assert isinstance(self.failedUpdateProcessorIdentity, ClassMetadataError)
        assert isinstance(self.failedUpdateProcessorIdentity, ClassMetadataEvent)
        assert isinstance(self.failedUpdateProcessorIdentity, ClassError)
        assert isinstance(self.failedUpdateProcessorIdentity, ClassEvent)
        assert isinstance(self.failedUpdateProcessorIdentity, Error)
        assert isinstance(self.failedUpdateProcessorIdentity, Event)
        assert isinstance(self.failedUpdateProcessorIdentity, MainClass)
        assert isinstance(self.failedUpdateProcessorIdentity, Exception)

        assert self.failedUpdateProcessorIdentity.id == 1
        assert self.failedUpdateProcessorIdentity.metadataField == "description"
        assert self.failedUpdateProcessorIdentity.modifiedKeys == ["description"]
        assert self.failedUpdateProcessorIdentity.targetProcessorCurrentFrequency == 3600.0
        assert self.failedUpdateProcessorIdentity.targetProcessorUsagePercentage == 12.5
        assert self.failedUpdateProcessorIdentity.targetComponentName == "test component"
        assert self.failedUpdateProcessorIdentity.targetComponentType == "graphicCard"
        assert self.failedUpdateProcessorIdentity.targetSystemId == 7
        assert self.failedUpdateProcessorIdentity.targetId == 42
        assert self.failedUpdateProcessorIdentity.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateProcessorIdentity.targetClassName == "TestTarget"
        assert self.failedUpdateProcessorIdentity.targetClassId == 10
        assert self.failedUpdateProcessorIdentity.targetClassCode == 256
        assert self.failedUpdateProcessorIdentity.eventType == "failedUpdateProcessorIdentity"
        assert self.failedUpdateProcessorIdentity.event == "failed update processor identity"
        assert self.failedUpdateProcessorIdentity.classType == "FailedUpdateProcessorIdentity"
        assert self.failedUpdateProcessorIdentity.className == "FailedUpdateProcessorIdentity"
        assert self.failedUpdateProcessorIdentity.isConform == True

    def test_creation(self):
        defaultFailedUpdateProcessorIdentity = FailedUpdateProcessorIdentity()
        assert defaultFailedUpdateProcessorIdentity.id == 0
        assert defaultFailedUpdateProcessorIdentity.readOnly == True
        assert defaultFailedUpdateProcessorIdentity.metadataField == "identity"
        assert defaultFailedUpdateProcessorIdentity.modifiedKeys == []
        assert defaultFailedUpdateProcessorIdentity.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedUpdateProcessorIdentity.targetProcessorUsagePercentage == -1.0
        assert defaultFailedUpdateProcessorIdentity.targetComponentName == ""
        assert defaultFailedUpdateProcessorIdentity.targetComponentType == ""
        assert defaultFailedUpdateProcessorIdentity.targetSystemId == 0
        assert defaultFailedUpdateProcessorIdentity.targetId == 0
        assert defaultFailedUpdateProcessorIdentity.targetClassUuid == ""
        assert defaultFailedUpdateProcessorIdentity.targetClassName == ""
        assert defaultFailedUpdateProcessorIdentity.targetClassId == 0
        assert defaultFailedUpdateProcessorIdentity.targetClassCode == 0
        assert defaultFailedUpdateProcessorIdentity.eventType == "processorMetadataError"
        assert defaultFailedUpdateProcessorIdentity.event == "failed update processor identity"
        assert defaultFailedUpdateProcessorIdentity.eventCode == 500
        assert defaultFailedUpdateProcessorIdentity.eventLevel == 2
        assert defaultFailedUpdateProcessorIdentity.classType == "FailedUpdateProcessorIdentity"
        assert defaultFailedUpdateProcessorIdentity.className == "FailedUpdateProcessorIdentity"
        assert defaultFailedUpdateProcessorIdentity.isConform == True

        with self.assertRaises(FailedUpdateProcessorIdentity):
            raise defaultFailedUpdateProcessorIdentity
        with self.assertRaises(ProcessorMetadataError):
            raise defaultFailedUpdateProcessorIdentity
        with self.assertRaises(ProcessorError):
            raise defaultFailedUpdateProcessorIdentity
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedUpdateProcessorIdentity
        with self.assertRaises(FailedUpdateSystemComponentIdentity):
            raise defaultFailedUpdateProcessorIdentity
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateProcessorIdentity
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateProcessorIdentity
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateProcessorIdentity
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateProcessorIdentity
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateProcessorIdentity
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateProcessorIdentity
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateProcessorIdentity
        with self.assertRaises(Error):
            raise defaultFailedUpdateProcessorIdentity
        with self.assertRaises(Event):
            raise defaultFailedUpdateProcessorIdentity

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                FailedUpdateProcessorIdentity(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateProcessorIdentity.to_dict()
        createdFailedUpdateProcessorIdentity = FailedUpdateProcessorIdentity.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateProcessorIdentity, FailedUpdateProcessorIdentity)
        assert createdFailedUpdateProcessorIdentity == self.failedUpdateProcessorIdentity
        assert createdFailedUpdateProcessorIdentity.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateProcessorIdentity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorIdentity.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateProcessorIdentity = FailedUpdateProcessorIdentity.__init_from_json__(self.failedUpdateProcessorIdentity.to_json())
        assert isinstance(createdFailedUpdateProcessorIdentity, FailedUpdateProcessorIdentity)
        assert createdFailedUpdateProcessorIdentity == self.failedUpdateProcessorIdentity

        with self.assertRaises(TypeError):
            FailedUpdateProcessorIdentity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorIdentity.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateProcessorIdentity = FailedUpdateProcessorIdentity.__init_from_bytes__(self.failedUpdateProcessorIdentity.to_bytes())
        assert isinstance(createdFailedUpdateProcessorIdentity, FailedUpdateProcessorIdentity)
        assert createdFailedUpdateProcessorIdentity == self.failedUpdateProcessorIdentity

        with self.assertRaises(TypeError):
            FailedUpdateProcessorIdentity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorIdentity.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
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
            setattr(self.failedUpdateProcessorIdentity, attributeName, newValue)
            assert getattr(self.failedUpdateProcessorIdentity, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateProcessorIdentity, attributeName, badValue)
            assert getattr(self.failedUpdateProcessorIdentity, attributeName) == newValue

            self.failedUpdateProcessorIdentity.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateProcessorIdentity, attributeName, newValue)
            self.failedUpdateProcessorIdentity.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateProcessorIdentity.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
            value = getattr(self.failedUpdateProcessorIdentity, attributeName)
            setattr(self.failedUpdateProcessorIdentity, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateProcessorIdentity, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateProcessorIdentity.check_attributes_conformity() == False
            assert self.failedUpdateProcessorIdentity.isConform == False
            assert str(self.failedUpdateProcessorIdentity) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateProcessorIdentity, f"_{attributeName}", value)
            assert getattr(self.failedUpdateProcessorIdentity, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateProcessorIdentity.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateProcessorIdentity.set_target_from_instance(source) == True
        assert self.failedUpdateProcessorIdentity.targetId == 55
        assert self.failedUpdateProcessorIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorIdentity.targetClassName == source.className
        assert self.failedUpdateProcessorIdentity.targetClassId == 12
        assert self.failedUpdateProcessorIdentity.targetClassCode == 0x120
        assert self.failedUpdateProcessorIdentity.targetComponentName == source.componentName
        assert self.failedUpdateProcessorIdentity.targetComponentType == source.componentType
        assert self.failedUpdateProcessorIdentity.targetSystemId == source.systemId
        assert self.failedUpdateProcessorIdentity.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorIdentity.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessorIdentity.set_target_from_instance(badSource) == False
        assert self.failedUpdateProcessorIdentity.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessorIdentity.set_target_from_instance(source) == False

        self.failedUpdateProcessorIdentity.lock()
        assert self.failedUpdateProcessorIdentity.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateProcessorIdentity.set_target_from_component(source) == True
        assert self.failedUpdateProcessorIdentity.targetId == 55
        assert self.failedUpdateProcessorIdentity.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorIdentity.targetClassName == source.className
        assert self.failedUpdateProcessorIdentity.targetClassId == 12
        assert self.failedUpdateProcessorIdentity.targetClassCode == 0x120
        assert self.failedUpdateProcessorIdentity.targetComponentName == source.componentName
        assert self.failedUpdateProcessorIdentity.targetComponentType == source.componentType
        assert self.failedUpdateProcessorIdentity.targetSystemId == source.systemId
        assert self.failedUpdateProcessorIdentity.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorIdentity.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessorIdentity.set_target_from_component(badSource) == False
        assert self.failedUpdateProcessorIdentity.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessorIdentity.set_target_from_component(source) == False

        self.failedUpdateProcessorIdentity.lock()
        assert self.failedUpdateProcessorIdentity.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateProcessorIdentity.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.failedUpdateProcessorIdentity.metadataField == "tags"
        assert self.failedUpdateProcessorIdentity.modifiedKeys == ["tags"]
        assert self.failedUpdateProcessorIdentity.targetProcessorCurrentFrequency == 4200.5
        assert self.failedUpdateProcessorIdentity.targetProcessorUsagePercentage == 95.5
        assert self.failedUpdateProcessorIdentity.targetComponentName == "new component"
        assert self.failedUpdateProcessorIdentity.targetComponentType == "soundCard"
        assert self.failedUpdateProcessorIdentity.targetSystemId == 8
        assert self.failedUpdateProcessorIdentity.targetId == 43
        assert self.failedUpdateProcessorIdentity.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateProcessorIdentity.targetClassName == "NewTarget"
        assert self.failedUpdateProcessorIdentity.targetClassId == 11
        assert self.failedUpdateProcessorIdentity.targetClassCode == 257
        assert self.failedUpdateProcessorIdentity.description == "updated"

        assert self.failedUpdateProcessorIdentity.update({"unknownKey": 1}) == False
        assert self.failedUpdateProcessorIdentity.update("not_a_dict") == False
        assert self.failedUpdateProcessorIdentity.update({"readOnly": True}) == True
        assert self.failedUpdateProcessorIdentity.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateProcessorIdentity.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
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
        assert data["checksum"] == self.failedUpdateProcessorIdentity.checksum
        assert "checksum" not in self.failedUpdateProcessorIdentity.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateProcessorIdentity(readOnly=False)
        assert target.from_dict(self.failedUpdateProcessorIdentity.to_dict()) == True
        assert target == self.failedUpdateProcessorIdentity

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateProcessorIdentity.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateProcessorIdentity.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateProcessorIdentity)
        assert "metadataField: description" in text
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
        assert self.failedUpdateProcessorIdentity.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateProcessorIdentity.uuid == "restored-uuid"
        assert self.failedUpdateProcessorIdentity.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateProcessorIdentity.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateProcessorIdentity.checksum
        assert self.failedUpdateProcessorIdentity.restore_identity({}) == False
        assert self.failedUpdateProcessorIdentity.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateProcessorIdentity.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateProcessorIdentity.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateProcessorIdentity.clone()
            assert clone.uuid != self.failedUpdateProcessorIdentity.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateProcessorIdentity.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateProcessorIdentity = self.build_failedUpdateProcessorIdentity(readOnly=True)
        assert lockedFailedUpdateProcessorIdentity.unlock() == True
        assert lockedFailedUpdateProcessorIdentity.instanceVersion == 2
        assert lockedFailedUpdateProcessorIdentity.unlock() == False
        assert lockedFailedUpdateProcessorIdentity.instanceVersion == 2
