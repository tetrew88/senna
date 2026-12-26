"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorMetadataErrors.failedUpdateProcessorDescription import *

class Test_failedUpdateProcessorDescription_u(unittest.TestCase):
    """
        testing class of the FailedUpdateProcessorDescription

            attribute:
                failedUpdateProcessorDescription: class to test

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

    def build_failedUpdateProcessorDescription(self, readOnly: bool = False):
        return FailedUpdateProcessorDescription(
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
            eventType="failedUpdateProcessorDescription",
            event="failed update processor description",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessorDescription",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessorDescription",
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
            self.failedUpdateProcessorDescription = self.build_failedUpdateProcessorDescription()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateProcessorDescription, FailedUpdateProcessorDescription)
        assert isinstance(self.failedUpdateProcessorDescription, ProcessorMetadataError)
        assert isinstance(self.failedUpdateProcessorDescription, ProcessorError)
        assert isinstance(self.failedUpdateProcessorDescription, ProcessorEvent)
        assert isinstance(self.failedUpdateProcessorDescription, FailedUpdateSystemComponentDescription)
        assert isinstance(self.failedUpdateProcessorDescription, SystemComponentMetadataError)
        assert isinstance(self.failedUpdateProcessorDescription, SystemComponentError)
        assert isinstance(self.failedUpdateProcessorDescription, SystemComponentEvent)
        assert isinstance(self.failedUpdateProcessorDescription, ClassMetadataError)
        assert isinstance(self.failedUpdateProcessorDescription, ClassMetadataEvent)
        assert isinstance(self.failedUpdateProcessorDescription, ClassError)
        assert isinstance(self.failedUpdateProcessorDescription, ClassEvent)
        assert isinstance(self.failedUpdateProcessorDescription, Error)
        assert isinstance(self.failedUpdateProcessorDescription, Event)
        assert isinstance(self.failedUpdateProcessorDescription, MainClass)
        assert isinstance(self.failedUpdateProcessorDescription, Exception)

        assert self.failedUpdateProcessorDescription.id == 1
        assert self.failedUpdateProcessorDescription.metadataField == "description"
        assert self.failedUpdateProcessorDescription.modifiedKeys == ["description"]
        assert self.failedUpdateProcessorDescription.targetProcessorCurrentFrequency == 3600.0
        assert self.failedUpdateProcessorDescription.targetProcessorUsagePercentage == 12.5
        assert self.failedUpdateProcessorDescription.targetComponentName == "test component"
        assert self.failedUpdateProcessorDescription.targetComponentType == "graphicCard"
        assert self.failedUpdateProcessorDescription.targetSystemId == 7
        assert self.failedUpdateProcessorDescription.targetId == 42
        assert self.failedUpdateProcessorDescription.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateProcessorDescription.targetClassName == "TestTarget"
        assert self.failedUpdateProcessorDescription.targetClassId == 10
        assert self.failedUpdateProcessorDescription.targetClassCode == 256
        assert self.failedUpdateProcessorDescription.eventType == "failedUpdateProcessorDescription"
        assert self.failedUpdateProcessorDescription.event == "failed update processor description"
        assert self.failedUpdateProcessorDescription.classType == "FailedUpdateProcessorDescription"
        assert self.failedUpdateProcessorDescription.className == "FailedUpdateProcessorDescription"
        assert self.failedUpdateProcessorDescription.isConform == True

    def test_creation(self):
        defaultFailedUpdateProcessorDescription = FailedUpdateProcessorDescription()
        assert defaultFailedUpdateProcessorDescription.id == 0
        assert defaultFailedUpdateProcessorDescription.readOnly == True
        assert defaultFailedUpdateProcessorDescription.metadataField == "description"
        assert defaultFailedUpdateProcessorDescription.modifiedKeys == ["description"]
        assert defaultFailedUpdateProcessorDescription.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedUpdateProcessorDescription.targetProcessorUsagePercentage == -1.0
        assert defaultFailedUpdateProcessorDescription.targetComponentName == ""
        assert defaultFailedUpdateProcessorDescription.targetComponentType == ""
        assert defaultFailedUpdateProcessorDescription.targetSystemId == 0
        assert defaultFailedUpdateProcessorDescription.targetId == 0
        assert defaultFailedUpdateProcessorDescription.targetClassUuid == ""
        assert defaultFailedUpdateProcessorDescription.targetClassName == ""
        assert defaultFailedUpdateProcessorDescription.targetClassId == 0
        assert defaultFailedUpdateProcessorDescription.targetClassCode == 0
        assert defaultFailedUpdateProcessorDescription.eventType == "processorMetadataError"
        assert defaultFailedUpdateProcessorDescription.event == "failed update processor description"
        assert defaultFailedUpdateProcessorDescription.eventCode == 500
        assert defaultFailedUpdateProcessorDescription.eventLevel == 2
        assert defaultFailedUpdateProcessorDescription.classType == "FailedUpdateProcessorDescription"
        assert defaultFailedUpdateProcessorDescription.className == "FailedUpdateProcessorDescription"
        assert defaultFailedUpdateProcessorDescription.isConform == True

        with self.assertRaises(FailedUpdateProcessorDescription):
            raise defaultFailedUpdateProcessorDescription
        with self.assertRaises(ProcessorMetadataError):
            raise defaultFailedUpdateProcessorDescription
        with self.assertRaises(ProcessorError):
            raise defaultFailedUpdateProcessorDescription
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedUpdateProcessorDescription
        with self.assertRaises(FailedUpdateSystemComponentDescription):
            raise defaultFailedUpdateProcessorDescription
        with self.assertRaises(SystemComponentMetadataError):
            raise defaultFailedUpdateProcessorDescription
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateProcessorDescription
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateProcessorDescription
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateProcessorDescription
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateProcessorDescription
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateProcessorDescription
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateProcessorDescription
        with self.assertRaises(Error):
            raise defaultFailedUpdateProcessorDescription
        with self.assertRaises(Event):
            raise defaultFailedUpdateProcessorDescription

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
                FailedUpdateProcessorDescription(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateProcessorDescription.to_dict()
        createdFailedUpdateProcessorDescription = FailedUpdateProcessorDescription.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateProcessorDescription, FailedUpdateProcessorDescription)
        assert createdFailedUpdateProcessorDescription == self.failedUpdateProcessorDescription
        assert createdFailedUpdateProcessorDescription.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateProcessorDescription.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorDescription.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateProcessorDescription = FailedUpdateProcessorDescription.__init_from_json__(self.failedUpdateProcessorDescription.to_json())
        assert isinstance(createdFailedUpdateProcessorDescription, FailedUpdateProcessorDescription)
        assert createdFailedUpdateProcessorDescription == self.failedUpdateProcessorDescription

        with self.assertRaises(TypeError):
            FailedUpdateProcessorDescription.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorDescription.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateProcessorDescription = FailedUpdateProcessorDescription.__init_from_bytes__(self.failedUpdateProcessorDescription.to_bytes())
        assert isinstance(createdFailedUpdateProcessorDescription, FailedUpdateProcessorDescription)
        assert createdFailedUpdateProcessorDescription == self.failedUpdateProcessorDescription

        with self.assertRaises(TypeError):
            FailedUpdateProcessorDescription.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorDescription.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateProcessorDescription, attributeName, newValue)
            assert getattr(self.failedUpdateProcessorDescription, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateProcessorDescription, attributeName, badValue)
            assert getattr(self.failedUpdateProcessorDescription, attributeName) == newValue

            self.failedUpdateProcessorDescription.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateProcessorDescription, attributeName, newValue)
            self.failedUpdateProcessorDescription.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateProcessorDescription.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateProcessorDescription, attributeName)
            setattr(self.failedUpdateProcessorDescription, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateProcessorDescription, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateProcessorDescription.check_attributes_conformity() == False
            assert self.failedUpdateProcessorDescription.isConform == False
            assert str(self.failedUpdateProcessorDescription) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateProcessorDescription, f"_{attributeName}", value)
            assert getattr(self.failedUpdateProcessorDescription, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateProcessorDescription.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateProcessorDescription.set_target_from_instance(source) == True
        assert self.failedUpdateProcessorDescription.targetId == 55
        assert self.failedUpdateProcessorDescription.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorDescription.targetClassName == source.className
        assert self.failedUpdateProcessorDescription.targetClassId == 12
        assert self.failedUpdateProcessorDescription.targetClassCode == 0x120
        assert self.failedUpdateProcessorDescription.targetComponentName == source.componentName
        assert self.failedUpdateProcessorDescription.targetComponentType == source.componentType
        assert self.failedUpdateProcessorDescription.targetSystemId == source.systemId
        assert self.failedUpdateProcessorDescription.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorDescription.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessorDescription.set_target_from_instance(badSource) == False
        assert self.failedUpdateProcessorDescription.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessorDescription.set_target_from_instance(source) == False

        self.failedUpdateProcessorDescription.lock()
        assert self.failedUpdateProcessorDescription.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateProcessorDescription.set_target_from_component(source) == True
        assert self.failedUpdateProcessorDescription.targetId == 55
        assert self.failedUpdateProcessorDescription.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorDescription.targetClassName == source.className
        assert self.failedUpdateProcessorDescription.targetClassId == 12
        assert self.failedUpdateProcessorDescription.targetClassCode == 0x120
        assert self.failedUpdateProcessorDescription.targetComponentName == source.componentName
        assert self.failedUpdateProcessorDescription.targetComponentType == source.componentType
        assert self.failedUpdateProcessorDescription.targetSystemId == source.systemId
        assert self.failedUpdateProcessorDescription.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorDescription.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessorDescription.set_target_from_component(badSource) == False
        assert self.failedUpdateProcessorDescription.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessorDescription.set_target_from_component(source) == False

        self.failedUpdateProcessorDescription.lock()
        assert self.failedUpdateProcessorDescription.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateProcessorDescription.update({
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
        assert self.failedUpdateProcessorDescription.metadataField == "tags"
        assert self.failedUpdateProcessorDescription.modifiedKeys == ["tags"]
        assert self.failedUpdateProcessorDescription.targetProcessorCurrentFrequency == 4200.5
        assert self.failedUpdateProcessorDescription.targetProcessorUsagePercentage == 95.5
        assert self.failedUpdateProcessorDescription.targetComponentName == "new component"
        assert self.failedUpdateProcessorDescription.targetComponentType == "soundCard"
        assert self.failedUpdateProcessorDescription.targetSystemId == 8
        assert self.failedUpdateProcessorDescription.targetId == 43
        assert self.failedUpdateProcessorDescription.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateProcessorDescription.targetClassName == "NewTarget"
        assert self.failedUpdateProcessorDescription.targetClassId == 11
        assert self.failedUpdateProcessorDescription.targetClassCode == 257
        assert self.failedUpdateProcessorDescription.description == "updated"

        assert self.failedUpdateProcessorDescription.update({"unknownKey": 1}) == False
        assert self.failedUpdateProcessorDescription.update("not_a_dict") == False
        assert self.failedUpdateProcessorDescription.update({"readOnly": True}) == True
        assert self.failedUpdateProcessorDescription.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateProcessorDescription.to_dict()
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
        assert data["checksum"] == self.failedUpdateProcessorDescription.checksum
        assert "checksum" not in self.failedUpdateProcessorDescription.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateProcessorDescription(readOnly=False)
        assert target.from_dict(self.failedUpdateProcessorDescription.to_dict()) == True
        assert target == self.failedUpdateProcessorDescription

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateProcessorDescription.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateProcessorDescription.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateProcessorDescription)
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
        assert self.failedUpdateProcessorDescription.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateProcessorDescription.uuid == "restored-uuid"
        assert self.failedUpdateProcessorDescription.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateProcessorDescription.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateProcessorDescription.checksum
        assert self.failedUpdateProcessorDescription.restore_identity({}) == False
        assert self.failedUpdateProcessorDescription.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateProcessorDescription.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateProcessorDescription.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateProcessorDescription.clone()
            assert clone.uuid != self.failedUpdateProcessorDescription.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateProcessorDescription.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateProcessorDescription = self.build_failedUpdateProcessorDescription(readOnly=True)
        assert lockedFailedUpdateProcessorDescription.unlock() == True
        assert lockedFailedUpdateProcessorDescription.instanceVersion == 2
        assert lockedFailedUpdateProcessorDescription.unlock() == False
        assert lockedFailedUpdateProcessorDescription.instanceVersion == 2
