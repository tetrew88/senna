"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorConformityChecked import *

class Test_processorConformityChecked_u(unittest.TestCase):
    """
        testing class of the ProcessorConformityChecked

            attribute:
                processorConformityChecked: class to test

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

    def build_processorConformityChecked(self, readOnly: bool = False):
        return ProcessorConformityChecked(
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
            eventType="processorConformityChecked",
            event="processor conformity checked",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorConformityChecked",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorConformityChecked",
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
            self.processorConformityChecked = self.build_processorConformityChecked()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorConformityChecked, ProcessorConformityChecked)
        assert isinstance(self.processorConformityChecked, ProcessorStateChanged)
        assert isinstance(self.processorConformityChecked, ProcessorStateEvent)
        assert isinstance(self.processorConformityChecked, ProcessorEvent)
        assert isinstance(self.processorConformityChecked, SystemComponentConformityChecked)
        assert isinstance(self.processorConformityChecked, SystemComponentStateChanged)
        assert isinstance(self.processorConformityChecked, SystemComponentStateEvent)
        assert isinstance(self.processorConformityChecked, SystemComponentEvent)
        assert isinstance(self.processorConformityChecked, ClassStateEvent)
        assert isinstance(self.processorConformityChecked, ClassEvent)
        assert isinstance(self.processorConformityChecked, Event)
        assert isinstance(self.processorConformityChecked, MainClass)
        assert isinstance(self.processorConformityChecked, Exception)

        assert self.processorConformityChecked.id == 1
        assert self.processorConformityChecked.stateName == "readOnly"
        assert self.processorConformityChecked.oldState == "False"
        assert self.processorConformityChecked.newState == "True"
        assert self.processorConformityChecked.targetProcessorCurrentFrequency == 3600.0
        assert self.processorConformityChecked.targetProcessorUsagePercentage == 12.5
        assert self.processorConformityChecked.targetComponentName == "test component"
        assert self.processorConformityChecked.targetComponentType == "graphicCard"
        assert self.processorConformityChecked.targetSystemId == 7
        assert self.processorConformityChecked.targetId == 42
        assert self.processorConformityChecked.targetClassUuid == "test-target-uuid-1234"
        assert self.processorConformityChecked.targetClassName == "TestTarget"
        assert self.processorConformityChecked.targetClassId == 10
        assert self.processorConformityChecked.targetClassCode == 256
        assert self.processorConformityChecked.eventType == "processorConformityChecked"
        assert self.processorConformityChecked.event == "processor conformity checked"
        assert self.processorConformityChecked.classType == "ProcessorConformityChecked"
        assert self.processorConformityChecked.className == "ProcessorConformityChecked"
        assert self.processorConformityChecked.isConform == True

    def test_creation(self):
        defaultProcessorConformityChecked = ProcessorConformityChecked()
        assert defaultProcessorConformityChecked.id == 0
        assert defaultProcessorConformityChecked.readOnly == True
        assert defaultProcessorConformityChecked.stateName == "isConform"
        assert defaultProcessorConformityChecked.oldState == "False"
        assert defaultProcessorConformityChecked.newState == "True"
        assert defaultProcessorConformityChecked.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorConformityChecked.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorConformityChecked.targetComponentName == ""
        assert defaultProcessorConformityChecked.targetComponentType == ""
        assert defaultProcessorConformityChecked.targetSystemId == 0
        assert defaultProcessorConformityChecked.targetId == 0
        assert defaultProcessorConformityChecked.targetClassUuid == ""
        assert defaultProcessorConformityChecked.targetClassName == ""
        assert defaultProcessorConformityChecked.targetClassId == 0
        assert defaultProcessorConformityChecked.targetClassCode == 0
        assert defaultProcessorConformityChecked.eventType == "processorStateEvent"
        assert defaultProcessorConformityChecked.event == "processor conformity checked"
        assert defaultProcessorConformityChecked.eventCode == 0
        assert defaultProcessorConformityChecked.eventLevel == 0
        assert defaultProcessorConformityChecked.classType == "ProcessorConformityChecked"
        assert defaultProcessorConformityChecked.className == "ProcessorConformityChecked"
        assert defaultProcessorConformityChecked.isConform == True

        with self.assertRaises(ProcessorConformityChecked):
            raise defaultProcessorConformityChecked
        with self.assertRaises(ProcessorStateChanged):
            raise defaultProcessorConformityChecked
        with self.assertRaises(ProcessorStateEvent):
            raise defaultProcessorConformityChecked
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorConformityChecked
        with self.assertRaises(SystemComponentConformityChecked):
            raise defaultProcessorConformityChecked
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultProcessorConformityChecked
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultProcessorConformityChecked
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorConformityChecked
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorConformityChecked
        with self.assertRaises(ClassEvent):
            raise defaultProcessorConformityChecked
        with self.assertRaises(Event):
            raise defaultProcessorConformityChecked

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
                ProcessorConformityChecked(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorConformityChecked.to_dict()
        createdProcessorConformityChecked = ProcessorConformityChecked.__init_from_dict__(validDict)
        assert isinstance(createdProcessorConformityChecked, ProcessorConformityChecked)
        assert createdProcessorConformityChecked == self.processorConformityChecked
        assert createdProcessorConformityChecked.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorConformityChecked.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorConformityChecked.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorConformityChecked = ProcessorConformityChecked.__init_from_json__(self.processorConformityChecked.to_json())
        assert isinstance(createdProcessorConformityChecked, ProcessorConformityChecked)
        assert createdProcessorConformityChecked == self.processorConformityChecked

        with self.assertRaises(TypeError):
            ProcessorConformityChecked.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorConformityChecked.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorConformityChecked = ProcessorConformityChecked.__init_from_bytes__(self.processorConformityChecked.to_bytes())
        assert isinstance(createdProcessorConformityChecked, ProcessorConformityChecked)
        assert createdProcessorConformityChecked == self.processorConformityChecked

        with self.assertRaises(TypeError):
            ProcessorConformityChecked.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorConformityChecked.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorConformityChecked, attributeName, newValue)
            assert getattr(self.processorConformityChecked, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorConformityChecked, attributeName, badValue)
            assert getattr(self.processorConformityChecked, attributeName) == newValue

            self.processorConformityChecked.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorConformityChecked, attributeName, newValue)
            self.processorConformityChecked.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorConformityChecked.check_attributes_conformity() == True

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
            value = getattr(self.processorConformityChecked, attributeName)
            setattr(self.processorConformityChecked, f"_{attributeName}", badValue)
            assert getattr(self.processorConformityChecked, f"check_{attributeName}_conformity")() == False
            assert self.processorConformityChecked.check_attributes_conformity() == False
            assert self.processorConformityChecked.isConform == False
            assert str(self.processorConformityChecked) == NOT_CONFORM_TEXT

            setattr(self.processorConformityChecked, f"_{attributeName}", value)
            assert getattr(self.processorConformityChecked, f"check_{attributeName}_conformity")() == True
            assert self.processorConformityChecked.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorConformityChecked.set_target_from_instance(source) == True
        assert self.processorConformityChecked.targetId == 55
        assert self.processorConformityChecked.targetClassUuid == source.uuid
        assert self.processorConformityChecked.targetClassName == source.className
        assert self.processorConformityChecked.targetClassId == 12
        assert self.processorConformityChecked.targetClassCode == 0x120
        assert self.processorConformityChecked.targetComponentName == source.componentName
        assert self.processorConformityChecked.targetComponentType == source.componentType
        assert self.processorConformityChecked.targetSystemId == source.systemId
        assert self.processorConformityChecked.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorConformityChecked.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorConformityChecked.set_target_from_instance(badSource) == False
        assert self.processorConformityChecked.targetId == 55

        source._componentName = 123
        assert self.processorConformityChecked.set_target_from_instance(source) == False

        self.processorConformityChecked.lock()
        assert self.processorConformityChecked.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorConformityChecked.set_target_from_component(source) == True
        assert self.processorConformityChecked.targetId == 55
        assert self.processorConformityChecked.targetClassUuid == source.uuid
        assert self.processorConformityChecked.targetClassName == source.className
        assert self.processorConformityChecked.targetClassId == 12
        assert self.processorConformityChecked.targetClassCode == 0x120
        assert self.processorConformityChecked.targetComponentName == source.componentName
        assert self.processorConformityChecked.targetComponentType == source.componentType
        assert self.processorConformityChecked.targetSystemId == source.systemId
        assert self.processorConformityChecked.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorConformityChecked.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorConformityChecked.set_target_from_component(badSource) == False
        assert self.processorConformityChecked.targetId == 55

        source._componentName = 123
        assert self.processorConformityChecked.set_target_from_component(source) == False

        self.processorConformityChecked.lock()
        assert self.processorConformityChecked.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorConformityChecked.update({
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
        assert self.processorConformityChecked.stateName == "isActive"
        assert self.processorConformityChecked.oldState == "old"
        assert self.processorConformityChecked.newState == "new"
        assert self.processorConformityChecked.targetProcessorCurrentFrequency == 4200.5
        assert self.processorConformityChecked.targetProcessorUsagePercentage == 95.5
        assert self.processorConformityChecked.targetComponentName == "new component"
        assert self.processorConformityChecked.targetComponentType == "soundCard"
        assert self.processorConformityChecked.targetSystemId == 8
        assert self.processorConformityChecked.targetId == 43
        assert self.processorConformityChecked.targetClassUuid == "new-target-uuid"
        assert self.processorConformityChecked.targetClassName == "NewTarget"
        assert self.processorConformityChecked.targetClassId == 11
        assert self.processorConformityChecked.targetClassCode == 257
        assert self.processorConformityChecked.description == "updated"

        assert self.processorConformityChecked.update({"unknownKey": 1}) == False
        assert self.processorConformityChecked.update("not_a_dict") == False
        assert self.processorConformityChecked.update({"readOnly": True}) == True
        assert self.processorConformityChecked.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorConformityChecked.to_dict()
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
        assert data["checksum"] == self.processorConformityChecked.checksum
        assert "checksum" not in self.processorConformityChecked.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorConformityChecked(readOnly=False)
        assert target.from_dict(self.processorConformityChecked.to_dict()) == True
        assert target == self.processorConformityChecked

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorConformityChecked.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorConformityChecked.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorConformityChecked)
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
        assert self.processorConformityChecked.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorConformityChecked.uuid == "restored-uuid"
        assert self.processorConformityChecked.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorConformityChecked.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorConformityChecked.checksum
        assert self.processorConformityChecked.restore_identity({}) == False
        assert self.processorConformityChecked.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorConformityChecked.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorConformityChecked.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorConformityChecked.clone()
            assert clone.uuid != self.processorConformityChecked.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorConformityChecked.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorConformityChecked = self.build_processorConformityChecked(readOnly=True)
        assert lockedProcessorConformityChecked.unlock() == True
        assert lockedProcessorConformityChecked.instanceVersion == 2
        assert lockedProcessorConformityChecked.unlock() == False
        assert lockedProcessorConformityChecked.instanceVersion == 2
