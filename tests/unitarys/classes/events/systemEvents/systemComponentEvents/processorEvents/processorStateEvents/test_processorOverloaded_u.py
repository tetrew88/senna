"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorOverloaded import *

class Test_processorOverloaded_u(unittest.TestCase):
    """
        testing class of the ProcessorOverloaded

            attribute:
                processorOverloaded: class to test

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

    def build_processorOverloaded(self, readOnly: bool = False):
        return ProcessorOverloaded(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="processorOverloaded",
            event="processor overloaded",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorOverloaded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorOverloaded",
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
            self.processorOverloaded = self.build_processorOverloaded()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorOverloaded, ProcessorOverloaded)
        assert isinstance(self.processorOverloaded, ProcessorStateEvent)
        assert isinstance(self.processorOverloaded, ProcessorEvent)
        assert isinstance(self.processorOverloaded, SystemComponentStateEvent)
        assert isinstance(self.processorOverloaded, SystemComponentEvent)
        assert isinstance(self.processorOverloaded, ClassStateEvent)
        assert isinstance(self.processorOverloaded, ClassEvent)
        assert isinstance(self.processorOverloaded, Event)
        assert isinstance(self.processorOverloaded, MainClass)
        assert isinstance(self.processorOverloaded, Exception)

        assert self.processorOverloaded.id == 1
        assert self.processorOverloaded.stateName == "readOnly"
        assert self.processorOverloaded.oldState == "False"
        assert self.processorOverloaded.newState == "True"
        assert self.processorOverloaded.targetProcessorCurrentFrequency == 3600.0
        assert self.processorOverloaded.targetProcessorUsagePercentage == 12.5
        assert self.processorOverloaded.targetComponentName == "test component"
        assert self.processorOverloaded.targetComponentType == "graphicCard"
        assert self.processorOverloaded.targetSystemId == 7
        assert self.processorOverloaded.targetId == 42
        assert self.processorOverloaded.targetClassUuid == "test-target-uuid-1234"
        assert self.processorOverloaded.targetClassName == "TestTarget"
        assert self.processorOverloaded.targetClassId == 10
        assert self.processorOverloaded.targetClassCode == 256
        assert self.processorOverloaded.eventType == "processorOverloaded"
        assert self.processorOverloaded.event == "processor overloaded"
        assert self.processorOverloaded.classType == "ProcessorOverloaded"
        assert self.processorOverloaded.className == "ProcessorOverloaded"
        assert self.processorOverloaded.isConform == True

    def test_creation(self):
        defaultProcessorOverloaded = ProcessorOverloaded()
        assert defaultProcessorOverloaded.id == 0
        assert defaultProcessorOverloaded.readOnly == True
        assert defaultProcessorOverloaded.stateName == "processorUsagePercentage"
        assert defaultProcessorOverloaded.oldState == ""
        assert defaultProcessorOverloaded.newState == ""
        assert defaultProcessorOverloaded.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorOverloaded.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorOverloaded.targetComponentName == ""
        assert defaultProcessorOverloaded.targetComponentType == ""
        assert defaultProcessorOverloaded.targetSystemId == 0
        assert defaultProcessorOverloaded.targetId == 0
        assert defaultProcessorOverloaded.targetClassUuid == ""
        assert defaultProcessorOverloaded.targetClassName == ""
        assert defaultProcessorOverloaded.targetClassId == 0
        assert defaultProcessorOverloaded.targetClassCode == 0
        assert defaultProcessorOverloaded.eventType == "processorStateEvent"
        assert defaultProcessorOverloaded.event == "processor overloaded"
        assert defaultProcessorOverloaded.eventCode == 0
        assert defaultProcessorOverloaded.eventLevel == 2
        assert defaultProcessorOverloaded.classType == "ProcessorOverloaded"
        assert defaultProcessorOverloaded.className == "ProcessorOverloaded"
        assert defaultProcessorOverloaded.isConform == True

        with self.assertRaises(ProcessorOverloaded):
            raise defaultProcessorOverloaded
        with self.assertRaises(ProcessorStateEvent):
            raise defaultProcessorOverloaded
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorOverloaded
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultProcessorOverloaded
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorOverloaded
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorOverloaded
        with self.assertRaises(ClassEvent):
            raise defaultProcessorOverloaded
        with self.assertRaises(Event):
            raise defaultProcessorOverloaded

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
                ProcessorOverloaded(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorOverloaded.to_dict()
        createdProcessorOverloaded = ProcessorOverloaded.__init_from_dict__(validDict)
        assert isinstance(createdProcessorOverloaded, ProcessorOverloaded)
        assert createdProcessorOverloaded == self.processorOverloaded
        assert createdProcessorOverloaded.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorOverloaded.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorOverloaded.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorOverloaded = ProcessorOverloaded.__init_from_json__(self.processorOverloaded.to_json())
        assert isinstance(createdProcessorOverloaded, ProcessorOverloaded)
        assert createdProcessorOverloaded == self.processorOverloaded

        with self.assertRaises(TypeError):
            ProcessorOverloaded.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorOverloaded.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorOverloaded = ProcessorOverloaded.__init_from_bytes__(self.processorOverloaded.to_bytes())
        assert isinstance(createdProcessorOverloaded, ProcessorOverloaded)
        assert createdProcessorOverloaded == self.processorOverloaded

        with self.assertRaises(TypeError):
            ProcessorOverloaded.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorOverloaded.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("stateName", "isActive", 123),
            ("oldState", "old", 123),
            ("newState", "new", 123),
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
            setattr(self.processorOverloaded, attributeName, newValue)
            assert getattr(self.processorOverloaded, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorOverloaded, attributeName, badValue)
            assert getattr(self.processorOverloaded, attributeName) == newValue

            self.processorOverloaded.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorOverloaded, attributeName, newValue)
            self.processorOverloaded.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorOverloaded.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("stateName", 123),
            ("oldState", 123),
            ("newState", 123),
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
            value = getattr(self.processorOverloaded, attributeName)
            setattr(self.processorOverloaded, f"_{attributeName}", badValue)
            assert getattr(self.processorOverloaded, f"check_{attributeName}_conformity")() == False
            assert self.processorOverloaded.check_attributes_conformity() == False
            assert self.processorOverloaded.isConform == False
            assert str(self.processorOverloaded) == NOT_CONFORM_TEXT

            setattr(self.processorOverloaded, f"_{attributeName}", value)
            assert getattr(self.processorOverloaded, f"check_{attributeName}_conformity")() == True
            assert self.processorOverloaded.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorOverloaded.set_target_from_instance(source) == True
        assert self.processorOverloaded.targetId == 55
        assert self.processorOverloaded.targetClassUuid == source.uuid
        assert self.processorOverloaded.targetClassName == source.className
        assert self.processorOverloaded.targetClassId == 12
        assert self.processorOverloaded.targetClassCode == 0x120
        assert self.processorOverloaded.targetComponentName == source.componentName
        assert self.processorOverloaded.targetComponentType == source.componentType
        assert self.processorOverloaded.targetSystemId == source.systemId
        assert self.processorOverloaded.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorOverloaded.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorOverloaded.set_target_from_instance(badSource) == False
        assert self.processorOverloaded.targetId == 55

        source._componentName = 123
        assert self.processorOverloaded.set_target_from_instance(source) == False

        self.processorOverloaded.lock()
        assert self.processorOverloaded.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorOverloaded.set_target_from_component(source) == True
        assert self.processorOverloaded.targetId == 55
        assert self.processorOverloaded.targetClassUuid == source.uuid
        assert self.processorOverloaded.targetClassName == source.className
        assert self.processorOverloaded.targetClassId == 12
        assert self.processorOverloaded.targetClassCode == 0x120
        assert self.processorOverloaded.targetComponentName == source.componentName
        assert self.processorOverloaded.targetComponentType == source.componentType
        assert self.processorOverloaded.targetSystemId == source.systemId
        assert self.processorOverloaded.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorOverloaded.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorOverloaded.set_target_from_component(badSource) == False
        assert self.processorOverloaded.targetId == 55

        source._componentName = 123
        assert self.processorOverloaded.set_target_from_component(source) == False

        self.processorOverloaded.lock()
        assert self.processorOverloaded.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorOverloaded.update({
            "stateName": "isActive",
            "oldState": "old",
            "newState": "new",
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
        assert self.processorOverloaded.stateName == "isActive"
        assert self.processorOverloaded.oldState == "old"
        assert self.processorOverloaded.newState == "new"
        assert self.processorOverloaded.targetProcessorCurrentFrequency == 4200.5
        assert self.processorOverloaded.targetProcessorUsagePercentage == 95.5
        assert self.processorOverloaded.targetComponentName == "new component"
        assert self.processorOverloaded.targetComponentType == "soundCard"
        assert self.processorOverloaded.targetSystemId == 8
        assert self.processorOverloaded.targetId == 43
        assert self.processorOverloaded.targetClassUuid == "new-target-uuid"
        assert self.processorOverloaded.targetClassName == "NewTarget"
        assert self.processorOverloaded.targetClassId == 11
        assert self.processorOverloaded.targetClassCode == 257
        assert self.processorOverloaded.description == "updated"

        assert self.processorOverloaded.update({"unknownKey": 1}) == False
        assert self.processorOverloaded.update("not_a_dict") == False
        assert self.processorOverloaded.update({"readOnly": True}) == True
        assert self.processorOverloaded.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorOverloaded.to_dict()
        assert data["stateName"] == "readOnly"
        assert data["oldState"] == "False"
        assert data["newState"] == "True"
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
        assert data["checksum"] == self.processorOverloaded.checksum
        assert "checksum" not in self.processorOverloaded.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorOverloaded(readOnly=False)
        assert target.from_dict(self.processorOverloaded.to_dict()) == True
        assert target == self.processorOverloaded

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorOverloaded.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorOverloaded.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorOverloaded)
        assert "stateName: readOnly" in text
        assert "oldState: False" in text
        assert "newState: True" in text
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
        assert self.processorOverloaded.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorOverloaded.uuid == "restored-uuid"
        assert self.processorOverloaded.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorOverloaded.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorOverloaded.checksum
        assert self.processorOverloaded.restore_identity({}) == False
        assert self.processorOverloaded.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorOverloaded.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorOverloaded.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorOverloaded.clone()
            assert clone.uuid != self.processorOverloaded.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorOverloaded.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorOverloaded = self.build_processorOverloaded(readOnly=True)
        assert lockedProcessorOverloaded.unlock() == True
        assert lockedProcessorOverloaded.instanceVersion == 2
        assert lockedProcessorOverloaded.unlock() == False
        assert lockedProcessorOverloaded.instanceVersion == 2
