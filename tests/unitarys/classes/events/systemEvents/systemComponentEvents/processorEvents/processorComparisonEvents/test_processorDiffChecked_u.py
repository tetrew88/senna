"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorComparisonEvents.processorDiffChecked import *

class Test_processorDiffChecked_u(unittest.TestCase):
    """
        testing class of the ProcessorDiffChecked

            attribute:
                processorDiffChecked: class to test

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
                compare_instances
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_processorDiffChecked(self, readOnly: bool = False):
        return ProcessorDiffChecked(
            id=1,
            differences={"description": {"old": "a", "new": "b"}},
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
            eventType="processorDiffChecked",
            event="processor diff checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorDiffChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorDiffChecked",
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
            self.processorDiffChecked = self.build_processorDiffChecked()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorDiffChecked, ProcessorDiffChecked)
        assert isinstance(self.processorDiffChecked, ProcessorComparisonEvent)
        assert isinstance(self.processorDiffChecked, ProcessorEvent)
        assert isinstance(self.processorDiffChecked, SystemComponentDiffChecked)
        assert isinstance(self.processorDiffChecked, SystemComponentComparisonEvent)
        assert isinstance(self.processorDiffChecked, SystemComponentEvent)
        assert isinstance(self.processorDiffChecked, ClassComparisonEvent)
        assert isinstance(self.processorDiffChecked, ClassEvent)
        assert isinstance(self.processorDiffChecked, Event)
        assert isinstance(self.processorDiffChecked, MainClass)
        assert isinstance(self.processorDiffChecked, Exception)

        assert self.processorDiffChecked.id == 1
        assert self.processorDiffChecked.differences == {"description": {"old": "a", "new": "b"}}
        assert self.processorDiffChecked.isEqual == False
        assert self.processorDiffChecked.comparedId == 50
        assert self.processorDiffChecked.comparedClassUuid == "test-compared-uuid"
        assert self.processorDiffChecked.comparedClassName == "TestCompared"
        assert self.processorDiffChecked.comparedClassId == 14
        assert self.processorDiffChecked.comparedClassCode == 320
        assert self.processorDiffChecked.targetProcessorCurrentFrequency == 3600.0
        assert self.processorDiffChecked.targetProcessorUsagePercentage == 12.5
        assert self.processorDiffChecked.targetComponentName == "test component"
        assert self.processorDiffChecked.targetComponentType == "graphicCard"
        assert self.processorDiffChecked.targetSystemId == 7
        assert self.processorDiffChecked.targetId == 42
        assert self.processorDiffChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.processorDiffChecked.targetClassName == "TestTarget"
        assert self.processorDiffChecked.targetClassId == 10
        assert self.processorDiffChecked.targetClassCode == 256
        assert self.processorDiffChecked.eventType == "processorDiffChecked"
        assert self.processorDiffChecked.event == "processor diff checked"
        assert self.processorDiffChecked.classType == "ProcessorDiffChecked"
        assert self.processorDiffChecked.className == "ProcessorDiffChecked"
        assert self.processorDiffChecked.isConform == True

    def test_creation(self):
        defaultProcessorDiffChecked = ProcessorDiffChecked()
        assert defaultProcessorDiffChecked.id == 0
        assert defaultProcessorDiffChecked.readOnly == True
        assert defaultProcessorDiffChecked.differences == {}
        assert defaultProcessorDiffChecked.isEqual == True
        assert defaultProcessorDiffChecked.comparedId == 0
        assert defaultProcessorDiffChecked.comparedClassUuid == ""
        assert defaultProcessorDiffChecked.comparedClassName == ""
        assert defaultProcessorDiffChecked.comparedClassId == 0
        assert defaultProcessorDiffChecked.comparedClassCode == 0
        assert defaultProcessorDiffChecked.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorDiffChecked.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorDiffChecked.targetComponentName == ""
        assert defaultProcessorDiffChecked.targetComponentType == ""
        assert defaultProcessorDiffChecked.targetSystemId == 0
        assert defaultProcessorDiffChecked.targetId == 0
        assert defaultProcessorDiffChecked.targetClassUuid == ""
        assert defaultProcessorDiffChecked.targetClassName == ""
        assert defaultProcessorDiffChecked.targetClassId == 0
        assert defaultProcessorDiffChecked.targetClassCode == 0
        assert defaultProcessorDiffChecked.eventType == "processorComparisonEvent"
        assert defaultProcessorDiffChecked.event == "processor diff checked"
        assert defaultProcessorDiffChecked.eventCode == 0
        assert defaultProcessorDiffChecked.eventLevel == 0
        assert defaultProcessorDiffChecked.classType == "ProcessorDiffChecked"
        assert defaultProcessorDiffChecked.className == "ProcessorDiffChecked"
        assert defaultProcessorDiffChecked.isConform == True

        with self.assertRaises(ProcessorDiffChecked):
            raise defaultProcessorDiffChecked
        with self.assertRaises(ProcessorComparisonEvent):
            raise defaultProcessorDiffChecked
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorDiffChecked
        with self.assertRaises(SystemComponentDiffChecked):
            raise defaultProcessorDiffChecked
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultProcessorDiffChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorDiffChecked
        with self.assertRaises(ClassComparisonEvent):
            raise defaultProcessorDiffChecked
        with self.assertRaises(ClassEvent):
            raise defaultProcessorDiffChecked
        with self.assertRaises(Event):
            raise defaultProcessorDiffChecked

        for attributeName, badValue in [
            ("differences", "bad_dict"),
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
                ProcessorDiffChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorDiffChecked.to_dict()
        createdProcessorDiffChecked = ProcessorDiffChecked.__init_from_dict__(validDict)
        assert isinstance(createdProcessorDiffChecked, ProcessorDiffChecked)
        assert createdProcessorDiffChecked == self.processorDiffChecked
        assert createdProcessorDiffChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorDiffChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorDiffChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorDiffChecked = ProcessorDiffChecked.__init_from_json__(self.processorDiffChecked.to_json())
        assert isinstance(createdProcessorDiffChecked, ProcessorDiffChecked)
        assert createdProcessorDiffChecked == self.processorDiffChecked

        with self.assertRaises(TypeError):
            ProcessorDiffChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorDiffChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorDiffChecked = ProcessorDiffChecked.__init_from_bytes__(self.processorDiffChecked.to_bytes())
        assert isinstance(createdProcessorDiffChecked, ProcessorDiffChecked)
        assert createdProcessorDiffChecked == self.processorDiffChecked

        with self.assertRaises(TypeError):
            ProcessorDiffChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorDiffChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("differences", {"tags": {"old": ["a"], "new": ["b"]}}, "bad_dict"),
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
            setattr(self.processorDiffChecked, attributeName, newValue)
            assert getattr(self.processorDiffChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorDiffChecked, attributeName, badValue)
            assert getattr(self.processorDiffChecked, attributeName) == newValue

            self.processorDiffChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorDiffChecked, attributeName, newValue)
            self.processorDiffChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorDiffChecked.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("differences", "bad_dict"),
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
            value = getattr(self.processorDiffChecked, attributeName)
            setattr(self.processorDiffChecked, f"_{attributeName}", badValue)
            assert getattr(self.processorDiffChecked, f"check_{attributeName}_conformity")() == False
            assert self.processorDiffChecked.check_attributes_conformity() == False
            assert self.processorDiffChecked.isConform == False
            assert str(self.processorDiffChecked) == NOT_CONFORM_TEXT

            setattr(self.processorDiffChecked, f"_{attributeName}", value)
            assert getattr(self.processorDiffChecked, f"check_{attributeName}_conformity")() == True
            assert self.processorDiffChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorDiffChecked.set_target_from_instance(source) == True
        assert self.processorDiffChecked.targetId == 55
        assert self.processorDiffChecked.targetClassUuid == source.uuid
        assert self.processorDiffChecked.targetClassName == source.className
        assert self.processorDiffChecked.targetClassId == 12
        assert self.processorDiffChecked.targetClassCode == 0x120
        assert self.processorDiffChecked.targetComponentName == source.componentName
        assert self.processorDiffChecked.targetComponentType == source.componentType
        assert self.processorDiffChecked.targetSystemId == source.systemId
        assert self.processorDiffChecked.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorDiffChecked.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorDiffChecked.set_target_from_instance(badSource) == False
        assert self.processorDiffChecked.targetId == 55

        source._componentName = 123
        assert self.processorDiffChecked.set_target_from_instance(source) == False

        self.processorDiffChecked.lock()
        assert self.processorDiffChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorDiffChecked.set_target_from_component(source) == True
        assert self.processorDiffChecked.targetId == 55
        assert self.processorDiffChecked.targetClassUuid == source.uuid
        assert self.processorDiffChecked.targetClassName == source.className
        assert self.processorDiffChecked.targetClassId == 12
        assert self.processorDiffChecked.targetClassCode == 0x120
        assert self.processorDiffChecked.targetComponentName == source.componentName
        assert self.processorDiffChecked.targetComponentType == source.componentType
        assert self.processorDiffChecked.targetSystemId == source.systemId
        assert self.processorDiffChecked.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorDiffChecked.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorDiffChecked.set_target_from_component(badSource) == False
        assert self.processorDiffChecked.targetId == 55

        source._componentName = 123
        assert self.processorDiffChecked.set_target_from_component(source) == False

        self.processorDiffChecked.lock()
        assert self.processorDiffChecked.set_target_from_component(self.build_source()) == False

    """compare methods tests"""
    def test_compare_instances(self):
        source = self.build_source()
        same = source.__class__.__init_from_dict__(source.to_dict())
        assert self.processorDiffChecked.compare_instances(source, same) == True
        assert self.processorDiffChecked.isEqual == True
        assert self.processorDiffChecked.differences == {}
        assert self.processorDiffChecked.targetClassUuid == source.uuid
        assert self.processorDiffChecked.comparedClassUuid == same.uuid

        other = self.build_source()
        other.componentName = "other name"
        assert self.processorDiffChecked.compare_instances(source, other) == True
        assert self.processorDiffChecked.isEqual == False
        assert self.processorDiffChecked.comparedClassUuid == other.uuid
        assert self.processorDiffChecked.differences["componentName"] == {"old": source.componentName, "new": "other name"}

        assert self.processorDiffChecked.compare_instances(source, SystemComponent()) == False
        assert self.processorDiffChecked.compare_instances(SystemComponent(), source) == False

        other._componentName = 123
        assert self.processorDiffChecked.compare_instances(source, other) == False
        assert self.processorDiffChecked.compare_instances(other, source) == False

        self.processorDiffChecked.lock()
        assert self.processorDiffChecked.compare_instances(source, same) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorDiffChecked.update({
            "differences": {"tags": {"old": ["a"], "new": ["b"]}},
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
        assert self.processorDiffChecked.differences == {"tags": {"old": ["a"], "new": ["b"]}}
        assert self.processorDiffChecked.isEqual == True
        assert self.processorDiffChecked.comparedId == 51
        assert self.processorDiffChecked.comparedClassUuid == "new-compared-uuid"
        assert self.processorDiffChecked.comparedClassName == "NewCompared"
        assert self.processorDiffChecked.comparedClassId == 15
        assert self.processorDiffChecked.comparedClassCode == 321
        assert self.processorDiffChecked.targetProcessorCurrentFrequency == 4200.5
        assert self.processorDiffChecked.targetProcessorUsagePercentage == 95.5
        assert self.processorDiffChecked.targetComponentName == "new component"
        assert self.processorDiffChecked.targetComponentType == "soundCard"
        assert self.processorDiffChecked.targetSystemId == 8
        assert self.processorDiffChecked.targetId == 43
        assert self.processorDiffChecked.targetClassUuid == "new-target-uuid"
        assert self.processorDiffChecked.targetClassName == "NewTarget"
        assert self.processorDiffChecked.targetClassId == 11
        assert self.processorDiffChecked.targetClassCode == 257
        assert self.processorDiffChecked.description == "updated"

        assert self.processorDiffChecked.update({"unknownKey": 1}) == False
        assert self.processorDiffChecked.update("not_a_dict") == False
        assert self.processorDiffChecked.update({"readOnly": True}) == True
        assert self.processorDiffChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorDiffChecked.to_dict()
        assert data["differences"] == {"description": {"old": "a", "new": "b"}}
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
        assert data["checksum"] == self.processorDiffChecked.checksum
        assert "checksum" not in self.processorDiffChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorDiffChecked(readOnly=False)
        assert target.from_dict(self.processorDiffChecked.to_dict()) == True
        assert target == self.processorDiffChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorDiffChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorDiffChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorDiffChecked)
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
        assert self.processorDiffChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorDiffChecked.uuid == "restored-uuid"
        assert self.processorDiffChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorDiffChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorDiffChecked.checksum
        assert self.processorDiffChecked.restore_identity({}) == False
        assert self.processorDiffChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorDiffChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorDiffChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorDiffChecked.clone()
            assert clone.uuid != self.processorDiffChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorDiffChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorDiffChecked = self.build_processorDiffChecked(readOnly=True)
        assert lockedProcessorDiffChecked.unlock() == True
        assert lockedProcessorDiffChecked.instanceVersion == 2
        assert lockedProcessorDiffChecked.unlock() == False
        assert lockedProcessorDiffChecked.instanceVersion == 2
