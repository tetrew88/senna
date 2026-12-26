"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorTagsEvents.processorTagRemoved import *

class Test_processorTagRemoved_u(unittest.TestCase):
    """
        testing class of the ProcessorTagRemoved

            attribute:
                processorTagRemoved: class to test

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

    def build_processorTagRemoved(self, readOnly: bool = False):
        return ProcessorTagRemoved(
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
            eventType="processorTagRemoved",
            event="processor tag removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorTagRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorTagRemoved",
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
            self.processorTagRemoved = self.build_processorTagRemoved()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorTagRemoved, ProcessorTagRemoved)
        assert isinstance(self.processorTagRemoved, ProcessorTagsEvent)
        assert isinstance(self.processorTagRemoved, ProcessorEvent)
        assert isinstance(self.processorTagRemoved, SystemComponentTagRemoved)
        assert isinstance(self.processorTagRemoved, SystemComponentTagsEvent)
        assert isinstance(self.processorTagRemoved, SystemComponentEvent)
        assert isinstance(self.processorTagRemoved, ClassTagsEvent)
        assert isinstance(self.processorTagRemoved, ClassEvent)
        assert isinstance(self.processorTagRemoved, Event)
        assert isinstance(self.processorTagRemoved, MainClass)
        assert isinstance(self.processorTagRemoved, Exception)

        assert self.processorTagRemoved.id == 1
        assert self.processorTagRemoved.targetTag == "office"
        assert self.processorTagRemoved.tagAction == "added"
        assert self.processorTagRemoved.targetProcessorCurrentFrequency == 3600.0
        assert self.processorTagRemoved.targetProcessorUsagePercentage == 12.5
        assert self.processorTagRemoved.targetComponentName == "test component"
        assert self.processorTagRemoved.targetComponentType == "graphicCard"
        assert self.processorTagRemoved.targetSystemId == 7
        assert self.processorTagRemoved.targetId == 42
        assert self.processorTagRemoved.targetClassUuid == "test-target-uuid-1234"
        assert self.processorTagRemoved.targetClassName == "TestTarget"
        assert self.processorTagRemoved.targetClassId == 10
        assert self.processorTagRemoved.targetClassCode == 256
        assert self.processorTagRemoved.eventType == "processorTagRemoved"
        assert self.processorTagRemoved.event == "processor tag removed"
        assert self.processorTagRemoved.classType == "ProcessorTagRemoved"
        assert self.processorTagRemoved.className == "ProcessorTagRemoved"
        assert self.processorTagRemoved.isConform == True

    def test_creation(self):
        defaultProcessorTagRemoved = ProcessorTagRemoved()
        assert defaultProcessorTagRemoved.id == 0
        assert defaultProcessorTagRemoved.readOnly == True
        assert defaultProcessorTagRemoved.targetTag == ""
        assert defaultProcessorTagRemoved.tagAction == "removed"
        assert defaultProcessorTagRemoved.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorTagRemoved.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorTagRemoved.targetComponentName == ""
        assert defaultProcessorTagRemoved.targetComponentType == ""
        assert defaultProcessorTagRemoved.targetSystemId == 0
        assert defaultProcessorTagRemoved.targetId == 0
        assert defaultProcessorTagRemoved.targetClassUuid == ""
        assert defaultProcessorTagRemoved.targetClassName == ""
        assert defaultProcessorTagRemoved.targetClassId == 0
        assert defaultProcessorTagRemoved.targetClassCode == 0
        assert defaultProcessorTagRemoved.eventType == "processorTagsEvent"
        assert defaultProcessorTagRemoved.event == "processor tag removed"
        assert defaultProcessorTagRemoved.eventCode == 0
        assert defaultProcessorTagRemoved.eventLevel == 0
        assert defaultProcessorTagRemoved.classType == "ProcessorTagRemoved"
        assert defaultProcessorTagRemoved.className == "ProcessorTagRemoved"
        assert defaultProcessorTagRemoved.isConform == True

        with self.assertRaises(ProcessorTagRemoved):
            raise defaultProcessorTagRemoved
        with self.assertRaises(ProcessorTagsEvent):
            raise defaultProcessorTagRemoved
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorTagRemoved
        with self.assertRaises(SystemComponentTagRemoved):
            raise defaultProcessorTagRemoved
        with self.assertRaises(SystemComponentTagsEvent):
            raise defaultProcessorTagRemoved
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorTagRemoved
        with self.assertRaises(ClassTagsEvent):
            raise defaultProcessorTagRemoved
        with self.assertRaises(ClassEvent):
            raise defaultProcessorTagRemoved
        with self.assertRaises(Event):
            raise defaultProcessorTagRemoved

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
                ProcessorTagRemoved(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorTagRemoved.to_dict()
        createdProcessorTagRemoved = ProcessorTagRemoved.__init_from_dict__(validDict)
        assert isinstance(createdProcessorTagRemoved, ProcessorTagRemoved)
        assert createdProcessorTagRemoved == self.processorTagRemoved
        assert createdProcessorTagRemoved.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorTagRemoved.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorTagRemoved.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorTagRemoved = ProcessorTagRemoved.__init_from_json__(self.processorTagRemoved.to_json())
        assert isinstance(createdProcessorTagRemoved, ProcessorTagRemoved)
        assert createdProcessorTagRemoved == self.processorTagRemoved

        with self.assertRaises(TypeError):
            ProcessorTagRemoved.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorTagRemoved.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorTagRemoved = ProcessorTagRemoved.__init_from_bytes__(self.processorTagRemoved.to_bytes())
        assert isinstance(createdProcessorTagRemoved, ProcessorTagRemoved)
        assert createdProcessorTagRemoved == self.processorTagRemoved

        with self.assertRaises(TypeError):
            ProcessorTagRemoved.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorTagRemoved.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorTagRemoved, attributeName, newValue)
            assert getattr(self.processorTagRemoved, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorTagRemoved, attributeName, badValue)
            assert getattr(self.processorTagRemoved, attributeName) == newValue

            self.processorTagRemoved.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorTagRemoved, attributeName, newValue)
            self.processorTagRemoved.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorTagRemoved.check_attributes_conformity() == True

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
            value = getattr(self.processorTagRemoved, attributeName)
            setattr(self.processorTagRemoved, f"_{attributeName}", badValue)
            assert getattr(self.processorTagRemoved, f"check_{attributeName}_conformity")() == False
            assert self.processorTagRemoved.check_attributes_conformity() == False
            assert self.processorTagRemoved.isConform == False
            assert str(self.processorTagRemoved) == NOT_CONFORM_TEXT

            setattr(self.processorTagRemoved, f"_{attributeName}", value)
            assert getattr(self.processorTagRemoved, f"check_{attributeName}_conformity")() == True
            assert self.processorTagRemoved.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorTagRemoved.set_target_from_instance(source) == True
        assert self.processorTagRemoved.targetId == 55
        assert self.processorTagRemoved.targetClassUuid == source.uuid
        assert self.processorTagRemoved.targetClassName == source.className
        assert self.processorTagRemoved.targetClassId == 12
        assert self.processorTagRemoved.targetClassCode == 0x120
        assert self.processorTagRemoved.targetComponentName == source.componentName
        assert self.processorTagRemoved.targetComponentType == source.componentType
        assert self.processorTagRemoved.targetSystemId == source.systemId
        assert self.processorTagRemoved.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagRemoved.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTagRemoved.set_target_from_instance(badSource) == False
        assert self.processorTagRemoved.targetId == 55

        source._componentName = 123
        assert self.processorTagRemoved.set_target_from_instance(source) == False

        self.processorTagRemoved.lock()
        assert self.processorTagRemoved.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorTagRemoved.set_target_from_component(source) == True
        assert self.processorTagRemoved.targetId == 55
        assert self.processorTagRemoved.targetClassUuid == source.uuid
        assert self.processorTagRemoved.targetClassName == source.className
        assert self.processorTagRemoved.targetClassId == 12
        assert self.processorTagRemoved.targetClassCode == 0x120
        assert self.processorTagRemoved.targetComponentName == source.componentName
        assert self.processorTagRemoved.targetComponentType == source.componentType
        assert self.processorTagRemoved.targetSystemId == source.systemId
        assert self.processorTagRemoved.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorTagRemoved.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorTagRemoved.set_target_from_component(badSource) == False
        assert self.processorTagRemoved.targetId == 55

        source._componentName = 123
        assert self.processorTagRemoved.set_target_from_component(source) == False

        self.processorTagRemoved.lock()
        assert self.processorTagRemoved.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorTagRemoved.update({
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
        assert self.processorTagRemoved.targetTag == "home"
        assert self.processorTagRemoved.tagAction == "removed"
        assert self.processorTagRemoved.targetProcessorCurrentFrequency == 4200.5
        assert self.processorTagRemoved.targetProcessorUsagePercentage == 95.5
        assert self.processorTagRemoved.targetComponentName == "new component"
        assert self.processorTagRemoved.targetComponentType == "soundCard"
        assert self.processorTagRemoved.targetSystemId == 8
        assert self.processorTagRemoved.targetId == 43
        assert self.processorTagRemoved.targetClassUuid == "new-target-uuid"
        assert self.processorTagRemoved.targetClassName == "NewTarget"
        assert self.processorTagRemoved.targetClassId == 11
        assert self.processorTagRemoved.targetClassCode == 257
        assert self.processorTagRemoved.description == "updated"

        assert self.processorTagRemoved.update({"unknownKey": 1}) == False
        assert self.processorTagRemoved.update("not_a_dict") == False
        assert self.processorTagRemoved.update({"readOnly": True}) == True
        assert self.processorTagRemoved.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorTagRemoved.to_dict()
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
        assert data["checksum"] == self.processorTagRemoved.checksum
        assert "checksum" not in self.processorTagRemoved.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorTagRemoved(readOnly=False)
        assert target.from_dict(self.processorTagRemoved.to_dict()) == True
        assert target == self.processorTagRemoved

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorTagRemoved.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorTagRemoved.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorTagRemoved)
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
        assert self.processorTagRemoved.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorTagRemoved.uuid == "restored-uuid"
        assert self.processorTagRemoved.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorTagRemoved.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorTagRemoved.checksum
        assert self.processorTagRemoved.restore_identity({}) == False
        assert self.processorTagRemoved.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorTagRemoved.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorTagRemoved.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorTagRemoved.clone()
            assert clone.uuid != self.processorTagRemoved.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorTagRemoved.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorTagRemoved = self.build_processorTagRemoved(readOnly=True)
        assert lockedProcessorTagRemoved.unlock() == True
        assert lockedProcessorTagRemoved.instanceVersion == 2
        assert lockedProcessorTagRemoved.unlock() == False
        assert lockedProcessorTagRemoved.instanceVersion == 2
