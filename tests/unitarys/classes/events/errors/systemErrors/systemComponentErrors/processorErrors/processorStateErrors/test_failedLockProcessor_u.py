"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedLockProcessor import *

class Test_failedLockProcessor_u(unittest.TestCase):
    """
        testing class of the FailedLockProcessor

            attribute:
                failedLockProcessor: class to test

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

    def build_failedLockProcessor(self, readOnly: bool = False):
        return FailedLockProcessor(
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
            eventType="failedLockProcessor",
            event="failed lock processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLockProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLockProcessor",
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
            self.failedLockProcessor = self.build_failedLockProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedLockProcessor, FailedLockProcessor)
        assert isinstance(self.failedLockProcessor, ProcessorStateError)
        assert isinstance(self.failedLockProcessor, ProcessorError)
        assert isinstance(self.failedLockProcessor, ProcessorEvent)
        assert isinstance(self.failedLockProcessor, FailedLockSystemComponent)
        assert isinstance(self.failedLockProcessor, SystemComponentStateError)
        assert isinstance(self.failedLockProcessor, SystemComponentError)
        assert isinstance(self.failedLockProcessor, SystemComponentEvent)
        assert isinstance(self.failedLockProcessor, ClassStateError)
        assert isinstance(self.failedLockProcessor, ClassStateEvent)
        assert isinstance(self.failedLockProcessor, ClassError)
        assert isinstance(self.failedLockProcessor, ClassEvent)
        assert isinstance(self.failedLockProcessor, Error)
        assert isinstance(self.failedLockProcessor, Event)
        assert isinstance(self.failedLockProcessor, MainClass)
        assert isinstance(self.failedLockProcessor, Exception)

        assert self.failedLockProcessor.id == 1
        assert self.failedLockProcessor.stateName == "readOnly"
        assert self.failedLockProcessor.oldState == "False"
        assert self.failedLockProcessor.newState == "True"
        assert self.failedLockProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedLockProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedLockProcessor.targetComponentName == "test component"
        assert self.failedLockProcessor.targetComponentType == "graphicCard"
        assert self.failedLockProcessor.targetSystemId == 7
        assert self.failedLockProcessor.targetId == 42
        assert self.failedLockProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedLockProcessor.targetClassName == "TestTarget"
        assert self.failedLockProcessor.targetClassId == 10
        assert self.failedLockProcessor.targetClassCode == 256
        assert self.failedLockProcessor.eventType == "failedLockProcessor"
        assert self.failedLockProcessor.event == "failed lock processor"
        assert self.failedLockProcessor.classType == "FailedLockProcessor"
        assert self.failedLockProcessor.className == "FailedLockProcessor"
        assert self.failedLockProcessor.isConform == True

    def test_creation(self):
        defaultFailedLockProcessor = FailedLockProcessor()
        assert defaultFailedLockProcessor.id == 0
        assert defaultFailedLockProcessor.readOnly == True
        assert defaultFailedLockProcessor.stateName == "readOnly"
        assert defaultFailedLockProcessor.oldState == "False"
        assert defaultFailedLockProcessor.newState == "True"
        assert defaultFailedLockProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedLockProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedLockProcessor.targetComponentName == ""
        assert defaultFailedLockProcessor.targetComponentType == ""
        assert defaultFailedLockProcessor.targetSystemId == 0
        assert defaultFailedLockProcessor.targetId == 0
        assert defaultFailedLockProcessor.targetClassUuid == ""
        assert defaultFailedLockProcessor.targetClassName == ""
        assert defaultFailedLockProcessor.targetClassId == 0
        assert defaultFailedLockProcessor.targetClassCode == 0
        assert defaultFailedLockProcessor.eventType == "processorStateError"
        assert defaultFailedLockProcessor.event == "failed lock processor"
        assert defaultFailedLockProcessor.eventCode == 500
        assert defaultFailedLockProcessor.eventLevel == 2
        assert defaultFailedLockProcessor.classType == "FailedLockProcessor"
        assert defaultFailedLockProcessor.className == "FailedLockProcessor"
        assert defaultFailedLockProcessor.isConform == True

        with self.assertRaises(FailedLockProcessor):
            raise defaultFailedLockProcessor
        with self.assertRaises(ProcessorStateError):
            raise defaultFailedLockProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedLockProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedLockProcessor
        with self.assertRaises(FailedLockSystemComponent):
            raise defaultFailedLockProcessor
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedLockProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedLockProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedLockProcessor
        with self.assertRaises(ClassStateError):
            raise defaultFailedLockProcessor
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedLockProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedLockProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedLockProcessor
        with self.assertRaises(Error):
            raise defaultFailedLockProcessor
        with self.assertRaises(Event):
            raise defaultFailedLockProcessor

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
                FailedLockProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedLockProcessor.to_dict()
        createdFailedLockProcessor = FailedLockProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedLockProcessor, FailedLockProcessor)
        assert createdFailedLockProcessor == self.failedLockProcessor
        assert createdFailedLockProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedLockProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedLockProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedLockProcessor = FailedLockProcessor.__init_from_json__(self.failedLockProcessor.to_json())
        assert isinstance(createdFailedLockProcessor, FailedLockProcessor)
        assert createdFailedLockProcessor == self.failedLockProcessor

        with self.assertRaises(TypeError):
            FailedLockProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedLockProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedLockProcessor = FailedLockProcessor.__init_from_bytes__(self.failedLockProcessor.to_bytes())
        assert isinstance(createdFailedLockProcessor, FailedLockProcessor)
        assert createdFailedLockProcessor == self.failedLockProcessor

        with self.assertRaises(TypeError):
            FailedLockProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedLockProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedLockProcessor, attributeName, newValue)
            assert getattr(self.failedLockProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedLockProcessor, attributeName, badValue)
            assert getattr(self.failedLockProcessor, attributeName) == newValue

            self.failedLockProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedLockProcessor, attributeName, newValue)
            self.failedLockProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedLockProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedLockProcessor, attributeName)
            setattr(self.failedLockProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedLockProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedLockProcessor.check_attributes_conformity() == False
            assert self.failedLockProcessor.isConform == False
            assert str(self.failedLockProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedLockProcessor, f"_{attributeName}", value)
            assert getattr(self.failedLockProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedLockProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedLockProcessor.set_target_from_instance(source) == True
        assert self.failedLockProcessor.targetId == 55
        assert self.failedLockProcessor.targetClassUuid == source.uuid
        assert self.failedLockProcessor.targetClassName == source.className
        assert self.failedLockProcessor.targetClassId == 12
        assert self.failedLockProcessor.targetClassCode == 0x120
        assert self.failedLockProcessor.targetComponentName == source.componentName
        assert self.failedLockProcessor.targetComponentType == source.componentType
        assert self.failedLockProcessor.targetSystemId == source.systemId
        assert self.failedLockProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedLockProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedLockProcessor.set_target_from_instance(badSource) == False
        assert self.failedLockProcessor.targetId == 55

        source._componentName = 123
        assert self.failedLockProcessor.set_target_from_instance(source) == False

        self.failedLockProcessor.lock()
        assert self.failedLockProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedLockProcessor.set_target_from_component(source) == True
        assert self.failedLockProcessor.targetId == 55
        assert self.failedLockProcessor.targetClassUuid == source.uuid
        assert self.failedLockProcessor.targetClassName == source.className
        assert self.failedLockProcessor.targetClassId == 12
        assert self.failedLockProcessor.targetClassCode == 0x120
        assert self.failedLockProcessor.targetComponentName == source.componentName
        assert self.failedLockProcessor.targetComponentType == source.componentType
        assert self.failedLockProcessor.targetSystemId == source.systemId
        assert self.failedLockProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedLockProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedLockProcessor.set_target_from_component(badSource) == False
        assert self.failedLockProcessor.targetId == 55

        source._componentName = 123
        assert self.failedLockProcessor.set_target_from_component(source) == False

        self.failedLockProcessor.lock()
        assert self.failedLockProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedLockProcessor.update({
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
        assert self.failedLockProcessor.stateName == "isActive"
        assert self.failedLockProcessor.oldState == "old"
        assert self.failedLockProcessor.newState == "new"
        assert self.failedLockProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedLockProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedLockProcessor.targetComponentName == "new component"
        assert self.failedLockProcessor.targetComponentType == "soundCard"
        assert self.failedLockProcessor.targetSystemId == 8
        assert self.failedLockProcessor.targetId == 43
        assert self.failedLockProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedLockProcessor.targetClassName == "NewTarget"
        assert self.failedLockProcessor.targetClassId == 11
        assert self.failedLockProcessor.targetClassCode == 257
        assert self.failedLockProcessor.description == "updated"

        assert self.failedLockProcessor.update({"unknownKey": 1}) == False
        assert self.failedLockProcessor.update("not_a_dict") == False
        assert self.failedLockProcessor.update({"readOnly": True}) == True
        assert self.failedLockProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedLockProcessor.to_dict()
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
        assert data["checksum"] == self.failedLockProcessor.checksum
        assert "checksum" not in self.failedLockProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedLockProcessor(readOnly=False)
        assert target.from_dict(self.failedLockProcessor.to_dict()) == True
        assert target == self.failedLockProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedLockProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedLockProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedLockProcessor)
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
        assert self.failedLockProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedLockProcessor.uuid == "restored-uuid"
        assert self.failedLockProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedLockProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedLockProcessor.checksum
        assert self.failedLockProcessor.restore_identity({}) == False
        assert self.failedLockProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedLockProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedLockProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedLockProcessor.clone()
            assert clone.uuid != self.failedLockProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedLockProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedLockProcessor = self.build_failedLockProcessor(readOnly=True)
        assert lockedFailedLockProcessor.unlock() == True
        assert lockedFailedLockProcessor.instanceVersion == 2
        assert lockedFailedLockProcessor.unlock() == False
        assert lockedFailedLockProcessor.instanceVersion == 2
