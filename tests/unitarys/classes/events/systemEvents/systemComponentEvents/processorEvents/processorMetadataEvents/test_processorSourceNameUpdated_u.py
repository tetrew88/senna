"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorSourceNameUpdated import *

class Test_processorSourceNameUpdated_u(unittest.TestCase):
    """
        testing class of the ProcessorSourceNameUpdated

            attribute:
                processorSourceNameUpdated: class to test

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

    def build_processorSourceNameUpdated(self, readOnly: bool = False):
        return ProcessorSourceNameUpdated(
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
            eventType="processorSourceNameUpdated",
            event="processor source name updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorSourceNameUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorSourceNameUpdated",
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
            self.processorSourceNameUpdated = self.build_processorSourceNameUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorSourceNameUpdated, ProcessorSourceNameUpdated)
        assert isinstance(self.processorSourceNameUpdated, ProcessorMetadataEvent)
        assert isinstance(self.processorSourceNameUpdated, ProcessorEvent)
        assert isinstance(self.processorSourceNameUpdated, SystemComponentSourceNameUpdated)
        assert isinstance(self.processorSourceNameUpdated, SystemComponentMetadataEvent)
        assert isinstance(self.processorSourceNameUpdated, SystemComponentEvent)
        assert isinstance(self.processorSourceNameUpdated, ClassMetadataEvent)
        assert isinstance(self.processorSourceNameUpdated, ClassEvent)
        assert isinstance(self.processorSourceNameUpdated, Event)
        assert isinstance(self.processorSourceNameUpdated, MainClass)
        assert isinstance(self.processorSourceNameUpdated, Exception)

        assert self.processorSourceNameUpdated.id == 1
        assert self.processorSourceNameUpdated.modifiedKeys == ["description"]
        assert self.processorSourceNameUpdated.metadataField == "description"
        assert self.processorSourceNameUpdated.targetProcessorCurrentFrequency == 3600.0
        assert self.processorSourceNameUpdated.targetProcessorUsagePercentage == 12.5
        assert self.processorSourceNameUpdated.targetComponentName == "test component"
        assert self.processorSourceNameUpdated.targetComponentType == "graphicCard"
        assert self.processorSourceNameUpdated.targetSystemId == 7
        assert self.processorSourceNameUpdated.targetId == 42
        assert self.processorSourceNameUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.processorSourceNameUpdated.targetClassName == "TestTarget"
        assert self.processorSourceNameUpdated.targetClassId == 10
        assert self.processorSourceNameUpdated.targetClassCode == 256
        assert self.processorSourceNameUpdated.eventType == "processorSourceNameUpdated"
        assert self.processorSourceNameUpdated.event == "processor source name updated"
        assert self.processorSourceNameUpdated.classType == "ProcessorSourceNameUpdated"
        assert self.processorSourceNameUpdated.className == "ProcessorSourceNameUpdated"
        assert self.processorSourceNameUpdated.isConform == True

    def test_creation(self):
        defaultProcessorSourceNameUpdated = ProcessorSourceNameUpdated()
        assert defaultProcessorSourceNameUpdated.id == 0
        assert defaultProcessorSourceNameUpdated.readOnly == True
        assert defaultProcessorSourceNameUpdated.modifiedKeys == []
        assert defaultProcessorSourceNameUpdated.metadataField == "sourceName"
        assert defaultProcessorSourceNameUpdated.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorSourceNameUpdated.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorSourceNameUpdated.targetComponentName == ""
        assert defaultProcessorSourceNameUpdated.targetComponentType == ""
        assert defaultProcessorSourceNameUpdated.targetSystemId == 0
        assert defaultProcessorSourceNameUpdated.targetId == 0
        assert defaultProcessorSourceNameUpdated.targetClassUuid == ""
        assert defaultProcessorSourceNameUpdated.targetClassName == ""
        assert defaultProcessorSourceNameUpdated.targetClassId == 0
        assert defaultProcessorSourceNameUpdated.targetClassCode == 0
        assert defaultProcessorSourceNameUpdated.eventType == "processorMetadataEvent"
        assert defaultProcessorSourceNameUpdated.event == "processor source name updated"
        assert defaultProcessorSourceNameUpdated.eventCode == 0
        assert defaultProcessorSourceNameUpdated.eventLevel == 0
        assert defaultProcessorSourceNameUpdated.classType == "ProcessorSourceNameUpdated"
        assert defaultProcessorSourceNameUpdated.className == "ProcessorSourceNameUpdated"
        assert defaultProcessorSourceNameUpdated.isConform == True

        with self.assertRaises(ProcessorSourceNameUpdated):
            raise defaultProcessorSourceNameUpdated
        with self.assertRaises(ProcessorMetadataEvent):
            raise defaultProcessorSourceNameUpdated
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorSourceNameUpdated
        with self.assertRaises(SystemComponentSourceNameUpdated):
            raise defaultProcessorSourceNameUpdated
        with self.assertRaises(SystemComponentMetadataEvent):
            raise defaultProcessorSourceNameUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorSourceNameUpdated
        with self.assertRaises(ClassMetadataEvent):
            raise defaultProcessorSourceNameUpdated
        with self.assertRaises(ClassEvent):
            raise defaultProcessorSourceNameUpdated
        with self.assertRaises(Event):
            raise defaultProcessorSourceNameUpdated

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
                ProcessorSourceNameUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorSourceNameUpdated.to_dict()
        createdProcessorSourceNameUpdated = ProcessorSourceNameUpdated.__init_from_dict__(validDict)
        assert isinstance(createdProcessorSourceNameUpdated, ProcessorSourceNameUpdated)
        assert createdProcessorSourceNameUpdated == self.processorSourceNameUpdated
        assert createdProcessorSourceNameUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorSourceNameUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorSourceNameUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorSourceNameUpdated = ProcessorSourceNameUpdated.__init_from_json__(self.processorSourceNameUpdated.to_json())
        assert isinstance(createdProcessorSourceNameUpdated, ProcessorSourceNameUpdated)
        assert createdProcessorSourceNameUpdated == self.processorSourceNameUpdated

        with self.assertRaises(TypeError):
            ProcessorSourceNameUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorSourceNameUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorSourceNameUpdated = ProcessorSourceNameUpdated.__init_from_bytes__(self.processorSourceNameUpdated.to_bytes())
        assert isinstance(createdProcessorSourceNameUpdated, ProcessorSourceNameUpdated)
        assert createdProcessorSourceNameUpdated == self.processorSourceNameUpdated

        with self.assertRaises(TypeError):
            ProcessorSourceNameUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorSourceNameUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorSourceNameUpdated, attributeName, newValue)
            assert getattr(self.processorSourceNameUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorSourceNameUpdated, attributeName, badValue)
            assert getattr(self.processorSourceNameUpdated, attributeName) == newValue

            self.processorSourceNameUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorSourceNameUpdated, attributeName, newValue)
            self.processorSourceNameUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorSourceNameUpdated.check_attributes_conformity() == True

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
            value = getattr(self.processorSourceNameUpdated, attributeName)
            setattr(self.processorSourceNameUpdated, f"_{attributeName}", badValue)
            assert getattr(self.processorSourceNameUpdated, f"check_{attributeName}_conformity")() == False
            assert self.processorSourceNameUpdated.check_attributes_conformity() == False
            assert self.processorSourceNameUpdated.isConform == False
            assert str(self.processorSourceNameUpdated) == NOT_CONFORM_TEXT

            setattr(self.processorSourceNameUpdated, f"_{attributeName}", value)
            assert getattr(self.processorSourceNameUpdated, f"check_{attributeName}_conformity")() == True
            assert self.processorSourceNameUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorSourceNameUpdated.set_target_from_instance(source) == True
        assert self.processorSourceNameUpdated.targetId == 55
        assert self.processorSourceNameUpdated.targetClassUuid == source.uuid
        assert self.processorSourceNameUpdated.targetClassName == source.className
        assert self.processorSourceNameUpdated.targetClassId == 12
        assert self.processorSourceNameUpdated.targetClassCode == 0x120
        assert self.processorSourceNameUpdated.targetComponentName == source.componentName
        assert self.processorSourceNameUpdated.targetComponentType == source.componentType
        assert self.processorSourceNameUpdated.targetSystemId == source.systemId
        assert self.processorSourceNameUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSourceNameUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorSourceNameUpdated.set_target_from_instance(badSource) == False
        assert self.processorSourceNameUpdated.targetId == 55

        source._componentName = 123
        assert self.processorSourceNameUpdated.set_target_from_instance(source) == False

        self.processorSourceNameUpdated.lock()
        assert self.processorSourceNameUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorSourceNameUpdated.set_target_from_component(source) == True
        assert self.processorSourceNameUpdated.targetId == 55
        assert self.processorSourceNameUpdated.targetClassUuid == source.uuid
        assert self.processorSourceNameUpdated.targetClassName == source.className
        assert self.processorSourceNameUpdated.targetClassId == 12
        assert self.processorSourceNameUpdated.targetClassCode == 0x120
        assert self.processorSourceNameUpdated.targetComponentName == source.componentName
        assert self.processorSourceNameUpdated.targetComponentType == source.componentType
        assert self.processorSourceNameUpdated.targetSystemId == source.systemId
        assert self.processorSourceNameUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorSourceNameUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorSourceNameUpdated.set_target_from_component(badSource) == False
        assert self.processorSourceNameUpdated.targetId == 55

        source._componentName = 123
        assert self.processorSourceNameUpdated.set_target_from_component(source) == False

        self.processorSourceNameUpdated.lock()
        assert self.processorSourceNameUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorSourceNameUpdated.update({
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
        assert self.processorSourceNameUpdated.modifiedKeys == ["tags"]
        assert self.processorSourceNameUpdated.metadataField == "tags"
        assert self.processorSourceNameUpdated.targetProcessorCurrentFrequency == 4200.5
        assert self.processorSourceNameUpdated.targetProcessorUsagePercentage == 95.5
        assert self.processorSourceNameUpdated.targetComponentName == "new component"
        assert self.processorSourceNameUpdated.targetComponentType == "soundCard"
        assert self.processorSourceNameUpdated.targetSystemId == 8
        assert self.processorSourceNameUpdated.targetId == 43
        assert self.processorSourceNameUpdated.targetClassUuid == "new-target-uuid"
        assert self.processorSourceNameUpdated.targetClassName == "NewTarget"
        assert self.processorSourceNameUpdated.targetClassId == 11
        assert self.processorSourceNameUpdated.targetClassCode == 257
        assert self.processorSourceNameUpdated.description == "updated"

        assert self.processorSourceNameUpdated.update({"unknownKey": 1}) == False
        assert self.processorSourceNameUpdated.update("not_a_dict") == False
        assert self.processorSourceNameUpdated.update({"readOnly": True}) == True
        assert self.processorSourceNameUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorSourceNameUpdated.to_dict()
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
        assert data["checksum"] == self.processorSourceNameUpdated.checksum
        assert "checksum" not in self.processorSourceNameUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorSourceNameUpdated(readOnly=False)
        assert target.from_dict(self.processorSourceNameUpdated.to_dict()) == True
        assert target == self.processorSourceNameUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorSourceNameUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorSourceNameUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorSourceNameUpdated)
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
        assert self.processorSourceNameUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorSourceNameUpdated.uuid == "restored-uuid"
        assert self.processorSourceNameUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorSourceNameUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorSourceNameUpdated.checksum
        assert self.processorSourceNameUpdated.restore_identity({}) == False
        assert self.processorSourceNameUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorSourceNameUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorSourceNameUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorSourceNameUpdated.clone()
            assert clone.uuid != self.processorSourceNameUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorSourceNameUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorSourceNameUpdated = self.build_processorSourceNameUpdated(readOnly=True)
        assert lockedProcessorSourceNameUpdated.unlock() == True
        assert lockedProcessorSourceNameUpdated.instanceVersion == 2
        assert lockedProcessorSourceNameUpdated.unlock() == False
        assert lockedProcessorSourceNameUpdated.instanceVersion == 2
