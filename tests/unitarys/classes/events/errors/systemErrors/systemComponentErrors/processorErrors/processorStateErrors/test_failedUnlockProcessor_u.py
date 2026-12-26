"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedUnlockProcessor import *

class Test_failedUnlockProcessor_u(unittest.TestCase):
    """
        testing class of the FailedUnlockProcessor

            attribute:
                failedUnlockProcessor: class to test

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

    def build_failedUnlockProcessor(self, readOnly: bool = False):
        return FailedUnlockProcessor(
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
            eventType="failedUnlockProcessor",
            event="failed unlock processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnlockProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnlockProcessor",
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
            self.failedUnlockProcessor = self.build_failedUnlockProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUnlockProcessor, FailedUnlockProcessor)
        assert isinstance(self.failedUnlockProcessor, ProcessorStateError)
        assert isinstance(self.failedUnlockProcessor, ProcessorError)
        assert isinstance(self.failedUnlockProcessor, ProcessorEvent)
        assert isinstance(self.failedUnlockProcessor, FailedUnlockSystemComponent)
        assert isinstance(self.failedUnlockProcessor, SystemComponentStateError)
        assert isinstance(self.failedUnlockProcessor, SystemComponentError)
        assert isinstance(self.failedUnlockProcessor, SystemComponentEvent)
        assert isinstance(self.failedUnlockProcessor, ClassStateError)
        assert isinstance(self.failedUnlockProcessor, ClassStateEvent)
        assert isinstance(self.failedUnlockProcessor, ClassError)
        assert isinstance(self.failedUnlockProcessor, ClassEvent)
        assert isinstance(self.failedUnlockProcessor, Error)
        assert isinstance(self.failedUnlockProcessor, Event)
        assert isinstance(self.failedUnlockProcessor, MainClass)
        assert isinstance(self.failedUnlockProcessor, Exception)

        assert self.failedUnlockProcessor.id == 1
        assert self.failedUnlockProcessor.stateName == "readOnly"
        assert self.failedUnlockProcessor.oldState == "False"
        assert self.failedUnlockProcessor.newState == "True"
        assert self.failedUnlockProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedUnlockProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedUnlockProcessor.targetComponentName == "test component"
        assert self.failedUnlockProcessor.targetComponentType == "graphicCard"
        assert self.failedUnlockProcessor.targetSystemId == 7
        assert self.failedUnlockProcessor.targetId == 42
        assert self.failedUnlockProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUnlockProcessor.targetClassName == "TestTarget"
        assert self.failedUnlockProcessor.targetClassId == 10
        assert self.failedUnlockProcessor.targetClassCode == 256
        assert self.failedUnlockProcessor.eventType == "failedUnlockProcessor"
        assert self.failedUnlockProcessor.event == "failed unlock processor"
        assert self.failedUnlockProcessor.classType == "FailedUnlockProcessor"
        assert self.failedUnlockProcessor.className == "FailedUnlockProcessor"
        assert self.failedUnlockProcessor.isConform == True

    def test_creation(self):
        defaultFailedUnlockProcessor = FailedUnlockProcessor()
        assert defaultFailedUnlockProcessor.id == 0
        assert defaultFailedUnlockProcessor.readOnly == True
        assert defaultFailedUnlockProcessor.stateName == "readOnly"
        assert defaultFailedUnlockProcessor.oldState == "True"
        assert defaultFailedUnlockProcessor.newState == "False"
        assert defaultFailedUnlockProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedUnlockProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedUnlockProcessor.targetComponentName == ""
        assert defaultFailedUnlockProcessor.targetComponentType == ""
        assert defaultFailedUnlockProcessor.targetSystemId == 0
        assert defaultFailedUnlockProcessor.targetId == 0
        assert defaultFailedUnlockProcessor.targetClassUuid == ""
        assert defaultFailedUnlockProcessor.targetClassName == ""
        assert defaultFailedUnlockProcessor.targetClassId == 0
        assert defaultFailedUnlockProcessor.targetClassCode == 0
        assert defaultFailedUnlockProcessor.eventType == "processorStateError"
        assert defaultFailedUnlockProcessor.event == "failed unlock processor"
        assert defaultFailedUnlockProcessor.eventCode == 500
        assert defaultFailedUnlockProcessor.eventLevel == 2
        assert defaultFailedUnlockProcessor.classType == "FailedUnlockProcessor"
        assert defaultFailedUnlockProcessor.className == "FailedUnlockProcessor"
        assert defaultFailedUnlockProcessor.isConform == True

        with self.assertRaises(FailedUnlockProcessor):
            raise defaultFailedUnlockProcessor
        with self.assertRaises(ProcessorStateError):
            raise defaultFailedUnlockProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedUnlockProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedUnlockProcessor
        with self.assertRaises(FailedUnlockSystemComponent):
            raise defaultFailedUnlockProcessor
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedUnlockProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUnlockProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUnlockProcessor
        with self.assertRaises(ClassStateError):
            raise defaultFailedUnlockProcessor
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedUnlockProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedUnlockProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedUnlockProcessor
        with self.assertRaises(Error):
            raise defaultFailedUnlockProcessor
        with self.assertRaises(Event):
            raise defaultFailedUnlockProcessor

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
                FailedUnlockProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUnlockProcessor.to_dict()
        createdFailedUnlockProcessor = FailedUnlockProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedUnlockProcessor, FailedUnlockProcessor)
        assert createdFailedUnlockProcessor == self.failedUnlockProcessor
        assert createdFailedUnlockProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUnlockProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUnlockProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUnlockProcessor = FailedUnlockProcessor.__init_from_json__(self.failedUnlockProcessor.to_json())
        assert isinstance(createdFailedUnlockProcessor, FailedUnlockProcessor)
        assert createdFailedUnlockProcessor == self.failedUnlockProcessor

        with self.assertRaises(TypeError):
            FailedUnlockProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUnlockProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUnlockProcessor = FailedUnlockProcessor.__init_from_bytes__(self.failedUnlockProcessor.to_bytes())
        assert isinstance(createdFailedUnlockProcessor, FailedUnlockProcessor)
        assert createdFailedUnlockProcessor == self.failedUnlockProcessor

        with self.assertRaises(TypeError):
            FailedUnlockProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUnlockProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUnlockProcessor, attributeName, newValue)
            assert getattr(self.failedUnlockProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUnlockProcessor, attributeName, badValue)
            assert getattr(self.failedUnlockProcessor, attributeName) == newValue

            self.failedUnlockProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUnlockProcessor, attributeName, newValue)
            self.failedUnlockProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUnlockProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedUnlockProcessor, attributeName)
            setattr(self.failedUnlockProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedUnlockProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedUnlockProcessor.check_attributes_conformity() == False
            assert self.failedUnlockProcessor.isConform == False
            assert str(self.failedUnlockProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedUnlockProcessor, f"_{attributeName}", value)
            assert getattr(self.failedUnlockProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedUnlockProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUnlockProcessor.set_target_from_instance(source) == True
        assert self.failedUnlockProcessor.targetId == 55
        assert self.failedUnlockProcessor.targetClassUuid == source.uuid
        assert self.failedUnlockProcessor.targetClassName == source.className
        assert self.failedUnlockProcessor.targetClassId == 12
        assert self.failedUnlockProcessor.targetClassCode == 0x120
        assert self.failedUnlockProcessor.targetComponentName == source.componentName
        assert self.failedUnlockProcessor.targetComponentType == source.componentType
        assert self.failedUnlockProcessor.targetSystemId == source.systemId
        assert self.failedUnlockProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUnlockProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUnlockProcessor.set_target_from_instance(badSource) == False
        assert self.failedUnlockProcessor.targetId == 55

        source._componentName = 123
        assert self.failedUnlockProcessor.set_target_from_instance(source) == False

        self.failedUnlockProcessor.lock()
        assert self.failedUnlockProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUnlockProcessor.set_target_from_component(source) == True
        assert self.failedUnlockProcessor.targetId == 55
        assert self.failedUnlockProcessor.targetClassUuid == source.uuid
        assert self.failedUnlockProcessor.targetClassName == source.className
        assert self.failedUnlockProcessor.targetClassId == 12
        assert self.failedUnlockProcessor.targetClassCode == 0x120
        assert self.failedUnlockProcessor.targetComponentName == source.componentName
        assert self.failedUnlockProcessor.targetComponentType == source.componentType
        assert self.failedUnlockProcessor.targetSystemId == source.systemId
        assert self.failedUnlockProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUnlockProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUnlockProcessor.set_target_from_component(badSource) == False
        assert self.failedUnlockProcessor.targetId == 55

        source._componentName = 123
        assert self.failedUnlockProcessor.set_target_from_component(source) == False

        self.failedUnlockProcessor.lock()
        assert self.failedUnlockProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUnlockProcessor.update({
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
        assert self.failedUnlockProcessor.stateName == "isActive"
        assert self.failedUnlockProcessor.oldState == "old"
        assert self.failedUnlockProcessor.newState == "new"
        assert self.failedUnlockProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedUnlockProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedUnlockProcessor.targetComponentName == "new component"
        assert self.failedUnlockProcessor.targetComponentType == "soundCard"
        assert self.failedUnlockProcessor.targetSystemId == 8
        assert self.failedUnlockProcessor.targetId == 43
        assert self.failedUnlockProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedUnlockProcessor.targetClassName == "NewTarget"
        assert self.failedUnlockProcessor.targetClassId == 11
        assert self.failedUnlockProcessor.targetClassCode == 257
        assert self.failedUnlockProcessor.description == "updated"

        assert self.failedUnlockProcessor.update({"unknownKey": 1}) == False
        assert self.failedUnlockProcessor.update("not_a_dict") == False
        assert self.failedUnlockProcessor.update({"readOnly": True}) == True
        assert self.failedUnlockProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUnlockProcessor.to_dict()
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
        assert data["checksum"] == self.failedUnlockProcessor.checksum
        assert "checksum" not in self.failedUnlockProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUnlockProcessor(readOnly=False)
        assert target.from_dict(self.failedUnlockProcessor.to_dict()) == True
        assert target == self.failedUnlockProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUnlockProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUnlockProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUnlockProcessor)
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
        assert self.failedUnlockProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUnlockProcessor.uuid == "restored-uuid"
        assert self.failedUnlockProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUnlockProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUnlockProcessor.checksum
        assert self.failedUnlockProcessor.restore_identity({}) == False
        assert self.failedUnlockProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUnlockProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUnlockProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUnlockProcessor.clone()
            assert clone.uuid != self.failedUnlockProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUnlockProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUnlockProcessor = self.build_failedUnlockProcessor(readOnly=True)
        assert lockedFailedUnlockProcessor.unlock() == True
        assert lockedFailedUnlockProcessor.instanceVersion == 2
        assert lockedFailedUnlockProcessor.unlock() == False
        assert lockedFailedUnlockProcessor.instanceVersion == 2
