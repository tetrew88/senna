"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorDescriptionUpdated import *

class Test_processorDescriptionUpdated_u(unittest.TestCase):
    """
        testing class of the ProcessorDescriptionUpdated

            attribute:
                processorDescriptionUpdated: class to test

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

    def build_processorDescriptionUpdated(self, readOnly: bool = False):
        return ProcessorDescriptionUpdated(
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
            eventType="processorDescriptionUpdated",
            event="processor description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorDescriptionUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorDescriptionUpdated",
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
            self.processorDescriptionUpdated = self.build_processorDescriptionUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorDescriptionUpdated, ProcessorDescriptionUpdated)
        assert isinstance(self.processorDescriptionUpdated, ProcessorMetadataEvent)
        assert isinstance(self.processorDescriptionUpdated, ProcessorEvent)
        assert isinstance(self.processorDescriptionUpdated, SystemComponentDescriptionUpdated)
        assert isinstance(self.processorDescriptionUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.processorDescriptionUpdated, SystemComponentEvent)
        assert isinstance(self.processorDescriptionUpdated, ClassMetadataEvent)
        assert isinstance(self.processorDescriptionUpdated, ClassEvent)
        assert isinstance(self.processorDescriptionUpdated, Event)
        assert isinstance(self.processorDescriptionUpdated, MainClass)
        assert isinstance(self.processorDescriptionUpdated, Exception)

        assert self.processorDescriptionUpdated.id == 1
        assert self.processorDescriptionUpdated.modifiedKeys == ["description"]
        assert self.processorDescriptionUpdated.metadataField == "description"
        assert self.processorDescriptionUpdated.targetProcessorCurrentFrequency == 3600.0
        assert self.processorDescriptionUpdated.targetProcessorUsagePercentage == 12.5
        assert self.processorDescriptionUpdated.targetComponentName == "test component"
        assert self.processorDescriptionUpdated.targetComponentType == "graphicCard"
        assert self.processorDescriptionUpdated.targetSystemId == 7
        assert self.processorDescriptionUpdated.targetId == 42
        assert self.processorDescriptionUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.processorDescriptionUpdated.targetClassName == "TestTarget"
        assert self.processorDescriptionUpdated.targetClassId == 10
        assert self.processorDescriptionUpdated.targetClassCode == 256
        assert self.processorDescriptionUpdated.eventType == "processorDescriptionUpdated"
        assert self.processorDescriptionUpdated.event == "processor description updated"
        assert self.processorDescriptionUpdated.classType == "ProcessorDescriptionUpdated"
        assert self.processorDescriptionUpdated.className == "ProcessorDescriptionUpdated"
        assert self.processorDescriptionUpdated.isConform == True

    def test_creation(self):
        defaultProcessorDescriptionUpdated = ProcessorDescriptionUpdated()
        assert defaultProcessorDescriptionUpdated.id == 0
        assert defaultProcessorDescriptionUpdated.readOnly == True
        assert defaultProcessorDescriptionUpdated.modifiedKeys == []
        assert defaultProcessorDescriptionUpdated.metadataField == "description"
        assert defaultProcessorDescriptionUpdated.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorDescriptionUpdated.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorDescriptionUpdated.targetComponentName == ""
        assert defaultProcessorDescriptionUpdated.targetComponentType == ""
        assert defaultProcessorDescriptionUpdated.targetSystemId == 0
        assert defaultProcessorDescriptionUpdated.targetId == 0
        assert defaultProcessorDescriptionUpdated.targetClassUuid == ""
        assert defaultProcessorDescriptionUpdated.targetClassName == ""
        assert defaultProcessorDescriptionUpdated.targetClassId == 0
        assert defaultProcessorDescriptionUpdated.targetClassCode == 0
        assert defaultProcessorDescriptionUpdated.eventType == "processorMetadataEvent"
        assert defaultProcessorDescriptionUpdated.event == "processor description updated"
        assert defaultProcessorDescriptionUpdated.eventCode == 0
        assert defaultProcessorDescriptionUpdated.eventLevel == 0
        assert defaultProcessorDescriptionUpdated.classType == "ProcessorDescriptionUpdated"
        assert defaultProcessorDescriptionUpdated.className == "ProcessorDescriptionUpdated"
        assert defaultProcessorDescriptionUpdated.isConform == True

        with self.assertRaises(ProcessorDescriptionUpdated):
            raise defaultProcessorDescriptionUpdated
        with self.assertRaises(ProcessorMetadataEvent):
            raise defaultProcessorDescriptionUpdated
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorDescriptionUpdated
        with self.assertRaises(SystemComponentDescriptionUpdated):
            raise defaultProcessorDescriptionUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultProcessorDescriptionUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorDescriptionUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultProcessorDescriptionUpdated
        with self.assertRaises(ClassEvent):
            raise defaultProcessorDescriptionUpdated
        with self.assertRaises(Event):
            raise defaultProcessorDescriptionUpdated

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
                ProcessorDescriptionUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorDescriptionUpdated.to_dict()
        createdProcessorDescriptionUpdated = ProcessorDescriptionUpdated.__init_from_dict__(validDict)
        assert isinstance(createdProcessorDescriptionUpdated, ProcessorDescriptionUpdated)
        assert createdProcessorDescriptionUpdated == self.processorDescriptionUpdated
        assert createdProcessorDescriptionUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorDescriptionUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorDescriptionUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorDescriptionUpdated = ProcessorDescriptionUpdated.__init_from_json__(self.processorDescriptionUpdated.to_json())
        assert isinstance(createdProcessorDescriptionUpdated, ProcessorDescriptionUpdated)
        assert createdProcessorDescriptionUpdated == self.processorDescriptionUpdated

        with self.assertRaises(TypeError):
            ProcessorDescriptionUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorDescriptionUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorDescriptionUpdated = ProcessorDescriptionUpdated.__init_from_bytes__(self.processorDescriptionUpdated.to_bytes())
        assert isinstance(createdProcessorDescriptionUpdated, ProcessorDescriptionUpdated)
        assert createdProcessorDescriptionUpdated == self.processorDescriptionUpdated

        with self.assertRaises(TypeError):
            ProcessorDescriptionUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorDescriptionUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorDescriptionUpdated, attributeName, newValue)
            assert getattr(self.processorDescriptionUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorDescriptionUpdated, attributeName, badValue)
            assert getattr(self.processorDescriptionUpdated, attributeName) == newValue

            self.processorDescriptionUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorDescriptionUpdated, attributeName, newValue)
            self.processorDescriptionUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorDescriptionUpdated.check_attributes_conformity() == True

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
            value = getattr(self.processorDescriptionUpdated, attributeName)
            setattr(self.processorDescriptionUpdated, f"_{attributeName}", badValue)
            assert getattr(self.processorDescriptionUpdated, f"check_{attributeName}_conformity")() == False
            assert self.processorDescriptionUpdated.check_attributes_conformity() == False
            assert self.processorDescriptionUpdated.isConform == False
            assert str(self.processorDescriptionUpdated) == NOT_CONFORM_TEXT

            setattr(self.processorDescriptionUpdated, f"_{attributeName}", value)
            assert getattr(self.processorDescriptionUpdated, f"check_{attributeName}_conformity")() == True
            assert self.processorDescriptionUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorDescriptionUpdated.set_target_from_instance(source) == True
        assert self.processorDescriptionUpdated.targetId == 55
        assert self.processorDescriptionUpdated.targetClassUuid == source.uuid
        assert self.processorDescriptionUpdated.targetClassName == source.className
        assert self.processorDescriptionUpdated.targetClassId == 12
        assert self.processorDescriptionUpdated.targetClassCode == 0x120
        assert self.processorDescriptionUpdated.targetComponentName == source.componentName
        assert self.processorDescriptionUpdated.targetComponentType == source.componentType
        assert self.processorDescriptionUpdated.targetSystemId == source.systemId
        assert self.processorDescriptionUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorDescriptionUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorDescriptionUpdated.set_target_from_instance(badSource) == False
        assert self.processorDescriptionUpdated.targetId == 55

        source._componentName = 123
        assert self.processorDescriptionUpdated.set_target_from_instance(source) == False

        self.processorDescriptionUpdated.lock()
        assert self.processorDescriptionUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorDescriptionUpdated.set_target_from_component(source) == True
        assert self.processorDescriptionUpdated.targetId == 55
        assert self.processorDescriptionUpdated.targetClassUuid == source.uuid
        assert self.processorDescriptionUpdated.targetClassName == source.className
        assert self.processorDescriptionUpdated.targetClassId == 12
        assert self.processorDescriptionUpdated.targetClassCode == 0x120
        assert self.processorDescriptionUpdated.targetComponentName == source.componentName
        assert self.processorDescriptionUpdated.targetComponentType == source.componentType
        assert self.processorDescriptionUpdated.targetSystemId == source.systemId
        assert self.processorDescriptionUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorDescriptionUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorDescriptionUpdated.set_target_from_component(badSource) == False
        assert self.processorDescriptionUpdated.targetId == 55

        source._componentName = 123
        assert self.processorDescriptionUpdated.set_target_from_component(source) == False

        self.processorDescriptionUpdated.lock()
        assert self.processorDescriptionUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorDescriptionUpdated.update({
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
        assert self.processorDescriptionUpdated.modifiedKeys == ["tags"]
        assert self.processorDescriptionUpdated.metadataField == "tags"
        assert self.processorDescriptionUpdated.targetProcessorCurrentFrequency == 4200.5
        assert self.processorDescriptionUpdated.targetProcessorUsagePercentage == 95.5
        assert self.processorDescriptionUpdated.targetComponentName == "new component"
        assert self.processorDescriptionUpdated.targetComponentType == "soundCard"
        assert self.processorDescriptionUpdated.targetSystemId == 8
        assert self.processorDescriptionUpdated.targetId == 43
        assert self.processorDescriptionUpdated.targetClassUuid == "new-target-uuid"
        assert self.processorDescriptionUpdated.targetClassName == "NewTarget"
        assert self.processorDescriptionUpdated.targetClassId == 11
        assert self.processorDescriptionUpdated.targetClassCode == 257
        assert self.processorDescriptionUpdated.description == "updated"

        assert self.processorDescriptionUpdated.update({"unknownKey": 1}) == False
        assert self.processorDescriptionUpdated.update("not_a_dict") == False
        assert self.processorDescriptionUpdated.update({"readOnly": True}) == True
        assert self.processorDescriptionUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorDescriptionUpdated.to_dict()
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
        assert data["checksum"] == self.processorDescriptionUpdated.checksum
        assert "checksum" not in self.processorDescriptionUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorDescriptionUpdated(readOnly=False)
        assert target.from_dict(self.processorDescriptionUpdated.to_dict()) == True
        assert target == self.processorDescriptionUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorDescriptionUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorDescriptionUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorDescriptionUpdated)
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
        assert self.processorDescriptionUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorDescriptionUpdated.uuid == "restored-uuid"
        assert self.processorDescriptionUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorDescriptionUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorDescriptionUpdated.checksum
        assert self.processorDescriptionUpdated.restore_identity({}) == False
        assert self.processorDescriptionUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorDescriptionUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorDescriptionUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorDescriptionUpdated.clone()
            assert clone.uuid != self.processorDescriptionUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorDescriptionUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorDescriptionUpdated = self.build_processorDescriptionUpdated(readOnly=True)
        assert lockedProcessorDescriptionUpdated.unlock() == True
        assert lockedProcessorDescriptionUpdated.instanceVersion == 2
        assert lockedProcessorDescriptionUpdated.unlock() == False
        assert lockedProcessorDescriptionUpdated.instanceVersion == 2
