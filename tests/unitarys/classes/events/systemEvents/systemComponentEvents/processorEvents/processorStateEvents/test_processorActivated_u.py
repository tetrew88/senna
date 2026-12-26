"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorActivated import *

class Test_processorActivated_u(unittest.TestCase):
    """
        testing class of the ProcessorActivated

            attribute:
                processorActivated: class to test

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

    def build_processorActivated(self, readOnly: bool = False):
        return ProcessorActivated(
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
            eventType="processorActivated",
            event="processor activated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorActivated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorActivated",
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
            self.processorActivated = self.build_processorActivated()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorActivated, ProcessorActivated)
        assert isinstance(self.processorActivated, ProcessorStateChanged)
        assert isinstance(self.processorActivated, ProcessorStateEvent)
        assert isinstance(self.processorActivated, ProcessorEvent)
        assert isinstance(self.processorActivated, SystemComponentActivated)
        assert isinstance(self.processorActivated, SystemComponentStateChanged)
        assert isinstance(self.processorActivated, SystemComponentStateEvent)
        assert isinstance(self.processorActivated, SystemComponentEvent)
        assert isinstance(self.processorActivated, ClassStateEvent)
        assert isinstance(self.processorActivated, ClassEvent)
        assert isinstance(self.processorActivated, Event)
        assert isinstance(self.processorActivated, MainClass)
        assert isinstance(self.processorActivated, Exception)

        assert self.processorActivated.id == 1
        assert self.processorActivated.stateName == "readOnly"
        assert self.processorActivated.oldState == "False"
        assert self.processorActivated.newState == "True"
        assert self.processorActivated.targetProcessorCurrentFrequency == 3600.0
        assert self.processorActivated.targetProcessorUsagePercentage == 12.5
        assert self.processorActivated.targetComponentName == "test component"
        assert self.processorActivated.targetComponentType == "graphicCard"
        assert self.processorActivated.targetSystemId == 7
        assert self.processorActivated.targetId == 42
        assert self.processorActivated.targetClassUuid == "test-target-uuid-1234"
        assert self.processorActivated.targetClassName == "TestTarget"
        assert self.processorActivated.targetClassId == 10
        assert self.processorActivated.targetClassCode == 256
        assert self.processorActivated.eventType == "processorActivated"
        assert self.processorActivated.event == "processor activated"
        assert self.processorActivated.classType == "ProcessorActivated"
        assert self.processorActivated.className == "ProcessorActivated"
        assert self.processorActivated.isConform == True

    def test_creation(self):
        defaultProcessorActivated = ProcessorActivated()
        assert defaultProcessorActivated.id == 0
        assert defaultProcessorActivated.readOnly == True
        assert defaultProcessorActivated.stateName == "isActive"
        assert defaultProcessorActivated.oldState == "False"
        assert defaultProcessorActivated.newState == "True"
        assert defaultProcessorActivated.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorActivated.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorActivated.targetComponentName == ""
        assert defaultProcessorActivated.targetComponentType == ""
        assert defaultProcessorActivated.targetSystemId == 0
        assert defaultProcessorActivated.targetId == 0
        assert defaultProcessorActivated.targetClassUuid == ""
        assert defaultProcessorActivated.targetClassName == ""
        assert defaultProcessorActivated.targetClassId == 0
        assert defaultProcessorActivated.targetClassCode == 0
        assert defaultProcessorActivated.eventType == "processorStateEvent"
        assert defaultProcessorActivated.event == "processor activated"
        assert defaultProcessorActivated.eventCode == 0
        assert defaultProcessorActivated.eventLevel == 0
        assert defaultProcessorActivated.classType == "ProcessorActivated"
        assert defaultProcessorActivated.className == "ProcessorActivated"
        assert defaultProcessorActivated.isConform == True

        with self.assertRaises(ProcessorActivated):
            raise defaultProcessorActivated
        with self.assertRaises(ProcessorStateChanged):
            raise defaultProcessorActivated
        with self.assertRaises(ProcessorStateEvent):
            raise defaultProcessorActivated
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorActivated
        with self.assertRaises(SystemComponentActivated):
            raise defaultProcessorActivated
        with self.assertRaises(SystemComponentStateChanged):
            raise defaultProcessorActivated
        with self.assertRaises(SystemComponentStateEvent):
            raise defaultProcessorActivated
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorActivated
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorActivated
        with self.assertRaises(ClassEvent):
            raise defaultProcessorActivated
        with self.assertRaises(Event):
            raise defaultProcessorActivated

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
                ProcessorActivated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorActivated.to_dict()
        createdProcessorActivated = ProcessorActivated.__init_from_dict__(validDict)
        assert isinstance(createdProcessorActivated, ProcessorActivated)
        assert createdProcessorActivated == self.processorActivated
        assert createdProcessorActivated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorActivated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorActivated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorActivated = ProcessorActivated.__init_from_json__(self.processorActivated.to_json())
        assert isinstance(createdProcessorActivated, ProcessorActivated)
        assert createdProcessorActivated == self.processorActivated

        with self.assertRaises(TypeError):
            ProcessorActivated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorActivated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorActivated = ProcessorActivated.__init_from_bytes__(self.processorActivated.to_bytes())
        assert isinstance(createdProcessorActivated, ProcessorActivated)
        assert createdProcessorActivated == self.processorActivated

        with self.assertRaises(TypeError):
            ProcessorActivated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorActivated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorActivated, attributeName, newValue)
            assert getattr(self.processorActivated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorActivated, attributeName, badValue)
            assert getattr(self.processorActivated, attributeName) == newValue

            self.processorActivated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorActivated, attributeName, newValue)
            self.processorActivated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorActivated.check_attributes_conformity() == True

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
            value = getattr(self.processorActivated, attributeName)
            setattr(self.processorActivated, f"_{attributeName}", badValue)
            assert getattr(self.processorActivated, f"check_{attributeName}_conformity")() == False
            assert self.processorActivated.check_attributes_conformity() == False
            assert self.processorActivated.isConform == False
            assert str(self.processorActivated) == NOT_CONFORM_TEXT

            setattr(self.processorActivated, f"_{attributeName}", value)
            assert getattr(self.processorActivated, f"check_{attributeName}_conformity")() == True
            assert self.processorActivated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorActivated.set_target_from_instance(source) == True
        assert self.processorActivated.targetId == 55
        assert self.processorActivated.targetClassUuid == source.uuid
        assert self.processorActivated.targetClassName == source.className
        assert self.processorActivated.targetClassId == 12
        assert self.processorActivated.targetClassCode == 0x120
        assert self.processorActivated.targetComponentName == source.componentName
        assert self.processorActivated.targetComponentType == source.componentType
        assert self.processorActivated.targetSystemId == source.systemId
        assert self.processorActivated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorActivated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorActivated.set_target_from_instance(badSource) == False
        assert self.processorActivated.targetId == 55

        source._componentName = 123
        assert self.processorActivated.set_target_from_instance(source) == False

        self.processorActivated.lock()
        assert self.processorActivated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorActivated.set_target_from_component(source) == True
        assert self.processorActivated.targetId == 55
        assert self.processorActivated.targetClassUuid == source.uuid
        assert self.processorActivated.targetClassName == source.className
        assert self.processorActivated.targetClassId == 12
        assert self.processorActivated.targetClassCode == 0x120
        assert self.processorActivated.targetComponentName == source.componentName
        assert self.processorActivated.targetComponentType == source.componentType
        assert self.processorActivated.targetSystemId == source.systemId
        assert self.processorActivated.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorActivated.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorActivated.set_target_from_component(badSource) == False
        assert self.processorActivated.targetId == 55

        source._componentName = 123
        assert self.processorActivated.set_target_from_component(source) == False

        self.processorActivated.lock()
        assert self.processorActivated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorActivated.update({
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
        assert self.processorActivated.stateName == "isActive"
        assert self.processorActivated.oldState == "old"
        assert self.processorActivated.newState == "new"
        assert self.processorActivated.targetProcessorCurrentFrequency == 4200.5
        assert self.processorActivated.targetProcessorUsagePercentage == 95.5
        assert self.processorActivated.targetComponentName == "new component"
        assert self.processorActivated.targetComponentType == "soundCard"
        assert self.processorActivated.targetSystemId == 8
        assert self.processorActivated.targetId == 43
        assert self.processorActivated.targetClassUuid == "new-target-uuid"
        assert self.processorActivated.targetClassName == "NewTarget"
        assert self.processorActivated.targetClassId == 11
        assert self.processorActivated.targetClassCode == 257
        assert self.processorActivated.description == "updated"

        assert self.processorActivated.update({"unknownKey": 1}) == False
        assert self.processorActivated.update("not_a_dict") == False
        assert self.processorActivated.update({"readOnly": True}) == True
        assert self.processorActivated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorActivated.to_dict()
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
        assert data["checksum"] == self.processorActivated.checksum
        assert "checksum" not in self.processorActivated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorActivated(readOnly=False)
        assert target.from_dict(self.processorActivated.to_dict()) == True
        assert target == self.processorActivated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorActivated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorActivated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorActivated)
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
        assert self.processorActivated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorActivated.uuid == "restored-uuid"
        assert self.processorActivated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorActivated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorActivated.checksum
        assert self.processorActivated.restore_identity({}) == False
        assert self.processorActivated.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorActivated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorActivated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorActivated.clone()
            assert clone.uuid != self.processorActivated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorActivated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorActivated = self.build_processorActivated(readOnly=True)
        assert lockedProcessorActivated.unlock() == True
        assert lockedProcessorActivated.instanceVersion == 2
        assert lockedProcessorActivated.unlock() == False
        assert lockedProcessorActivated.instanceVersion == 2
