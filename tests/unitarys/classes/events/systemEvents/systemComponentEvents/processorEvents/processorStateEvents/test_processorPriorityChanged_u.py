"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorPriorityChanged import *

class Test_processorPriorityChanged_u(unittest.TestCase):
    """
        testing class of the ProcessorPriorityChanged

            attribute:
                processorPriorityChanged: class to test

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

    def build_processorPriorityChanged(self, readOnly: bool = False):
        return ProcessorPriorityChanged(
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
            eventType="processorPriorityChanged",
            event="processor priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorPriorityChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorPriorityChanged",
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
            self.processorPriorityChanged = self.build_processorPriorityChanged()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorPriorityChanged, ProcessorPriorityChanged)
        assert isinstance(self.processorPriorityChanged, ProcessorStateChanged)
        assert isinstance(self.processorPriorityChanged, ProcessorStateEvent)
        assert isinstance(self.processorPriorityChanged, ProcessorEvent)
        assert isinstance(self.processorPriorityChanged, SystemComponentPriorityChanged)
        assert isinstance(self.processorPriorityChanged, SystemComponentStateChanged)
        assert isinstance(self.processorPriorityChanged, SystemComponentStateEvent)
        assert isinstance(self.processorPriorityChanged, SystemComponentEvent)
        assert isinstance(self.processorPriorityChanged, ClassStateEvent)
        assert isinstance(self.processorPriorityChanged, ClassEvent)
        assert isinstance(self.processorPriorityChanged, Event)
        assert isinstance(self.processorPriorityChanged, MainClass)
        assert isinstance(self.processorPriorityChanged, Exception)

        assert self.processorPriorityChanged.id == 1
        assert self.processorPriorityChanged.stateName == "readOnly"
        assert self.processorPriorityChanged.oldState == "False"
        assert self.processorPriorityChanged.newState == "True"
        assert self.processorPriorityChanged.targetProcessorCurrentFrequency == 3600.0
        assert self.processorPriorityChanged.targetProcessorUsagePercentage == 12.5
        assert self.processorPriorityChanged.targetComponentName == "test component"
        assert self.processorPriorityChanged.targetComponentType == "graphicCard"
        assert self.processorPriorityChanged.targetSystemId == 7
        assert self.processorPriorityChanged.targetId == 42
        assert self.processorPriorityChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.processorPriorityChanged.targetClassName == "TestTarget"
        assert self.processorPriorityChanged.targetClassId == 10
        assert self.processorPriorityChanged.targetClassCode == 256
        assert self.processorPriorityChanged.eventType == "processorPriorityChanged"
        assert self.processorPriorityChanged.event == "processor priority changed"
        assert self.processorPriorityChanged.classType == "ProcessorPriorityChanged"
        assert self.processorPriorityChanged.className == "ProcessorPriorityChanged"
        assert self.processorPriorityChanged.isConform == True

    def test_creation(self):
        defaultProcessorPriorityChanged = ProcessorPriorityChanged()
        assert defaultProcessorPriorityChanged.id == 0
        assert defaultProcessorPriorityChanged.readOnly == True
        assert defaultProcessorPriorityChanged.stateName == "priority"
        assert defaultProcessorPriorityChanged.oldState == "0"
        assert defaultProcessorPriorityChanged.newState == "1"
        assert defaultProcessorPriorityChanged.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorPriorityChanged.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorPriorityChanged.targetComponentName == ""
        assert defaultProcessorPriorityChanged.targetComponentType == ""
        assert defaultProcessorPriorityChanged.targetSystemId == 0
        assert defaultProcessorPriorityChanged.targetId == 0
        assert defaultProcessorPriorityChanged.targetClassUuid == ""
        assert defaultProcessorPriorityChanged.targetClassName == ""
        assert defaultProcessorPriorityChanged.targetClassId == 0
        assert defaultProcessorPriorityChanged.targetClassCode == 0
        assert defaultProcessorPriorityChanged.eventType == "processorStateEvent"
        assert defaultProcessorPriorityChanged.event == "processor priority changed"
        assert defaultProcessorPriorityChanged.eventCode == 0
        assert defaultProcessorPriorityChanged.eventLevel == 0
        assert defaultProcessorPriorityChanged.classType == "ProcessorPriorityChanged"
        assert defaultProcessorPriorityChanged.className == "ProcessorPriorityChanged"
        assert defaultProcessorPriorityChanged.isConform == True

        with self.assertRaises(ProcessorPriorityChanged):
            raise defaultProcessorPriorityChanged
        with self.assertRaises(ProcessorStateChanged):
            raise defaultProcessorPriorityChanged
        with self.assertRaises(ProcessorStateEvent):
            raise defaultProcessorPriorityChanged
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorPriorityChanged
        with self.assertRaises(SystemComponentPriorityChanged):
            raise defaultProcessorPriorityChanged
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultProcessorPriorityChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultProcessorPriorityChanged
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorPriorityChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorPriorityChanged
        with self.assertRaises(ClassEvent):
            raise defaultProcessorPriorityChanged
        with self.assertRaises(Event):
            raise defaultProcessorPriorityChanged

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
                ProcessorPriorityChanged(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorPriorityChanged.to_dict()
        createdProcessorPriorityChanged = ProcessorPriorityChanged.__init_from_dict__(validDict)
        assert isinstance(createdProcessorPriorityChanged, ProcessorPriorityChanged)
        assert createdProcessorPriorityChanged == self.processorPriorityChanged
        assert createdProcessorPriorityChanged.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorPriorityChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorPriorityChanged.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorPriorityChanged = ProcessorPriorityChanged.__init_from_json__(self.processorPriorityChanged.to_json())
        assert isinstance(createdProcessorPriorityChanged, ProcessorPriorityChanged)
        assert createdProcessorPriorityChanged == self.processorPriorityChanged

        with self.assertRaises(TypeError):
            ProcessorPriorityChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorPriorityChanged.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorPriorityChanged = ProcessorPriorityChanged.__init_from_bytes__(self.processorPriorityChanged.to_bytes())
        assert isinstance(createdProcessorPriorityChanged, ProcessorPriorityChanged)
        assert createdProcessorPriorityChanged == self.processorPriorityChanged

        with self.assertRaises(TypeError):
            ProcessorPriorityChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorPriorityChanged.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorPriorityChanged, attributeName, newValue)
            assert getattr(self.processorPriorityChanged, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorPriorityChanged, attributeName, badValue)
            assert getattr(self.processorPriorityChanged, attributeName) == newValue

            self.processorPriorityChanged.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorPriorityChanged, attributeName, newValue)
            self.processorPriorityChanged.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorPriorityChanged.check_attributes_conformity() == True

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
            value = getattr(self.processorPriorityChanged, attributeName)
            setattr(self.processorPriorityChanged, f"_{attributeName}", badValue)
            assert getattr(self.processorPriorityChanged, f"check_{attributeName}_conformity")() == False
            assert self.processorPriorityChanged.check_attributes_conformity() == False
            assert self.processorPriorityChanged.isConform == False
            assert str(self.processorPriorityChanged) == NOT_CONFORM_TEXT

            setattr(self.processorPriorityChanged, f"_{attributeName}", value)
            assert getattr(self.processorPriorityChanged, f"check_{attributeName}_conformity")() == True
            assert self.processorPriorityChanged.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorPriorityChanged.set_target_from_instance(source) == True
        assert self.processorPriorityChanged.targetId == 55
        assert self.processorPriorityChanged.targetClassUuid == source.uuid
        assert self.processorPriorityChanged.targetClassName == source.className
        assert self.processorPriorityChanged.targetClassId == 12
        assert self.processorPriorityChanged.targetClassCode == 0x120
        assert self.processorPriorityChanged.targetComponentName == source.componentName
        assert self.processorPriorityChanged.targetComponentType == source.componentType
        assert self.processorPriorityChanged.targetSystemId == source.systemId
        assert self.processorPriorityChanged.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorPriorityChanged.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorPriorityChanged.set_target_from_instance(badSource) == False
        assert self.processorPriorityChanged.targetId == 55

        source._componentName = 123
        assert self.processorPriorityChanged.set_target_from_instance(source) == False

        self.processorPriorityChanged.lock()
        assert self.processorPriorityChanged.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorPriorityChanged.set_target_from_component(source) == True
        assert self.processorPriorityChanged.targetId == 55
        assert self.processorPriorityChanged.targetClassUuid == source.uuid
        assert self.processorPriorityChanged.targetClassName == source.className
        assert self.processorPriorityChanged.targetClassId == 12
        assert self.processorPriorityChanged.targetClassCode == 0x120
        assert self.processorPriorityChanged.targetComponentName == source.componentName
        assert self.processorPriorityChanged.targetComponentType == source.componentType
        assert self.processorPriorityChanged.targetSystemId == source.systemId
        assert self.processorPriorityChanged.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorPriorityChanged.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorPriorityChanged.set_target_from_component(badSource) == False
        assert self.processorPriorityChanged.targetId == 55

        source._componentName = 123
        assert self.processorPriorityChanged.set_target_from_component(source) == False

        self.processorPriorityChanged.lock()
        assert self.processorPriorityChanged.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorPriorityChanged.update({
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
        assert self.processorPriorityChanged.stateName == "isActive"
        assert self.processorPriorityChanged.oldState == "old"
        assert self.processorPriorityChanged.newState == "new"
        assert self.processorPriorityChanged.targetProcessorCurrentFrequency == 4200.5
        assert self.processorPriorityChanged.targetProcessorUsagePercentage == 95.5
        assert self.processorPriorityChanged.targetComponentName == "new component"
        assert self.processorPriorityChanged.targetComponentType == "soundCard"
        assert self.processorPriorityChanged.targetSystemId == 8
        assert self.processorPriorityChanged.targetId == 43
        assert self.processorPriorityChanged.targetClassUuid == "new-target-uuid"
        assert self.processorPriorityChanged.targetClassName == "NewTarget"
        assert self.processorPriorityChanged.targetClassId == 11
        assert self.processorPriorityChanged.targetClassCode == 257
        assert self.processorPriorityChanged.description == "updated"

        assert self.processorPriorityChanged.update({"unknownKey": 1}) == False
        assert self.processorPriorityChanged.update("not_a_dict") == False
        assert self.processorPriorityChanged.update({"readOnly": True}) == True
        assert self.processorPriorityChanged.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorPriorityChanged.to_dict()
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
        assert data["checksum"] == self.processorPriorityChanged.checksum
        assert "checksum" not in self.processorPriorityChanged.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorPriorityChanged(readOnly=False)
        assert target.from_dict(self.processorPriorityChanged.to_dict()) == True
        assert target == self.processorPriorityChanged

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorPriorityChanged.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorPriorityChanged.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorPriorityChanged)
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
        assert self.processorPriorityChanged.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorPriorityChanged.uuid == "restored-uuid"
        assert self.processorPriorityChanged.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorPriorityChanged.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorPriorityChanged.checksum
        assert self.processorPriorityChanged.restore_identity({}) == False
        assert self.processorPriorityChanged.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorPriorityChanged.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorPriorityChanged.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorPriorityChanged.clone()
            assert clone.uuid != self.processorPriorityChanged.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorPriorityChanged.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorPriorityChanged = self.build_processorPriorityChanged(readOnly=True)
        assert lockedProcessorPriorityChanged.unlock() == True
        assert lockedProcessorPriorityChanged.instanceVersion == 2
        assert lockedProcessorPriorityChanged.unlock() == False
        assert lockedProcessorPriorityChanged.instanceVersion == 2
