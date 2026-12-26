"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagAdded import *

class Test_processorTagAdded_u(unittest.TestCase):
    """
        testing class of the ProcessorTagAdded

            attribute:
                processorTagAdded: class to test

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

    def build_processorTagAdded(self, readOnly: bool = False):
        return ProcessorTagAdded(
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
            eventType="processorTagAdded",
            event="processor tag added",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTagAdded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTagAdded",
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
            self.processorTagAdded = self.build_processorTagAdded()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorTagAdded, ProcessorTagAdded)
        assert isinstance(self.processorTagAdded, ProcessorTagsEvent)
        assert isinstance(self.processorTagAdded, ProcessorEvent)
        assert isinstance(self.processorTagAdded, SystemComponentTagAdded)
        assert isinstance(self.processorTagAdded, SystemComponentTagsEvent)
        assert isinstance(self.processorTagAdded, SystemComponentEvent)
        assert isinstance(self.processorTagAdded, ClassTagsEvent)
        assert isinstance(self.processorTagAdded, ClassEvent)
        assert isinstance(self.processorTagAdded, Event)
        assert isinstance(self.processorTagAdded, MainClass)
        assert isinstance(self.processorTagAdded, Exception)

        assert self.processorTagAdded.id == 1
        assert self.processorTagAdded.targetTag == "office"
        assert self.processorTagAdded.tagAction == "added"
        assert self.processorTagAdded.targetProcessorCurrentFrequency == 3600.0
        assert self.processorTagAdded.targetProcessorUsagePercentage == 12.5
        assert self.processorTagAdded.targetComponentName == "test component"
        assert self.processorTagAdded.targetComponentType == "graphicCard"
        assert self.processorTagAdded.targetSystemId == 7
        assert self.processorTagAdded.targetId == 42
        assert self.processorTagAdded.targetClassUuid == "test-target-uuid-1234"
        assert self.processorTagAdded.targetClassName == "TestTarget"
        assert self.processorTagAdded.targetClassId == 10
        assert self.processorTagAdded.targetClassCode == 256
        assert self.processorTagAdded.eventType == "processorTagAdded"
        assert self.processorTagAdded.event == "processor tag added"
        assert self.processorTagAdded.classType == "ProcessorTagAdded"
        assert self.processorTagAdded.className == "ProcessorTagAdded"
        assert self.processorTagAdded.isConform == True

    def test_creation(self):
        defaultProcessorTagAdded = ProcessorTagAdded()
        assert defaultProcessorTagAdded.id == 0
        assert defaultProcessorTagAdded.readOnly == True
        assert defaultProcessorTagAdded.targetTag == ""
        assert defaultProcessorTagAdded.tagAction == "added"
        assert defaultProcessorTagAdded.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorTagAdded.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorTagAdded.targetComponentName == ""
        assert defaultProcessorTagAdded.targetComponentType == ""
        assert defaultProcessorTagAdded.targetSystemId == 0
        assert defaultProcessorTagAdded.targetId == 0
        assert defaultProcessorTagAdded.targetClassUuid == ""
        assert defaultProcessorTagAdded.targetClassName == ""
        assert defaultProcessorTagAdded.targetClassId == 0
        assert defaultProcessorTagAdded.targetClassCode == 0
        assert defaultProcessorTagAdded.eventType == "processorTagsEvent"
        assert defaultProcessorTagAdded.event == "processor tag added"
        assert defaultProcessorTagAdded.eventCode == 0
        assert defaultProcessorTagAdded.eventLevel == 0
        assert defaultProcessorTagAdded.classType == "ProcessorTagAdded"
        assert defaultProcessorTagAdded.className == "ProcessorTagAdded"
        assert defaultProcessorTagAdded.isConform == True

        with self.assertRaises(ProcessorTagAdded):
            raise defaultProcessorTagAdded
        with self.assertRaises(ProcessorTagsEvent):
            raise defaultProcessorTagAdded
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorTagAdded
        with self.assertRaises(SystemComponentTagAdded):
            raise defaultProcessorTagAdded
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultProcessorTagAdded
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorTagAdded
        with self.assertRaises(ClassTagsEvent):
            raise defaultProcessorTagAdded
        with self.assertRaises(ClassEvent):
            raise defaultProcessorTagAdded
        with self.assertRaises(Event):
            raise defaultProcessorTagAdded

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
                ProcessorTagAdded(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorTagAdded.to_dict()
        createdProcessorTagAdded = ProcessorTagAdded.__init_from_dict__(validDict)
        assert isinstance(createdProcessorTagAdded, ProcessorTagAdded)
        assert createdProcessorTagAdded == self.processorTagAdded
        assert createdProcessorTagAdded.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorTagAdded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorTagAdded.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorTagAdded = ProcessorTagAdded.__init_from_json__(self.processorTagAdded.to_json())
        assert isinstance(createdProcessorTagAdded, ProcessorTagAdded)
        assert createdProcessorTagAdded == self.processorTagAdded

        with self.assertRaises(TypeError):
            ProcessorTagAdded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorTagAdded.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorTagAdded = ProcessorTagAdded.__init_from_bytes__(self.processorTagAdded.to_bytes())
        assert isinstance(createdProcessorTagAdded, ProcessorTagAdded)
        assert createdProcessorTagAdded == self.processorTagAdded

        with self.assertRaises(TypeError):
            ProcessorTagAdded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorTagAdded.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorTagAdded, attributeName, newValue)
            assert getattr(self.processorTagAdded, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorTagAdded, attributeName, badValue)
            assert getattr(self.processorTagAdded, attributeName) == newValue

            self.processorTagAdded.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorTagAdded, attributeName, newValue)
            self.processorTagAdded.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorTagAdded.check_attributes_conformity() == True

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
            value = getattr(self.processorTagAdded, attributeName)
            setattr(self.processorTagAdded, f"_{attributeName}", badValue)
            assert getattr(self.processorTagAdded, f"check_{attributeName}_conformity")() == False
            assert self.processorTagAdded.check_attributes_conformity() == False
            assert self.processorTagAdded.isConform == False
            assert str(self.processorTagAdded) == NOT_CONFORM_TEXT

            setattr(self.processorTagAdded, f"_{attributeName}", value)
            assert getattr(self.processorTagAdded, f"check_{attributeName}_conformity")() == True
            assert self.processorTagAdded.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorTagAdded.set_target_from_instance(source) == True
        assert self.processorTagAdded.targetId == 55
        assert self.processorTagAdded.targetClassUuid == source.uuid
        assert self.processorTagAdded.targetClassName == source.className
        assert self.processorTagAdded.targetClassId == 12
        assert self.processorTagAdded.targetClassCode == 0x120
        assert self.processorTagAdded.targetComponentName == source.componentName
        assert self.processorTagAdded.targetComponentType == source.componentType
        assert self.processorTagAdded.targetSystemId == source.systemId
        assert self.processorTagAdded.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagAdded.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTagAdded.set_target_from_instance(badSource) == False
        assert self.processorTagAdded.targetId == 55

        source._componentName = 123
        assert self.processorTagAdded.set_target_from_instance(source) == False

        self.processorTagAdded.lock()
        assert self.processorTagAdded.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorTagAdded.set_target_from_component(source) == True
        assert self.processorTagAdded.targetId == 55
        assert self.processorTagAdded.targetClassUuid == source.uuid
        assert self.processorTagAdded.targetClassName == source.className
        assert self.processorTagAdded.targetClassId == 12
        assert self.processorTagAdded.targetClassCode == 0x120
        assert self.processorTagAdded.targetComponentName == source.componentName
        assert self.processorTagAdded.targetComponentType == source.componentType
        assert self.processorTagAdded.targetSystemId == source.systemId
        assert self.processorTagAdded.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagAdded.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTagAdded.set_target_from_component(badSource) == False
        assert self.processorTagAdded.targetId == 55

        source._componentName = 123
        assert self.processorTagAdded.set_target_from_component(source) == False

        self.processorTagAdded.lock()
        assert self.processorTagAdded.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorTagAdded.update({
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
        assert self.processorTagAdded.targetTag == "home"
        assert self.processorTagAdded.tagAction == "removed"
        assert self.processorTagAdded.targetProcessorCurrentFrequency == 4200.5
        assert self.processorTagAdded.targetProcessorUsagePercentage == 95.5
        assert self.processorTagAdded.targetComponentName == "new component"
        assert self.processorTagAdded.targetComponentType == "soundCard"
        assert self.processorTagAdded.targetSystemId == 8
        assert self.processorTagAdded.targetId == 43
        assert self.processorTagAdded.targetClassUuid == "new-target-uuid"
        assert self.processorTagAdded.targetClassName == "NewTarget"
        assert self.processorTagAdded.targetClassId == 11
        assert self.processorTagAdded.targetClassCode == 257
        assert self.processorTagAdded.description == "updated"

        assert self.processorTagAdded.update({"unknownKey": 1}) == False
        assert self.processorTagAdded.update("not_a_dict") == False
        assert self.processorTagAdded.update({"readOnly": True}) == True
        assert self.processorTagAdded.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorTagAdded.to_dict()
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
        assert data["checksum"] == self.processorTagAdded.checksum
        assert "checksum" not in self.processorTagAdded.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorTagAdded(readOnly=False)
        assert target.from_dict(self.processorTagAdded.to_dict()) == True
        assert target == self.processorTagAdded

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorTagAdded.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorTagAdded.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorTagAdded)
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
        assert self.processorTagAdded.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorTagAdded.uuid == "restored-uuid"
        assert self.processorTagAdded.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorTagAdded.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorTagAdded.checksum
        assert self.processorTagAdded.restore_identity({}) == False
        assert self.processorTagAdded.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorTagAdded.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorTagAdded.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorTagAdded.clone()
            assert clone.uuid != self.processorTagAdded.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorTagAdded.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorTagAdded = self.build_processorTagAdded(readOnly=True)
        assert lockedProcessorTagAdded.unlock() == True
        assert lockedProcessorTagAdded.instanceVersion == 2
        assert lockedProcessorTagAdded.unlock() == False
        assert lockedProcessorTagAdded.instanceVersion == 2
