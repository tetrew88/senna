"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorDisabled import *

class Test_processorDisabled_u(unittest.TestCase):
    """
        testing class of the ProcessorDisabled

            attribute:
                processorDisabled: class to test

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

    def build_processorDisabled(self, readOnly: bool = False):
        return ProcessorDisabled(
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
            eventType="processorDisabled",
            event="processor disabled",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorDisabled",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorDisabled",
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
            self.processorDisabled = self.build_processorDisabled()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorDisabled, ProcessorDisabled)
        assert isinstance(self.processorDisabled, ProcessorStateChanged)
        assert isinstance(self.processorDisabled, ProcessorStateEvent)
        assert isinstance(self.processorDisabled, ProcessorEvent)
        assert isinstance(self.processorDisabled, SystemComponentDisabled)
        assert isinstance(self.processorDisabled, SystemComponentStateChanged)
        assert isinstance(self.processorDisabled, SystemComponentStateEvent)
        assert isinstance(self.processorDisabled, SystemComponentEvent)
        assert isinstance(self.processorDisabled, ClassStateEvent)
        assert isinstance(self.processorDisabled, ClassEvent)
        assert isinstance(self.processorDisabled, Event)
        assert isinstance(self.processorDisabled, MainClass)
        assert isinstance(self.processorDisabled, Exception)

        assert self.processorDisabled.id == 1
        assert self.processorDisabled.stateName == "readOnly"
        assert self.processorDisabled.oldState == "False"
        assert self.processorDisabled.newState == "True"
        assert self.processorDisabled.targetProcessorCurrentFrequency == 3600.0
        assert self.processorDisabled.targetProcessorUsagePercentage == 12.5
        assert self.processorDisabled.targetComponentName == "test component"
        assert self.processorDisabled.targetComponentType == "graphicCard"
        assert self.processorDisabled.targetSystemId == 7
        assert self.processorDisabled.targetId == 42
        assert self.processorDisabled.targetClassUuid == "test-target-uuid-1234"
        assert self.processorDisabled.targetClassName == "TestTarget"
        assert self.processorDisabled.targetClassId == 10
        assert self.processorDisabled.targetClassCode == 256
        assert self.processorDisabled.eventType == "processorDisabled"
        assert self.processorDisabled.event == "processor disabled"
        assert self.processorDisabled.classType == "ProcessorDisabled"
        assert self.processorDisabled.className == "ProcessorDisabled"
        assert self.processorDisabled.isConform == True

    def test_creation(self):
        defaultProcessorDisabled = ProcessorDisabled()
        assert defaultProcessorDisabled.id == 0
        assert defaultProcessorDisabled.readOnly == True
        assert defaultProcessorDisabled.stateName == "isActive"
        assert defaultProcessorDisabled.oldState == "True"
        assert defaultProcessorDisabled.newState == "False"
        assert defaultProcessorDisabled.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorDisabled.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorDisabled.targetComponentName == ""
        assert defaultProcessorDisabled.targetComponentType == ""
        assert defaultProcessorDisabled.targetSystemId == 0
        assert defaultProcessorDisabled.targetId == 0
        assert defaultProcessorDisabled.targetClassUuid == ""
        assert defaultProcessorDisabled.targetClassName == ""
        assert defaultProcessorDisabled.targetClassId == 0
        assert defaultProcessorDisabled.targetClassCode == 0
        assert defaultProcessorDisabled.eventType == "processorStateEvent"
        assert defaultProcessorDisabled.event == "processor disabled"
        assert defaultProcessorDisabled.eventCode == 0
        assert defaultProcessorDisabled.eventLevel == 0
        assert defaultProcessorDisabled.classType == "ProcessorDisabled"
        assert defaultProcessorDisabled.className == "ProcessorDisabled"
        assert defaultProcessorDisabled.isConform == True

        with self.assertRaises(ProcessorDisabled):
            raise defaultProcessorDisabled
        with self.assertRaises(ProcessorStateChanged):
            raise defaultProcessorDisabled
        with self.assertRaises(ProcessorStateEvent):
            raise defaultProcessorDisabled
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorDisabled
        with self.assertRaises(SystemComponentDisabled):
            raise defaultProcessorDisabled
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultProcessorDisabled
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultProcessorDisabled
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorDisabled
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorDisabled
        with self.assertRaises(ClassEvent):
            raise defaultProcessorDisabled
        with self.assertRaises(Event):
            raise defaultProcessorDisabled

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
                ProcessorDisabled(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorDisabled.to_dict()
        createdProcessorDisabled = ProcessorDisabled.__init_from_dict__(validDict)
        assert isinstance(createdProcessorDisabled, ProcessorDisabled)
        assert createdProcessorDisabled == self.processorDisabled
        assert createdProcessorDisabled.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorDisabled.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorDisabled.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorDisabled = ProcessorDisabled.__init_from_json__(self.processorDisabled.to_json())
        assert isinstance(createdProcessorDisabled, ProcessorDisabled)
        assert createdProcessorDisabled == self.processorDisabled

        with self.assertRaises(TypeError):
            ProcessorDisabled.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorDisabled.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorDisabled = ProcessorDisabled.__init_from_bytes__(self.processorDisabled.to_bytes())
        assert isinstance(createdProcessorDisabled, ProcessorDisabled)
        assert createdProcessorDisabled == self.processorDisabled

        with self.assertRaises(TypeError):
            ProcessorDisabled.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorDisabled.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorDisabled, attributeName, newValue)
            assert getattr(self.processorDisabled, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorDisabled, attributeName, badValue)
            assert getattr(self.processorDisabled, attributeName) == newValue

            self.processorDisabled.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorDisabled, attributeName, newValue)
            self.processorDisabled.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorDisabled.check_attributes_conformity() == True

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
            value = getattr(self.processorDisabled, attributeName)
            setattr(self.processorDisabled, f"_{attributeName}", badValue)
            assert getattr(self.processorDisabled, f"check_{attributeName}_conformity")() == False
            assert self.processorDisabled.check_attributes_conformity() == False
            assert self.processorDisabled.isConform == False
            assert str(self.processorDisabled) == NOT_CONFORM_TEXT

            setattr(self.processorDisabled, f"_{attributeName}", value)
            assert getattr(self.processorDisabled, f"check_{attributeName}_conformity")() == True
            assert self.processorDisabled.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorDisabled.set_target_from_instance(source) == True
        assert self.processorDisabled.targetId == 55
        assert self.processorDisabled.targetClassUuid == source.uuid
        assert self.processorDisabled.targetClassName == source.className
        assert self.processorDisabled.targetClassId == 12
        assert self.processorDisabled.targetClassCode == 0x120
        assert self.processorDisabled.targetComponentName == source.componentName
        assert self.processorDisabled.targetComponentType == source.componentType
        assert self.processorDisabled.targetSystemId == source.systemId
        assert self.processorDisabled.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorDisabled.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorDisabled.set_target_from_instance(badSource) == False
        assert self.processorDisabled.targetId == 55

        source._componentName = 123
        assert self.processorDisabled.set_target_from_instance(source) == False

        self.processorDisabled.lock()
        assert self.processorDisabled.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorDisabled.set_target_from_component(source) == True
        assert self.processorDisabled.targetId == 55
        assert self.processorDisabled.targetClassUuid == source.uuid
        assert self.processorDisabled.targetClassName == source.className
        assert self.processorDisabled.targetClassId == 12
        assert self.processorDisabled.targetClassCode == 0x120
        assert self.processorDisabled.targetComponentName == source.componentName
        assert self.processorDisabled.targetComponentType == source.componentType
        assert self.processorDisabled.targetSystemId == source.systemId
        assert self.processorDisabled.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorDisabled.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorDisabled.set_target_from_component(badSource) == False
        assert self.processorDisabled.targetId == 55

        source._componentName = 123
        assert self.processorDisabled.set_target_from_component(source) == False

        self.processorDisabled.lock()
        assert self.processorDisabled.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorDisabled.update({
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
        assert self.processorDisabled.stateName == "isActive"
        assert self.processorDisabled.oldState == "old"
        assert self.processorDisabled.newState == "new"
        assert self.processorDisabled.targetProcessorCurrentFrequency == 4200.5
        assert self.processorDisabled.targetProcessorUsagePercentage == 95.5
        assert self.processorDisabled.targetComponentName == "new component"
        assert self.processorDisabled.targetComponentType == "soundCard"
        assert self.processorDisabled.targetSystemId == 8
        assert self.processorDisabled.targetId == 43
        assert self.processorDisabled.targetClassUuid == "new-target-uuid"
        assert self.processorDisabled.targetClassName == "NewTarget"
        assert self.processorDisabled.targetClassId == 11
        assert self.processorDisabled.targetClassCode == 257
        assert self.processorDisabled.description == "updated"

        assert self.processorDisabled.update({"unknownKey": 1}) == False
        assert self.processorDisabled.update("not_a_dict") == False
        assert self.processorDisabled.update({"readOnly": True}) == True
        assert self.processorDisabled.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorDisabled.to_dict()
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
        assert data["checksum"] == self.processorDisabled.checksum
        assert "checksum" not in self.processorDisabled.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorDisabled(readOnly=False)
        assert target.from_dict(self.processorDisabled.to_dict()) == True
        assert target == self.processorDisabled

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorDisabled.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorDisabled.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorDisabled)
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
        assert self.processorDisabled.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorDisabled.uuid == "restored-uuid"
        assert self.processorDisabled.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorDisabled.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorDisabled.checksum
        assert self.processorDisabled.restore_identity({}) == False
        assert self.processorDisabled.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorDisabled.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorDisabled.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorDisabled.clone()
            assert clone.uuid != self.processorDisabled.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorDisabled.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorDisabled = self.build_processorDisabled(readOnly=True)
        assert lockedProcessorDisabled.unlock() == True
        assert lockedProcessorDisabled.instanceVersion == 2
        assert lockedProcessorDisabled.unlock() == False
        assert lockedProcessorDisabled.instanceVersion == 2
