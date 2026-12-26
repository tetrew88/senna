"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorComparisonEvents.processorEqualityChecked import *

class Test_processorEqualityChecked_u(unittest.TestCase):
    """
        testing class of the ProcessorEqualityChecked

            attribute:
                processorEqualityChecked: class to test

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
                check_equality
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_processorEqualityChecked(self, readOnly: bool = False):
        return ProcessorEqualityChecked(
            id=1,
            isEqual=False,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="processorEqualityChecked",
            event="processor equality checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorEqualityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorEqualityChecked",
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
            self.processorEqualityChecked = self.build_processorEqualityChecked()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorEqualityChecked, ProcessorEqualityChecked)
        assert isinstance(self.processorEqualityChecked, ProcessorComparisonEvent)
        assert isinstance(self.processorEqualityChecked, ProcessorEvent)
        assert isinstance(self.processorEqualityChecked, SystemComponentEqualityChecked)
        assert isinstance(self.processorEqualityChecked, SystemComponentComparisonEvent)
        assert isinstance(self.processorEqualityChecked, SystemComponentEvent)
        assert isinstance(self.processorEqualityChecked, ClassComparisonEvent)
        assert isinstance(self.processorEqualityChecked, ClassEvent)
        assert isinstance(self.processorEqualityChecked, Event)
        assert isinstance(self.processorEqualityChecked, MainClass)
        assert isinstance(self.processorEqualityChecked, Exception)

        assert self.processorEqualityChecked.id == 1
        assert self.processorEqualityChecked.isEqual == False
        assert self.processorEqualityChecked.comparedId == 50
        assert self.processorEqualityChecked.comparedClassUuid == "test-compared-uuid"
        assert self.processorEqualityChecked.comparedClassName == "TestCompared"
        assert self.processorEqualityChecked.comparedClassId == 14
        assert self.processorEqualityChecked.comparedClassCode == 320
        assert self.processorEqualityChecked.targetProcessorCurrentFrequency == 3600.0
        assert self.processorEqualityChecked.targetProcessorUsagePercentage == 12.5
        assert self.processorEqualityChecked.targetComponentName == "test component"
        assert self.processorEqualityChecked.targetComponentType == "graphicCard"
        assert self.processorEqualityChecked.targetSystemId == 7
        assert self.processorEqualityChecked.targetId == 42
        assert self.processorEqualityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.processorEqualityChecked.targetClassName == "TestTarget"
        assert self.processorEqualityChecked.targetClassId == 10
        assert self.processorEqualityChecked.targetClassCode == 256
        assert self.processorEqualityChecked.eventType == "processorEqualityChecked"
        assert self.processorEqualityChecked.event == "processor equality checked"
        assert self.processorEqualityChecked.classType == "ProcessorEqualityChecked"
        assert self.processorEqualityChecked.className == "ProcessorEqualityChecked"
        assert self.processorEqualityChecked.isConform == True

    def test_creation(self):
        defaultProcessorEqualityChecked = ProcessorEqualityChecked()
        assert defaultProcessorEqualityChecked.id == 0
        assert defaultProcessorEqualityChecked.readOnly == True
        assert defaultProcessorEqualityChecked.isEqual == True
        assert defaultProcessorEqualityChecked.comparedId == 0
        assert defaultProcessorEqualityChecked.comparedClassUuid == ""
        assert defaultProcessorEqualityChecked.comparedClassName == ""
        assert defaultProcessorEqualityChecked.comparedClassId == 0
        assert defaultProcessorEqualityChecked.comparedClassCode == 0
        assert defaultProcessorEqualityChecked.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorEqualityChecked.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorEqualityChecked.targetComponentName == ""
        assert defaultProcessorEqualityChecked.targetComponentType == ""
        assert defaultProcessorEqualityChecked.targetSystemId == 0
        assert defaultProcessorEqualityChecked.targetId == 0
        assert defaultProcessorEqualityChecked.targetClassUuid == ""
        assert defaultProcessorEqualityChecked.targetClassName == ""
        assert defaultProcessorEqualityChecked.targetClassId == 0
        assert defaultProcessorEqualityChecked.targetClassCode == 0
        assert defaultProcessorEqualityChecked.eventType == "processorComparisonEvent"
        assert defaultProcessorEqualityChecked.event == "processor equality checked"
        assert defaultProcessorEqualityChecked.eventCode == 0
        assert defaultProcessorEqualityChecked.eventLevel == 0
        assert defaultProcessorEqualityChecked.classType == "ProcessorEqualityChecked"
        assert defaultProcessorEqualityChecked.className == "ProcessorEqualityChecked"
        assert defaultProcessorEqualityChecked.isConform == True

        with self.assertRaises(ProcessorEqualityChecked):
            raise defaultProcessorEqualityChecked
        with self.assertRaises(ProcessorComparisonEvent):
            raise defaultProcessorEqualityChecked
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorEqualityChecked
        with self.assertRaises(SystemComponentEqualityChecked):
            raise defaultProcessorEqualityChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultProcessorEqualityChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorEqualityChecked
        with self.assertRaises(ClassComparisonEvent):
            raise defaultProcessorEqualityChecked
        with self.assertRaises(ClassEvent):
            raise defaultProcessorEqualityChecked
        with self.assertRaises(Event):
            raise defaultProcessorEqualityChecked

        for attributeName, badValue in [
            ("isEqual", "bad_bool"),
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
                ProcessorEqualityChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorEqualityChecked.to_dict()
        createdProcessorEqualityChecked = ProcessorEqualityChecked.__init_from_dict__(validDict)
        assert isinstance(createdProcessorEqualityChecked, ProcessorEqualityChecked)
        assert createdProcessorEqualityChecked == self.processorEqualityChecked
        assert createdProcessorEqualityChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorEqualityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorEqualityChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorEqualityChecked = ProcessorEqualityChecked.__init_from_json__(self.processorEqualityChecked.to_json())
        assert isinstance(createdProcessorEqualityChecked, ProcessorEqualityChecked)
        assert createdProcessorEqualityChecked == self.processorEqualityChecked

        with self.assertRaises(TypeError):
            ProcessorEqualityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorEqualityChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorEqualityChecked = ProcessorEqualityChecked.__init_from_bytes__(self.processorEqualityChecked.to_bytes())
        assert isinstance(createdProcessorEqualityChecked, ProcessorEqualityChecked)
        assert createdProcessorEqualityChecked == self.processorEqualityChecked

        with self.assertRaises(TypeError):
            ProcessorEqualityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorEqualityChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("isEqual", True, "bad_bool"),
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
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
            setattr(self.processorEqualityChecked, attributeName, newValue)
            assert getattr(self.processorEqualityChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorEqualityChecked, attributeName, badValue)
            assert getattr(self.processorEqualityChecked, attributeName) == newValue

            self.processorEqualityChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorEqualityChecked, attributeName, newValue)
            self.processorEqualityChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorEqualityChecked.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("isEqual", "bad_bool"),
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
            value = getattr(self.processorEqualityChecked, attributeName)
            setattr(self.processorEqualityChecked, f"_{attributeName}", badValue)
            assert getattr(self.processorEqualityChecked, f"check_{attributeName}_conformity")() == False
            assert self.processorEqualityChecked.check_attributes_conformity() == False
            assert self.processorEqualityChecked.isConform == False
            assert str(self.processorEqualityChecked) == NOT_CONFORM_TEXT

            setattr(self.processorEqualityChecked, f"_{attributeName}", value)
            assert getattr(self.processorEqualityChecked, f"check_{attributeName}_conformity")() == True
            assert self.processorEqualityChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorEqualityChecked.set_target_from_instance(source) == True
        assert self.processorEqualityChecked.targetId == 55
        assert self.processorEqualityChecked.targetClassUuid == source.uuid
        assert self.processorEqualityChecked.targetClassName == source.className
        assert self.processorEqualityChecked.targetClassId == 12
        assert self.processorEqualityChecked.targetClassCode == 0x120
        assert self.processorEqualityChecked.targetComponentName == source.componentName
        assert self.processorEqualityChecked.targetComponentType == source.componentType
        assert self.processorEqualityChecked.targetSystemId == source.systemId
        assert self.processorEqualityChecked.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorEqualityChecked.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorEqualityChecked.set_target_from_instance(badSource) == False
        assert self.processorEqualityChecked.targetId == 55

        source._componentName = 123
        assert self.processorEqualityChecked.set_target_from_instance(source) == False

        self.processorEqualityChecked.lock()
        assert self.processorEqualityChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorEqualityChecked.set_target_from_component(source) == True
        assert self.processorEqualityChecked.targetId == 55
        assert self.processorEqualityChecked.targetClassUuid == source.uuid
        assert self.processorEqualityChecked.targetClassName == source.className
        assert self.processorEqualityChecked.targetClassId == 12
        assert self.processorEqualityChecked.targetClassCode == 0x120
        assert self.processorEqualityChecked.targetComponentName == source.componentName
        assert self.processorEqualityChecked.targetComponentType == source.componentType
        assert self.processorEqualityChecked.targetSystemId == source.systemId
        assert self.processorEqualityChecked.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorEqualityChecked.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorEqualityChecked.set_target_from_component(badSource) == False
        assert self.processorEqualityChecked.targetId == 55

        source._componentName = 123
        assert self.processorEqualityChecked.set_target_from_component(source) == False

        self.processorEqualityChecked.lock()
        assert self.processorEqualityChecked.set_target_from_component(self.build_source()) == False

    """compare methods tests"""
    def test_check_equality(self):
        source = self.build_source()
        same = source.__class__.__init_from_dict__(source.to_dict())
        assert self.processorEqualityChecked.check_equality(source, same) == True
        assert self.processorEqualityChecked.isEqual == True
        assert self.processorEqualityChecked.targetClassUuid == source.uuid
        assert self.processorEqualityChecked.comparedClassUuid == same.uuid

        other = self.build_source()
        other.componentName = "other name"
        assert self.processorEqualityChecked.check_equality(source, other) == True
        assert self.processorEqualityChecked.isEqual == False
        assert self.processorEqualityChecked.comparedClassUuid == other.uuid

        assert self.processorEqualityChecked.check_equality(source, SystemComponent()) == False
        assert self.processorEqualityChecked.check_equality(SystemComponent(), source) == False

        other._componentName = 123
        assert self.processorEqualityChecked.check_equality(source, other) == False
        assert self.processorEqualityChecked.check_equality(other, source) == False

        self.processorEqualityChecked.lock()
        assert self.processorEqualityChecked.check_equality(source, same) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorEqualityChecked.update({
            "isEqual": True,
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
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
        assert self.processorEqualityChecked.isEqual == True
        assert self.processorEqualityChecked.comparedId == 51
        assert self.processorEqualityChecked.comparedClassUuid == "new-compared-uuid"
        assert self.processorEqualityChecked.comparedClassName == "NewCompared"
        assert self.processorEqualityChecked.comparedClassId == 15
        assert self.processorEqualityChecked.comparedClassCode == 321
        assert self.processorEqualityChecked.targetProcessorCurrentFrequency == 4200.5
        assert self.processorEqualityChecked.targetProcessorUsagePercentage == 95.5
        assert self.processorEqualityChecked.targetComponentName == "new component"
        assert self.processorEqualityChecked.targetComponentType == "soundCard"
        assert self.processorEqualityChecked.targetSystemId == 8
        assert self.processorEqualityChecked.targetId == 43
        assert self.processorEqualityChecked.targetClassUuid == "new-target-uuid"
        assert self.processorEqualityChecked.targetClassName == "NewTarget"
        assert self.processorEqualityChecked.targetClassId == 11
        assert self.processorEqualityChecked.targetClassCode == 257
        assert self.processorEqualityChecked.description == "updated"

        assert self.processorEqualityChecked.update({"unknownKey": 1}) == False
        assert self.processorEqualityChecked.update("not_a_dict") == False
        assert self.processorEqualityChecked.update({"readOnly": True}) == True
        assert self.processorEqualityChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorEqualityChecked.to_dict()
        assert data["isEqual"] == False
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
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
        assert data["checksum"] == self.processorEqualityChecked.checksum
        assert "checksum" not in self.processorEqualityChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorEqualityChecked(readOnly=False)
        assert target.from_dict(self.processorEqualityChecked.to_dict()) == True
        assert target == self.processorEqualityChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorEqualityChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorEqualityChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorEqualityChecked)
        assert "isEqual: False" in text
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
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
        assert self.processorEqualityChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorEqualityChecked.uuid == "restored-uuid"
        assert self.processorEqualityChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorEqualityChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorEqualityChecked.checksum
        assert self.processorEqualityChecked.restore_identity({}) == False
        assert self.processorEqualityChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorEqualityChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorEqualityChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorEqualityChecked.clone()
            assert clone.uuid != self.processorEqualityChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorEqualityChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorEqualityChecked = self.build_processorEqualityChecked(readOnly=True)
        assert lockedProcessorEqualityChecked.unlock() == True
        assert lockedProcessorEqualityChecked.instanceVersion == 2
        assert lockedProcessorEqualityChecked.unlock() == False
        assert lockedProcessorEqualityChecked.instanceVersion == 2
