"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorIdentityUpdated import *

class Test_processorIdentityUpdated_u(unittest.TestCase):
    """
        testing class of the ProcessorIdentityUpdated

            attribute:
                processorIdentityUpdated: class to test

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

    def build_processorIdentityUpdated(self, readOnly: bool = False):
        return ProcessorIdentityUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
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
            eventType="processorIdentityUpdated",
            event="processor identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorIdentityUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorIdentityUpdated",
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
            self.processorIdentityUpdated = self.build_processorIdentityUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorIdentityUpdated, ProcessorIdentityUpdated)
        assert isinstance(self.processorIdentityUpdated, ProcessorMetadataEvent)
        assert isinstance(self.processorIdentityUpdated, ProcessorEvent)
        assert isinstance(self.processorIdentityUpdated, SystemComponentIdentityUpdated)
        assert isinstance(self.processorIdentityUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.processorIdentityUpdated, SystemComponentEvent)
        assert isinstance(self.processorIdentityUpdated, ClassMetadataEvent)
        assert isinstance(self.processorIdentityUpdated, ClassEvent)
        assert isinstance(self.processorIdentityUpdated, Event)
        assert isinstance(self.processorIdentityUpdated, MainClass)
        assert isinstance(self.processorIdentityUpdated, Exception)

        assert self.processorIdentityUpdated.id == 1
        assert self.processorIdentityUpdated.modifiedKeys == ["description"]
        assert self.processorIdentityUpdated.metadataField == "description"
        assert self.processorIdentityUpdated.targetProcessorCurrentFrequency == 3600.0
        assert self.processorIdentityUpdated.targetProcessorUsagePercentage == 12.5
        assert self.processorIdentityUpdated.targetComponentName == "test component"
        assert self.processorIdentityUpdated.targetComponentType == "graphicCard"
        assert self.processorIdentityUpdated.targetSystemId == 7
        assert self.processorIdentityUpdated.targetId == 42
        assert self.processorIdentityUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.processorIdentityUpdated.targetClassName == "TestTarget"
        assert self.processorIdentityUpdated.targetClassId == 10
        assert self.processorIdentityUpdated.targetClassCode == 256
        assert self.processorIdentityUpdated.eventType == "processorIdentityUpdated"
        assert self.processorIdentityUpdated.event == "processor identity updated"
        assert self.processorIdentityUpdated.classType == "ProcessorIdentityUpdated"
        assert self.processorIdentityUpdated.className == "ProcessorIdentityUpdated"
        assert self.processorIdentityUpdated.isConform == True

    def test_creation(self):
        defaultProcessorIdentityUpdated = ProcessorIdentityUpdated()
        assert defaultProcessorIdentityUpdated.id == 0
        assert defaultProcessorIdentityUpdated.readOnly == True
        assert defaultProcessorIdentityUpdated.modifiedKeys == []
        assert defaultProcessorIdentityUpdated.metadataField == "identity"
        assert defaultProcessorIdentityUpdated.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorIdentityUpdated.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorIdentityUpdated.targetComponentName == ""
        assert defaultProcessorIdentityUpdated.targetComponentType == ""
        assert defaultProcessorIdentityUpdated.targetSystemId == 0
        assert defaultProcessorIdentityUpdated.targetId == 0
        assert defaultProcessorIdentityUpdated.targetClassUuid == ""
        assert defaultProcessorIdentityUpdated.targetClassName == ""
        assert defaultProcessorIdentityUpdated.targetClassId == 0
        assert defaultProcessorIdentityUpdated.targetClassCode == 0
        assert defaultProcessorIdentityUpdated.eventType == "processorMetadataEvent"
        assert defaultProcessorIdentityUpdated.event == "processor identity updated"
        assert defaultProcessorIdentityUpdated.eventCode == 0
        assert defaultProcessorIdentityUpdated.eventLevel == 0
        assert defaultProcessorIdentityUpdated.classType == "ProcessorIdentityUpdated"
        assert defaultProcessorIdentityUpdated.className == "ProcessorIdentityUpdated"
        assert defaultProcessorIdentityUpdated.isConform == True

        with self.assertRaises(ProcessorIdentityUpdated):
            raise defaultProcessorIdentityUpdated
        with self.assertRaises(ProcessorMetadataEvent):
            raise defaultProcessorIdentityUpdated
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorIdentityUpdated
        with self.assertRaises(SystemComponentIdentityUpdated):
            raise defaultProcessorIdentityUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultProcessorIdentityUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorIdentityUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultProcessorIdentityUpdated
        with self.assertRaises(ClassEvent):
            raise defaultProcessorIdentityUpdated
        with self.assertRaises(Event):
            raise defaultProcessorIdentityUpdated

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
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
                ProcessorIdentityUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorIdentityUpdated.to_dict()
        createdProcessorIdentityUpdated = ProcessorIdentityUpdated.__init_from_dict__(validDict)
        assert isinstance(createdProcessorIdentityUpdated, ProcessorIdentityUpdated)
        assert createdProcessorIdentityUpdated == self.processorIdentityUpdated
        assert createdProcessorIdentityUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorIdentityUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorIdentityUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorIdentityUpdated = ProcessorIdentityUpdated.__init_from_json__(self.processorIdentityUpdated.to_json())
        assert isinstance(createdProcessorIdentityUpdated, ProcessorIdentityUpdated)
        assert createdProcessorIdentityUpdated == self.processorIdentityUpdated

        with self.assertRaises(TypeError):
            ProcessorIdentityUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorIdentityUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorIdentityUpdated = ProcessorIdentityUpdated.__init_from_bytes__(self.processorIdentityUpdated.to_bytes())
        assert isinstance(createdProcessorIdentityUpdated, ProcessorIdentityUpdated)
        assert createdProcessorIdentityUpdated == self.processorIdentityUpdated

        with self.assertRaises(TypeError):
            ProcessorIdentityUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorIdentityUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("modifiedKeys", ["tags"], "bad_list"),
            ("metadataField", "tags", 123),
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
            setattr(self.processorIdentityUpdated, attributeName, newValue)
            assert getattr(self.processorIdentityUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorIdentityUpdated, attributeName, badValue)
            assert getattr(self.processorIdentityUpdated, attributeName) == newValue

            self.processorIdentityUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorIdentityUpdated, attributeName, newValue)
            self.processorIdentityUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorIdentityUpdated.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("modifiedKeys", "bad_list"),
            ("metadataField", 123),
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
            value = getattr(self.processorIdentityUpdated, attributeName)
            setattr(self.processorIdentityUpdated, f"_{attributeName}", badValue)
            assert getattr(self.processorIdentityUpdated, f"check_{attributeName}_conformity")() == False
            assert self.processorIdentityUpdated.check_attributes_conformity() == False
            assert self.processorIdentityUpdated.isConform == False
            assert str(self.processorIdentityUpdated) == NOT_CONFORM_TEXT

            setattr(self.processorIdentityUpdated, f"_{attributeName}", value)
            assert getattr(self.processorIdentityUpdated, f"check_{attributeName}_conformity")() == True
            assert self.processorIdentityUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorIdentityUpdated.set_target_from_instance(source) == True
        assert self.processorIdentityUpdated.targetId == 55
        assert self.processorIdentityUpdated.targetClassUuid == source.uuid
        assert self.processorIdentityUpdated.targetClassName == source.className
        assert self.processorIdentityUpdated.targetClassId == 12
        assert self.processorIdentityUpdated.targetClassCode == 0x120
        assert self.processorIdentityUpdated.targetComponentName == source.componentName
        assert self.processorIdentityUpdated.targetComponentType == source.componentType
        assert self.processorIdentityUpdated.targetSystemId == source.systemId
        assert self.processorIdentityUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorIdentityUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorIdentityUpdated.set_target_from_instance(badSource) == False
        assert self.processorIdentityUpdated.targetId == 55

        source._componentName = 123
        assert self.processorIdentityUpdated.set_target_from_instance(source) == False

        self.processorIdentityUpdated.lock()
        assert self.processorIdentityUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorIdentityUpdated.set_target_from_component(source) == True
        assert self.processorIdentityUpdated.targetId == 55
        assert self.processorIdentityUpdated.targetClassUuid == source.uuid
        assert self.processorIdentityUpdated.targetClassName == source.className
        assert self.processorIdentityUpdated.targetClassId == 12
        assert self.processorIdentityUpdated.targetClassCode == 0x120
        assert self.processorIdentityUpdated.targetComponentName == source.componentName
        assert self.processorIdentityUpdated.targetComponentType == source.componentType
        assert self.processorIdentityUpdated.targetSystemId == source.systemId
        assert self.processorIdentityUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorIdentityUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorIdentityUpdated.set_target_from_component(badSource) == False
        assert self.processorIdentityUpdated.targetId == 55

        source._componentName = 123
        assert self.processorIdentityUpdated.set_target_from_component(source) == False

        self.processorIdentityUpdated.lock()
        assert self.processorIdentityUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorIdentityUpdated.update({
            "modifiedKeys": ["tags"],
            "metadataField": "tags",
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
        assert self.processorIdentityUpdated.modifiedKeys == ["tags"]
        assert self.processorIdentityUpdated.metadataField == "tags"
        assert self.processorIdentityUpdated.targetProcessorCurrentFrequency == 4200.5
        assert self.processorIdentityUpdated.targetProcessorUsagePercentage == 95.5
        assert self.processorIdentityUpdated.targetComponentName == "new component"
        assert self.processorIdentityUpdated.targetComponentType == "soundCard"
        assert self.processorIdentityUpdated.targetSystemId == 8
        assert self.processorIdentityUpdated.targetId == 43
        assert self.processorIdentityUpdated.targetClassUuid == "new-target-uuid"
        assert self.processorIdentityUpdated.targetClassName == "NewTarget"
        assert self.processorIdentityUpdated.targetClassId == 11
        assert self.processorIdentityUpdated.targetClassCode == 257
        assert self.processorIdentityUpdated.description == "updated"

        assert self.processorIdentityUpdated.update({"unknownKey": 1}) == False
        assert self.processorIdentityUpdated.update("not_a_dict") == False
        assert self.processorIdentityUpdated.update({"readOnly": True}) == True
        assert self.processorIdentityUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorIdentityUpdated.to_dict()
        assert data["modifiedKeys"] == ["description"]
        assert data["metadataField"] == "description"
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
        assert data["checksum"] == self.processorIdentityUpdated.checksum
        assert "checksum" not in self.processorIdentityUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorIdentityUpdated(readOnly=False)
        assert target.from_dict(self.processorIdentityUpdated.to_dict()) == True
        assert target == self.processorIdentityUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorIdentityUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorIdentityUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorIdentityUpdated)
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
        assert self.processorIdentityUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorIdentityUpdated.uuid == "restored-uuid"
        assert self.processorIdentityUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorIdentityUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorIdentityUpdated.checksum
        assert self.processorIdentityUpdated.restore_identity({}) == False
        assert self.processorIdentityUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorIdentityUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorIdentityUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorIdentityUpdated.clone()
            assert clone.uuid != self.processorIdentityUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorIdentityUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorIdentityUpdated = self.build_processorIdentityUpdated(readOnly=True)
        assert lockedProcessorIdentityUpdated.unlock() == True
        assert lockedProcessorIdentityUpdated.instanceVersion == 2
        assert lockedProcessorIdentityUpdated.unlock() == False
        assert lockedProcessorIdentityUpdated.instanceVersion == 2
