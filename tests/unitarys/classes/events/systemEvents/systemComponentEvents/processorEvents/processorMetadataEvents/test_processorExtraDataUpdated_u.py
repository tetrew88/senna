"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorExtraDataUpdated import *

class Test_processorExtraDataUpdated_u(unittest.TestCase):
    """
        testing class of the ProcessorExtraDataUpdated

            attribute:
                processorExtraDataUpdated: class to test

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

    def build_processorExtraDataUpdated(self, readOnly: bool = False):
        return ProcessorExtraDataUpdated(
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
            eventType="processorExtraDataUpdated",
            event="processor extra data updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorExtraDataUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorExtraDataUpdated",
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
            self.processorExtraDataUpdated = self.build_processorExtraDataUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorExtraDataUpdated, ProcessorExtraDataUpdated)
        assert isinstance(self.processorExtraDataUpdated, ProcessorMetadataEvent)
        assert isinstance(self.processorExtraDataUpdated, ProcessorEvent)
        assert isinstance(self.processorExtraDataUpdated, SystemComponentExtraDataUpdated)
        assert isinstance(self.processorExtraDataUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.processorExtraDataUpdated, SystemComponentEvent)
        assert isinstance(self.processorExtraDataUpdated, ClassMetadataEvent)
        assert isinstance(self.processorExtraDataUpdated, ClassEvent)
        assert isinstance(self.processorExtraDataUpdated, Event)
        assert isinstance(self.processorExtraDataUpdated, MainClass)
        assert isinstance(self.processorExtraDataUpdated, Exception)

        assert self.processorExtraDataUpdated.id == 1
        assert self.processorExtraDataUpdated.modifiedKeys == ["description"]
        assert self.processorExtraDataUpdated.metadataField == "description"
        assert self.processorExtraDataUpdated.targetProcessorCurrentFrequency == 3600.0
        assert self.processorExtraDataUpdated.targetProcessorUsagePercentage == 12.5
        assert self.processorExtraDataUpdated.targetComponentName == "test component"
        assert self.processorExtraDataUpdated.targetComponentType == "graphicCard"
        assert self.processorExtraDataUpdated.targetSystemId == 7
        assert self.processorExtraDataUpdated.targetId == 42
        assert self.processorExtraDataUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.processorExtraDataUpdated.targetClassName == "TestTarget"
        assert self.processorExtraDataUpdated.targetClassId == 10
        assert self.processorExtraDataUpdated.targetClassCode == 256
        assert self.processorExtraDataUpdated.eventType == "processorExtraDataUpdated"
        assert self.processorExtraDataUpdated.event == "processor extra data updated"
        assert self.processorExtraDataUpdated.classType == "ProcessorExtraDataUpdated"
        assert self.processorExtraDataUpdated.className == "ProcessorExtraDataUpdated"
        assert self.processorExtraDataUpdated.isConform == True

    def test_creation(self):
        defaultProcessorExtraDataUpdated = ProcessorExtraDataUpdated()
        assert defaultProcessorExtraDataUpdated.id == 0
        assert defaultProcessorExtraDataUpdated.readOnly == True
        assert defaultProcessorExtraDataUpdated.modifiedKeys == []
        assert defaultProcessorExtraDataUpdated.metadataField == "extraData"
        assert defaultProcessorExtraDataUpdated.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorExtraDataUpdated.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorExtraDataUpdated.targetComponentName == ""
        assert defaultProcessorExtraDataUpdated.targetComponentType == ""
        assert defaultProcessorExtraDataUpdated.targetSystemId == 0
        assert defaultProcessorExtraDataUpdated.targetId == 0
        assert defaultProcessorExtraDataUpdated.targetClassUuid == ""
        assert defaultProcessorExtraDataUpdated.targetClassName == ""
        assert defaultProcessorExtraDataUpdated.targetClassId == 0
        assert defaultProcessorExtraDataUpdated.targetClassCode == 0
        assert defaultProcessorExtraDataUpdated.eventType == "processorMetadataEvent"
        assert defaultProcessorExtraDataUpdated.event == "processor extra data updated"
        assert defaultProcessorExtraDataUpdated.eventCode == 0
        assert defaultProcessorExtraDataUpdated.eventLevel == 0
        assert defaultProcessorExtraDataUpdated.classType == "ProcessorExtraDataUpdated"
        assert defaultProcessorExtraDataUpdated.className == "ProcessorExtraDataUpdated"
        assert defaultProcessorExtraDataUpdated.isConform == True

        with self.assertRaises(ProcessorExtraDataUpdated):
            raise defaultProcessorExtraDataUpdated
        with self.assertRaises(ProcessorMetadataEvent):
            raise defaultProcessorExtraDataUpdated
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorExtraDataUpdated
        with self.assertRaises(SystemComponentExtraDataUpdated):
            raise defaultProcessorExtraDataUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultProcessorExtraDataUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorExtraDataUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultProcessorExtraDataUpdated
        with self.assertRaises(ClassEvent):
            raise defaultProcessorExtraDataUpdated
        with self.assertRaises(Event):
            raise defaultProcessorExtraDataUpdated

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
                ProcessorExtraDataUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorExtraDataUpdated.to_dict()
        createdProcessorExtraDataUpdated = ProcessorExtraDataUpdated.__init_from_dict__(validDict)
        assert isinstance(createdProcessorExtraDataUpdated, ProcessorExtraDataUpdated)
        assert createdProcessorExtraDataUpdated == self.processorExtraDataUpdated
        assert createdProcessorExtraDataUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorExtraDataUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorExtraDataUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorExtraDataUpdated = ProcessorExtraDataUpdated.__init_from_json__(self.processorExtraDataUpdated.to_json())
        assert isinstance(createdProcessorExtraDataUpdated, ProcessorExtraDataUpdated)
        assert createdProcessorExtraDataUpdated == self.processorExtraDataUpdated

        with self.assertRaises(TypeError):
            ProcessorExtraDataUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorExtraDataUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorExtraDataUpdated = ProcessorExtraDataUpdated.__init_from_bytes__(self.processorExtraDataUpdated.to_bytes())
        assert isinstance(createdProcessorExtraDataUpdated, ProcessorExtraDataUpdated)
        assert createdProcessorExtraDataUpdated == self.processorExtraDataUpdated

        with self.assertRaises(TypeError):
            ProcessorExtraDataUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorExtraDataUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorExtraDataUpdated, attributeName, newValue)
            assert getattr(self.processorExtraDataUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorExtraDataUpdated, attributeName, badValue)
            assert getattr(self.processorExtraDataUpdated, attributeName) == newValue

            self.processorExtraDataUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorExtraDataUpdated, attributeName, newValue)
            self.processorExtraDataUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorExtraDataUpdated.check_attributes_conformity() == True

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
            value = getattr(self.processorExtraDataUpdated, attributeName)
            setattr(self.processorExtraDataUpdated, f"_{attributeName}", badValue)
            assert getattr(self.processorExtraDataUpdated, f"check_{attributeName}_conformity")() == False
            assert self.processorExtraDataUpdated.check_attributes_conformity() == False
            assert self.processorExtraDataUpdated.isConform == False
            assert str(self.processorExtraDataUpdated) == NOT_CONFORM_TEXT

            setattr(self.processorExtraDataUpdated, f"_{attributeName}", value)
            assert getattr(self.processorExtraDataUpdated, f"check_{attributeName}_conformity")() == True
            assert self.processorExtraDataUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorExtraDataUpdated.set_target_from_instance(source) == True
        assert self.processorExtraDataUpdated.targetId == 55
        assert self.processorExtraDataUpdated.targetClassUuid == source.uuid
        assert self.processorExtraDataUpdated.targetClassName == source.className
        assert self.processorExtraDataUpdated.targetClassId == 12
        assert self.processorExtraDataUpdated.targetClassCode == 0x120
        assert self.processorExtraDataUpdated.targetComponentName == source.componentName
        assert self.processorExtraDataUpdated.targetComponentType == source.componentType
        assert self.processorExtraDataUpdated.targetSystemId == source.systemId
        assert self.processorExtraDataUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorExtraDataUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorExtraDataUpdated.set_target_from_instance(badSource) == False
        assert self.processorExtraDataUpdated.targetId == 55

        source._componentName = 123
        assert self.processorExtraDataUpdated.set_target_from_instance(source) == False

        self.processorExtraDataUpdated.lock()
        assert self.processorExtraDataUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorExtraDataUpdated.set_target_from_component(source) == True
        assert self.processorExtraDataUpdated.targetId == 55
        assert self.processorExtraDataUpdated.targetClassUuid == source.uuid
        assert self.processorExtraDataUpdated.targetClassName == source.className
        assert self.processorExtraDataUpdated.targetClassId == 12
        assert self.processorExtraDataUpdated.targetClassCode == 0x120
        assert self.processorExtraDataUpdated.targetComponentName == source.componentName
        assert self.processorExtraDataUpdated.targetComponentType == source.componentType
        assert self.processorExtraDataUpdated.targetSystemId == source.systemId
        assert self.processorExtraDataUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorExtraDataUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorExtraDataUpdated.set_target_from_component(badSource) == False
        assert self.processorExtraDataUpdated.targetId == 55

        source._componentName = 123
        assert self.processorExtraDataUpdated.set_target_from_component(source) == False

        self.processorExtraDataUpdated.lock()
        assert self.processorExtraDataUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorExtraDataUpdated.update({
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
        assert self.processorExtraDataUpdated.modifiedKeys == ["tags"]
        assert self.processorExtraDataUpdated.metadataField == "tags"
        assert self.processorExtraDataUpdated.targetProcessorCurrentFrequency == 4200.5
        assert self.processorExtraDataUpdated.targetProcessorUsagePercentage == 95.5
        assert self.processorExtraDataUpdated.targetComponentName == "new component"
        assert self.processorExtraDataUpdated.targetComponentType == "soundCard"
        assert self.processorExtraDataUpdated.targetSystemId == 8
        assert self.processorExtraDataUpdated.targetId == 43
        assert self.processorExtraDataUpdated.targetClassUuid == "new-target-uuid"
        assert self.processorExtraDataUpdated.targetClassName == "NewTarget"
        assert self.processorExtraDataUpdated.targetClassId == 11
        assert self.processorExtraDataUpdated.targetClassCode == 257
        assert self.processorExtraDataUpdated.description == "updated"

        assert self.processorExtraDataUpdated.update({"unknownKey": 1}) == False
        assert self.processorExtraDataUpdated.update("not_a_dict") == False
        assert self.processorExtraDataUpdated.update({"readOnly": True}) == True
        assert self.processorExtraDataUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorExtraDataUpdated.to_dict()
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
        assert data["checksum"] == self.processorExtraDataUpdated.checksum
        assert "checksum" not in self.processorExtraDataUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorExtraDataUpdated(readOnly=False)
        assert target.from_dict(self.processorExtraDataUpdated.to_dict()) == True
        assert target == self.processorExtraDataUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorExtraDataUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorExtraDataUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorExtraDataUpdated)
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
        assert self.processorExtraDataUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorExtraDataUpdated.uuid == "restored-uuid"
        assert self.processorExtraDataUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorExtraDataUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorExtraDataUpdated.checksum
        assert self.processorExtraDataUpdated.restore_identity({}) == False
        assert self.processorExtraDataUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorExtraDataUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorExtraDataUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorExtraDataUpdated.clone()
            assert clone.uuid != self.processorExtraDataUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorExtraDataUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorExtraDataUpdated = self.build_processorExtraDataUpdated(readOnly=True)
        assert lockedProcessorExtraDataUpdated.unlock() == True
        assert lockedProcessorExtraDataUpdated.instanceVersion == 2
        assert lockedProcessorExtraDataUpdated.unlock() == False
        assert lockedProcessorExtraDataUpdated.instanceVersion == 2
