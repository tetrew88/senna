"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorAccessEvents.processorInspected import *

class Test_processorInspected_u(unittest.TestCase):
    """
        testing class of the ProcessorInspected

            attribute:
                processorInspected: class to test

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

    def build_processorInspected(self, readOnly: bool = False):
        return ProcessorInspected(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="processorInspected",
            event="processor inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorInspected",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorInspected",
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
            self.processorInspected = self.build_processorInspected()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorInspected, ProcessorInspected)
        assert isinstance(self.processorInspected, ProcessorAccessEvent)
        assert isinstance(self.processorInspected, ProcessorEvent)
        assert isinstance(self.processorInspected, SystemComponentInspected)
        assert isinstance(self.processorInspected, SystemComponentAccessEvent)
        assert isinstance(self.processorInspected, SystemComponentEvent)
        assert isinstance(self.processorInspected, ClassAccessEvent)
        assert isinstance(self.processorInspected, ClassEvent)
        assert isinstance(self.processorInspected, Event)
        assert isinstance(self.processorInspected, MainClass)
        assert isinstance(self.processorInspected, Exception)

        assert self.processorInspected.id == 1
        assert self.processorInspected.accessorName == "test user"
        assert self.processorInspected.accessType == "read"
        assert self.processorInspected.targetProcessorCurrentFrequency == 3600.0
        assert self.processorInspected.targetProcessorUsagePercentage == 12.5
        assert self.processorInspected.targetComponentName == "test component"
        assert self.processorInspected.targetComponentType == "graphicCard"
        assert self.processorInspected.targetSystemId == 7
        assert self.processorInspected.targetId == 42
        assert self.processorInspected.targetClassUuid == "test-target-uuid-1234"
        assert self.processorInspected.targetClassName == "TestTarget"
        assert self.processorInspected.targetClassId == 10
        assert self.processorInspected.targetClassCode == 256
        assert self.processorInspected.eventType == "processorInspected"
        assert self.processorInspected.event == "processor inspected"
        assert self.processorInspected.classType == "ProcessorInspected"
        assert self.processorInspected.className == "ProcessorInspected"
        assert self.processorInspected.isConform == True

    def test_creation(self):
        defaultProcessorInspected = ProcessorInspected()
        assert defaultProcessorInspected.id == 0
        assert defaultProcessorInspected.readOnly == True
        assert defaultProcessorInspected.accessorName == ""
        assert defaultProcessorInspected.accessType == "inspect"
        assert defaultProcessorInspected.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorInspected.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorInspected.targetComponentName == ""
        assert defaultProcessorInspected.targetComponentType == ""
        assert defaultProcessorInspected.targetSystemId == 0
        assert defaultProcessorInspected.targetId == 0
        assert defaultProcessorInspected.targetClassUuid == ""
        assert defaultProcessorInspected.targetClassName == ""
        assert defaultProcessorInspected.targetClassId == 0
        assert defaultProcessorInspected.targetClassCode == 0
        assert defaultProcessorInspected.eventType == "processorAccessEvent"
        assert defaultProcessorInspected.event == "processor inspected"
        assert defaultProcessorInspected.eventCode == 0
        assert defaultProcessorInspected.eventLevel == 0
        assert defaultProcessorInspected.classType == "ProcessorInspected"
        assert defaultProcessorInspected.className == "ProcessorInspected"
        assert defaultProcessorInspected.isConform == True

        with self.assertRaises(ProcessorInspected):
            raise defaultProcessorInspected
        with self.assertRaises(ProcessorAccessEvent):
            raise defaultProcessorInspected
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorInspected
        with self.assertRaises(SystemComponentInspected):
            raise defaultProcessorInspected
        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultProcessorInspected
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorInspected
        with self.assertRaises(ClassAccessEvent):
            raise defaultProcessorInspected
        with self.assertRaises(ClassEvent):
            raise defaultProcessorInspected
        with self.assertRaises(Event):
            raise defaultProcessorInspected

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                ProcessorInspected(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorInspected.to_dict()
        createdProcessorInspected = ProcessorInspected.__init_from_dict__(validDict)
        assert isinstance(createdProcessorInspected, ProcessorInspected)
        assert createdProcessorInspected == self.processorInspected
        assert createdProcessorInspected.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorInspected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorInspected.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorInspected = ProcessorInspected.__init_from_json__(self.processorInspected.to_json())
        assert isinstance(createdProcessorInspected, ProcessorInspected)
        assert createdProcessorInspected == self.processorInspected

        with self.assertRaises(TypeError):
            ProcessorInspected.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorInspected.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorInspected = ProcessorInspected.__init_from_bytes__(self.processorInspected.to_bytes())
        assert isinstance(createdProcessorInspected, ProcessorInspected)
        assert createdProcessorInspected == self.processorInspected

        with self.assertRaises(TypeError):
            ProcessorInspected.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorInspected.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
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
            setattr(self.processorInspected, attributeName, newValue)
            assert getattr(self.processorInspected, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorInspected, attributeName, badValue)
            assert getattr(self.processorInspected, attributeName) == newValue

            self.processorInspected.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorInspected, attributeName, newValue)
            self.processorInspected.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorInspected.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
            value = getattr(self.processorInspected, attributeName)
            setattr(self.processorInspected, f"_{attributeName}", badValue)
            assert getattr(self.processorInspected, f"check_{attributeName}_conformity")() == False
            assert self.processorInspected.check_attributes_conformity() == False
            assert self.processorInspected.isConform == False
            assert str(self.processorInspected) == NOT_CONFORM_TEXT

            setattr(self.processorInspected, f"_{attributeName}", value)
            assert getattr(self.processorInspected, f"check_{attributeName}_conformity")() == True
            assert self.processorInspected.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorInspected.set_target_from_instance(source) == True
        assert self.processorInspected.targetId == 55
        assert self.processorInspected.targetClassUuid == source.uuid
        assert self.processorInspected.targetClassName == source.className
        assert self.processorInspected.targetClassId == 12
        assert self.processorInspected.targetClassCode == 0x120
        assert self.processorInspected.targetComponentName == source.componentName
        assert self.processorInspected.targetComponentType == source.componentType
        assert self.processorInspected.targetSystemId == source.systemId
        assert self.processorInspected.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorInspected.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorInspected.set_target_from_instance(badSource) == False
        assert self.processorInspected.targetId == 55

        source._componentName = 123
        assert self.processorInspected.set_target_from_instance(source) == False

        self.processorInspected.lock()
        assert self.processorInspected.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorInspected.set_target_from_component(source) == True
        assert self.processorInspected.targetId == 55
        assert self.processorInspected.targetClassUuid == source.uuid
        assert self.processorInspected.targetClassName == source.className
        assert self.processorInspected.targetClassId == 12
        assert self.processorInspected.targetClassCode == 0x120
        assert self.processorInspected.targetComponentName == source.componentName
        assert self.processorInspected.targetComponentType == source.componentType
        assert self.processorInspected.targetSystemId == source.systemId
        assert self.processorInspected.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorInspected.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorInspected.set_target_from_component(badSource) == False
        assert self.processorInspected.targetId == 55

        source._componentName = 123
        assert self.processorInspected.set_target_from_component(source) == False

        self.processorInspected.lock()
        assert self.processorInspected.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorInspected.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.processorInspected.accessorName == "new user"
        assert self.processorInspected.accessType == "write"
        assert self.processorInspected.targetProcessorCurrentFrequency == 4200.5
        assert self.processorInspected.targetProcessorUsagePercentage == 95.5
        assert self.processorInspected.targetComponentName == "new component"
        assert self.processorInspected.targetComponentType == "soundCard"
        assert self.processorInspected.targetSystemId == 8
        assert self.processorInspected.targetId == 43
        assert self.processorInspected.targetClassUuid == "new-target-uuid"
        assert self.processorInspected.targetClassName == "NewTarget"
        assert self.processorInspected.targetClassId == 11
        assert self.processorInspected.targetClassCode == 257
        assert self.processorInspected.description == "updated"

        assert self.processorInspected.update({"unknownKey": 1}) == False
        assert self.processorInspected.update("not_a_dict") == False
        assert self.processorInspected.update({"readOnly": True}) == True
        assert self.processorInspected.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorInspected.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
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
        assert data["checksum"] == self.processorInspected.checksum
        assert "checksum" not in self.processorInspected.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorInspected(readOnly=False)
        assert target.from_dict(self.processorInspected.to_dict()) == True
        assert target == self.processorInspected

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorInspected.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorInspected.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorInspected)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.processorInspected.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorInspected.uuid == "restored-uuid"
        assert self.processorInspected.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorInspected.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorInspected.checksum
        assert self.processorInspected.restore_identity({}) == False
        assert self.processorInspected.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorInspected.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorInspected.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorInspected.clone()
            assert clone.uuid != self.processorInspected.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorInspected.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorInspected = self.build_processorInspected(readOnly=True)
        assert lockedProcessorInspected.unlock() == True
        assert lockedProcessorInspected.instanceVersion == 2
        assert lockedProcessorInspected.unlock() == False
        assert lockedProcessorInspected.instanceVersion == 2
