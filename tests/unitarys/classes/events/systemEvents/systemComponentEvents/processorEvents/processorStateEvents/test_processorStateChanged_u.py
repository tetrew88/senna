"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorStateChanged import *

class Test_processorStateChanged_u(unittest.TestCase):
    """
        testing class of the ProcessorStateChanged

            attribute:
                processorStateChanged: class to test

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

    def build_processorStateChanged(self, readOnly: bool = False):
        return ProcessorStateChanged(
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
            eventType="processorStateChanged",
            event="processor state changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorStateChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorStateChanged",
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
            self.processorStateChanged = self.build_processorStateChanged()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorStateChanged, ProcessorStateChanged)
        assert isinstance(self.processorStateChanged, ProcessorStateEvent)
        assert isinstance(self.processorStateChanged, ProcessorEvent)
        assert isinstance(self.processorStateChanged, SystemComponentStateChanged)
        assert isinstance(self.processorStateChanged, SystemComponentStateEvent)
        assert isinstance(self.processorStateChanged, SystemComponentEvent)
        assert isinstance(self.processorStateChanged, ClassStateEvent)
        assert isinstance(self.processorStateChanged, ClassEvent)
        assert isinstance(self.processorStateChanged, Event)
        assert isinstance(self.processorStateChanged, MainClass)
        assert isinstance(self.processorStateChanged, Exception)

        assert self.processorStateChanged.id == 1
        assert self.processorStateChanged.stateName == "readOnly"
        assert self.processorStateChanged.oldState == "False"
        assert self.processorStateChanged.newState == "True"
        assert self.processorStateChanged.targetProcessorCurrentFrequency == 3600.0
        assert self.processorStateChanged.targetProcessorUsagePercentage == 12.5
        assert self.processorStateChanged.targetComponentName == "test component"
        assert self.processorStateChanged.targetComponentType == "graphicCard"
        assert self.processorStateChanged.targetSystemId == 7
        assert self.processorStateChanged.targetId == 42
        assert self.processorStateChanged.targetClassUuid == "test-target-uuid-1234"
        assert self.processorStateChanged.targetClassName == "TestTarget"
        assert self.processorStateChanged.targetClassId == 10
        assert self.processorStateChanged.targetClassCode == 256
        assert self.processorStateChanged.eventType == "processorStateChanged"
        assert self.processorStateChanged.event == "processor state changed"
        assert self.processorStateChanged.classType == "ProcessorStateChanged"
        assert self.processorStateChanged.className == "ProcessorStateChanged"
        assert self.processorStateChanged.isConform == True

    def test_creation(self):
        defaultProcessorStateChanged = ProcessorStateChanged()
        assert defaultProcessorStateChanged.id == 0
        assert defaultProcessorStateChanged.readOnly == True
        assert defaultProcessorStateChanged.stateName == ""
        assert defaultProcessorStateChanged.oldState == ""
        assert defaultProcessorStateChanged.newState == ""
        assert defaultProcessorStateChanged.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorStateChanged.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorStateChanged.targetComponentName == ""
        assert defaultProcessorStateChanged.targetComponentType == ""
        assert defaultProcessorStateChanged.targetSystemId == 0
        assert defaultProcessorStateChanged.targetId == 0
        assert defaultProcessorStateChanged.targetClassUuid == ""
        assert defaultProcessorStateChanged.targetClassName == ""
        assert defaultProcessorStateChanged.targetClassId == 0
        assert defaultProcessorStateChanged.targetClassCode == 0
        assert defaultProcessorStateChanged.eventType == "processorStateEvent"
        assert defaultProcessorStateChanged.event == "processor state changed"
        assert defaultProcessorStateChanged.eventCode == 0
        assert defaultProcessorStateChanged.eventLevel == 0
        assert defaultProcessorStateChanged.classType == "ProcessorStateChanged"
        assert defaultProcessorStateChanged.className == "ProcessorStateChanged"
        assert defaultProcessorStateChanged.isConform == True

        with self.assertRaises(ProcessorStateChanged):
            raise defaultProcessorStateChanged
        with self.assertRaises(ProcessorStateEvent):
            raise defaultProcessorStateChanged
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorStateChanged
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultProcessorStateChanged
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultProcessorStateChanged
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorStateChanged
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorStateChanged
        with self.assertRaises(ClassEvent):
            raise defaultProcessorStateChanged
        with self.assertRaises(Event):
            raise defaultProcessorStateChanged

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
                ProcessorStateChanged(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorStateChanged.to_dict()
        createdProcessorStateChanged = ProcessorStateChanged.__init_from_dict__(validDict)
        assert isinstance(createdProcessorStateChanged, ProcessorStateChanged)
        assert createdProcessorStateChanged == self.processorStateChanged
        assert createdProcessorStateChanged.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorStateChanged.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorStateChanged.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorStateChanged = ProcessorStateChanged.__init_from_json__(self.processorStateChanged.to_json())
        assert isinstance(createdProcessorStateChanged, ProcessorStateChanged)
        assert createdProcessorStateChanged == self.processorStateChanged

        with self.assertRaises(TypeError):
            ProcessorStateChanged.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorStateChanged.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorStateChanged = ProcessorStateChanged.__init_from_bytes__(self.processorStateChanged.to_bytes())
        assert isinstance(createdProcessorStateChanged, ProcessorStateChanged)
        assert createdProcessorStateChanged == self.processorStateChanged

        with self.assertRaises(TypeError):
            ProcessorStateChanged.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorStateChanged.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorStateChanged, attributeName, newValue)
            assert getattr(self.processorStateChanged, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorStateChanged, attributeName, badValue)
            assert getattr(self.processorStateChanged, attributeName) == newValue

            self.processorStateChanged.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorStateChanged, attributeName, newValue)
            self.processorStateChanged.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorStateChanged.check_attributes_conformity() == True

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
            value = getattr(self.processorStateChanged, attributeName)
            setattr(self.processorStateChanged, f"_{attributeName}", badValue)
            assert getattr(self.processorStateChanged, f"check_{attributeName}_conformity")() == False
            assert self.processorStateChanged.check_attributes_conformity() == False
            assert self.processorStateChanged.isConform == False
            assert str(self.processorStateChanged) == NOT_CONFORM_TEXT

            setattr(self.processorStateChanged, f"_{attributeName}", value)
            assert getattr(self.processorStateChanged, f"check_{attributeName}_conformity")() == True
            assert self.processorStateChanged.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorStateChanged.set_target_from_instance(source) == True
        assert self.processorStateChanged.targetId == 55
        assert self.processorStateChanged.targetClassUuid == source.uuid
        assert self.processorStateChanged.targetClassName == source.className
        assert self.processorStateChanged.targetClassId == 12
        assert self.processorStateChanged.targetClassCode == 0x120
        assert self.processorStateChanged.targetComponentName == source.componentName
        assert self.processorStateChanged.targetComponentType == source.componentType
        assert self.processorStateChanged.targetSystemId == source.systemId
        assert self.processorStateChanged.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorStateChanged.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorStateChanged.set_target_from_instance(badSource) == False
        assert self.processorStateChanged.targetId == 55

        source._componentName = 123
        assert self.processorStateChanged.set_target_from_instance(source) == False

        self.processorStateChanged.lock()
        assert self.processorStateChanged.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorStateChanged.set_target_from_component(source) == True
        assert self.processorStateChanged.targetId == 55
        assert self.processorStateChanged.targetClassUuid == source.uuid
        assert self.processorStateChanged.targetClassName == source.className
        assert self.processorStateChanged.targetClassId == 12
        assert self.processorStateChanged.targetClassCode == 0x120
        assert self.processorStateChanged.targetComponentName == source.componentName
        assert self.processorStateChanged.targetComponentType == source.componentType
        assert self.processorStateChanged.targetSystemId == source.systemId
        assert self.processorStateChanged.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorStateChanged.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorStateChanged.set_target_from_component(badSource) == False
        assert self.processorStateChanged.targetId == 55

        source._componentName = 123
        assert self.processorStateChanged.set_target_from_component(source) == False

        self.processorStateChanged.lock()
        assert self.processorStateChanged.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorStateChanged.update({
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
        assert self.processorStateChanged.stateName == "isActive"
        assert self.processorStateChanged.oldState == "old"
        assert self.processorStateChanged.newState == "new"
        assert self.processorStateChanged.targetProcessorCurrentFrequency == 4200.5
        assert self.processorStateChanged.targetProcessorUsagePercentage == 95.5
        assert self.processorStateChanged.targetComponentName == "new component"
        assert self.processorStateChanged.targetComponentType == "soundCard"
        assert self.processorStateChanged.targetSystemId == 8
        assert self.processorStateChanged.targetId == 43
        assert self.processorStateChanged.targetClassUuid == "new-target-uuid"
        assert self.processorStateChanged.targetClassName == "NewTarget"
        assert self.processorStateChanged.targetClassId == 11
        assert self.processorStateChanged.targetClassCode == 257
        assert self.processorStateChanged.description == "updated"

        assert self.processorStateChanged.update({"unknownKey": 1}) == False
        assert self.processorStateChanged.update("not_a_dict") == False
        assert self.processorStateChanged.update({"readOnly": True}) == True
        assert self.processorStateChanged.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorStateChanged.to_dict()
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
        assert data["checksum"] == self.processorStateChanged.checksum
        assert "checksum" not in self.processorStateChanged.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorStateChanged(readOnly=False)
        assert target.from_dict(self.processorStateChanged.to_dict()) == True
        assert target == self.processorStateChanged

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorStateChanged.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorStateChanged.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorStateChanged)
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
        assert self.processorStateChanged.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorStateChanged.uuid == "restored-uuid"
        assert self.processorStateChanged.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorStateChanged.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorStateChanged.checksum
        assert self.processorStateChanged.restore_identity({}) == False
        assert self.processorStateChanged.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorStateChanged.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorStateChanged.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorStateChanged.clone()
            assert clone.uuid != self.processorStateChanged.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorStateChanged.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorStateChanged = self.build_processorStateChanged(readOnly=True)
        assert lockedProcessorStateChanged.unlock() == True
        assert lockedProcessorStateChanged.instanceVersion == 2
        assert lockedProcessorStateChanged.unlock() == False
        assert lockedProcessorStateChanged.instanceVersion == 2
