"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagsUpdated import *

class Test_processorTagsUpdated_u(unittest.TestCase):
    """
        testing class of the ProcessorTagsUpdated

            attribute:
                processorTagsUpdated: class to test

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

    def build_processorTagsUpdated(self, readOnly: bool = False):
        return ProcessorTagsUpdated(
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
            eventType="processorTagsUpdated",
            event="processor tags updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTagsUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTagsUpdated",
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
            self.processorTagsUpdated = self.build_processorTagsUpdated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorTagsUpdated, ProcessorTagsUpdated)
        assert isinstance(self.processorTagsUpdated, ProcessorTagsEvent)
        assert isinstance(self.processorTagsUpdated, ProcessorEvent)
        assert isinstance(self.processorTagsUpdated, SystemComponentTagsUpdated)
        assert isinstance(self.processorTagsUpdated, SystemComponentTagsEvent)
        assert isinstance(self.processorTagsUpdated, SystemComponentEvent)
        assert isinstance(self.processorTagsUpdated, ClassTagsEvent)
        assert isinstance(self.processorTagsUpdated, ClassEvent)
        assert isinstance(self.processorTagsUpdated, Event)
        assert isinstance(self.processorTagsUpdated, MainClass)
        assert isinstance(self.processorTagsUpdated, Exception)

        assert self.processorTagsUpdated.id == 1
        assert self.processorTagsUpdated.targetTag == "office"
        assert self.processorTagsUpdated.tagAction == "added"
        assert self.processorTagsUpdated.targetProcessorCurrentFrequency == 3600.0
        assert self.processorTagsUpdated.targetProcessorUsagePercentage == 12.5
        assert self.processorTagsUpdated.targetComponentName == "test component"
        assert self.processorTagsUpdated.targetComponentType == "graphicCard"
        assert self.processorTagsUpdated.targetSystemId == 7
        assert self.processorTagsUpdated.targetId == 42
        assert self.processorTagsUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.processorTagsUpdated.targetClassName == "TestTarget"
        assert self.processorTagsUpdated.targetClassId == 10
        assert self.processorTagsUpdated.targetClassCode == 256
        assert self.processorTagsUpdated.eventType == "processorTagsUpdated"
        assert self.processorTagsUpdated.event == "processor tags updated"
        assert self.processorTagsUpdated.classType == "ProcessorTagsUpdated"
        assert self.processorTagsUpdated.className == "ProcessorTagsUpdated"
        assert self.processorTagsUpdated.isConform == True

    def test_creation(self):
        defaultProcessorTagsUpdated = ProcessorTagsUpdated()
        assert defaultProcessorTagsUpdated.id == 0
        assert defaultProcessorTagsUpdated.readOnly == True
        assert defaultProcessorTagsUpdated.targetTag == ""
        assert defaultProcessorTagsUpdated.tagAction == "updated"
        assert defaultProcessorTagsUpdated.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorTagsUpdated.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorTagsUpdated.targetComponentName == ""
        assert defaultProcessorTagsUpdated.targetComponentType == ""
        assert defaultProcessorTagsUpdated.targetSystemId == 0
        assert defaultProcessorTagsUpdated.targetId == 0
        assert defaultProcessorTagsUpdated.targetClassUuid == ""
        assert defaultProcessorTagsUpdated.targetClassName == ""
        assert defaultProcessorTagsUpdated.targetClassId == 0
        assert defaultProcessorTagsUpdated.targetClassCode == 0
        assert defaultProcessorTagsUpdated.eventType == "processorTagsEvent"
        assert defaultProcessorTagsUpdated.event == "processor tags updated"
        assert defaultProcessorTagsUpdated.eventCode == 0
        assert defaultProcessorTagsUpdated.eventLevel == 0
        assert defaultProcessorTagsUpdated.classType == "ProcessorTagsUpdated"
        assert defaultProcessorTagsUpdated.className == "ProcessorTagsUpdated"
        assert defaultProcessorTagsUpdated.isConform == True

        with self.assertRaises(ProcessorTagsUpdated):
            raise defaultProcessorTagsUpdated
        with self.assertRaises(ProcessorTagsEvent):
            raise defaultProcessorTagsUpdated
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorTagsUpdated
        with self.assertRaises(SystemComponentTagsUpdated):
            raise defaultProcessorTagsUpdated
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultProcessorTagsUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorTagsUpdated
        with self.assertRaises(ClassTagsEvent):
            raise defaultProcessorTagsUpdated
        with self.assertRaises(ClassEvent):
            raise defaultProcessorTagsUpdated
        with self.assertRaises(Event):
            raise defaultProcessorTagsUpdated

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
                ProcessorTagsUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorTagsUpdated.to_dict()
        createdProcessorTagsUpdated = ProcessorTagsUpdated.__init_from_dict__(validDict)
        assert isinstance(createdProcessorTagsUpdated, ProcessorTagsUpdated)
        assert createdProcessorTagsUpdated == self.processorTagsUpdated
        assert createdProcessorTagsUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorTagsUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorTagsUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorTagsUpdated = ProcessorTagsUpdated.__init_from_json__(self.processorTagsUpdated.to_json())
        assert isinstance(createdProcessorTagsUpdated, ProcessorTagsUpdated)
        assert createdProcessorTagsUpdated == self.processorTagsUpdated

        with self.assertRaises(TypeError):
            ProcessorTagsUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorTagsUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorTagsUpdated = ProcessorTagsUpdated.__init_from_bytes__(self.processorTagsUpdated.to_bytes())
        assert isinstance(createdProcessorTagsUpdated, ProcessorTagsUpdated)
        assert createdProcessorTagsUpdated == self.processorTagsUpdated

        with self.assertRaises(TypeError):
            ProcessorTagsUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorTagsUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorTagsUpdated, attributeName, newValue)
            assert getattr(self.processorTagsUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorTagsUpdated, attributeName, badValue)
            assert getattr(self.processorTagsUpdated, attributeName) == newValue

            self.processorTagsUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorTagsUpdated, attributeName, newValue)
            self.processorTagsUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorTagsUpdated.check_attributes_conformity() == True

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
            value = getattr(self.processorTagsUpdated, attributeName)
            setattr(self.processorTagsUpdated, f"_{attributeName}", badValue)
            assert getattr(self.processorTagsUpdated, f"check_{attributeName}_conformity")() == False
            assert self.processorTagsUpdated.check_attributes_conformity() == False
            assert self.processorTagsUpdated.isConform == False
            assert str(self.processorTagsUpdated) == NOT_CONFORM_TEXT

            setattr(self.processorTagsUpdated, f"_{attributeName}", value)
            assert getattr(self.processorTagsUpdated, f"check_{attributeName}_conformity")() == True
            assert self.processorTagsUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorTagsUpdated.set_target_from_instance(source) == True
        assert self.processorTagsUpdated.targetId == 55
        assert self.processorTagsUpdated.targetClassUuid == source.uuid
        assert self.processorTagsUpdated.targetClassName == source.className
        assert self.processorTagsUpdated.targetClassId == 12
        assert self.processorTagsUpdated.targetClassCode == 0x120
        assert self.processorTagsUpdated.targetComponentName == source.componentName
        assert self.processorTagsUpdated.targetComponentType == source.componentType
        assert self.processorTagsUpdated.targetSystemId == source.systemId
        assert self.processorTagsUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagsUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTagsUpdated.set_target_from_instance(badSource) == False
        assert self.processorTagsUpdated.targetId == 55

        source._componentName = 123
        assert self.processorTagsUpdated.set_target_from_instance(source) == False

        self.processorTagsUpdated.lock()
        assert self.processorTagsUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorTagsUpdated.set_target_from_component(source) == True
        assert self.processorTagsUpdated.targetId == 55
        assert self.processorTagsUpdated.targetClassUuid == source.uuid
        assert self.processorTagsUpdated.targetClassName == source.className
        assert self.processorTagsUpdated.targetClassId == 12
        assert self.processorTagsUpdated.targetClassCode == 0x120
        assert self.processorTagsUpdated.targetComponentName == source.componentName
        assert self.processorTagsUpdated.targetComponentType == source.componentType
        assert self.processorTagsUpdated.targetSystemId == source.systemId
        assert self.processorTagsUpdated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagsUpdated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTagsUpdated.set_target_from_component(badSource) == False
        assert self.processorTagsUpdated.targetId == 55

        source._componentName = 123
        assert self.processorTagsUpdated.set_target_from_component(source) == False

        self.processorTagsUpdated.lock()
        assert self.processorTagsUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorTagsUpdated.update({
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
        assert self.processorTagsUpdated.targetTag == "home"
        assert self.processorTagsUpdated.tagAction == "removed"
        assert self.processorTagsUpdated.targetProcessorCurrentFrequency == 4200.5
        assert self.processorTagsUpdated.targetProcessorUsagePercentage == 95.5
        assert self.processorTagsUpdated.targetComponentName == "new component"
        assert self.processorTagsUpdated.targetComponentType == "soundCard"
        assert self.processorTagsUpdated.targetSystemId == 8
        assert self.processorTagsUpdated.targetId == 43
        assert self.processorTagsUpdated.targetClassUuid == "new-target-uuid"
        assert self.processorTagsUpdated.targetClassName == "NewTarget"
        assert self.processorTagsUpdated.targetClassId == 11
        assert self.processorTagsUpdated.targetClassCode == 257
        assert self.processorTagsUpdated.description == "updated"

        assert self.processorTagsUpdated.update({"unknownKey": 1}) == False
        assert self.processorTagsUpdated.update("not_a_dict") == False
        assert self.processorTagsUpdated.update({"readOnly": True}) == True
        assert self.processorTagsUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorTagsUpdated.to_dict()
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
        assert data["checksum"] == self.processorTagsUpdated.checksum
        assert "checksum" not in self.processorTagsUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorTagsUpdated(readOnly=False)
        assert target.from_dict(self.processorTagsUpdated.to_dict()) == True
        assert target == self.processorTagsUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorTagsUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorTagsUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorTagsUpdated)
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
        assert self.processorTagsUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorTagsUpdated.uuid == "restored-uuid"
        assert self.processorTagsUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorTagsUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorTagsUpdated.checksum
        assert self.processorTagsUpdated.restore_identity({}) == False
        assert self.processorTagsUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorTagsUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorTagsUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorTagsUpdated.clone()
            assert clone.uuid != self.processorTagsUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorTagsUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorTagsUpdated = self.build_processorTagsUpdated(readOnly=True)
        assert lockedProcessorTagsUpdated.unlock() == True
        assert lockedProcessorTagsUpdated.instanceVersion == 2
        assert lockedProcessorTagsUpdated.unlock() == False
        assert lockedProcessorTagsUpdated.instanceVersion == 2
