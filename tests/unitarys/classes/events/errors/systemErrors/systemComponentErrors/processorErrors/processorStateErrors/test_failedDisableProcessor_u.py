"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedDisableProcessor import *

class Test_failedDisableProcessor_u(unittest.TestCase):
    """
        testing class of the FailedDisableProcessor

            attribute:
                failedDisableProcessor: class to test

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

    def build_failedDisableProcessor(self, readOnly: bool = False):
        return FailedDisableProcessor(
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
            eventType="failedDisableProcessor",
            event="failed disable processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedDisableProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedDisableProcessor",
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
            self.failedDisableProcessor = self.build_failedDisableProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedDisableProcessor, FailedDisableProcessor)
        assert isinstance(self.failedDisableProcessor, ProcessorStateError)
        assert isinstance(self.failedDisableProcessor, ProcessorError)
        assert isinstance(self.failedDisableProcessor, ProcessorEvent)
        assert isinstance(self.failedDisableProcessor, FailedDisableSystemComponent)
        assert isinstance(self.failedDisableProcessor, SystemComponentStateError)
        assert isinstance(self.failedDisableProcessor, SystemComponentError)
        assert isinstance(self.failedDisableProcessor, SystemComponentEvent)
        assert isinstance(self.failedDisableProcessor, ClassStateError)
        assert isinstance(self.failedDisableProcessor, ClassStateEvent)
        assert isinstance(self.failedDisableProcessor, ClassError)
        assert isinstance(self.failedDisableProcessor, ClassEvent)
        assert isinstance(self.failedDisableProcessor, Error)
        assert isinstance(self.failedDisableProcessor, Event)
        assert isinstance(self.failedDisableProcessor, MainClass)
        assert isinstance(self.failedDisableProcessor, Exception)

        assert self.failedDisableProcessor.id == 1
        assert self.failedDisableProcessor.stateName == "readOnly"
        assert self.failedDisableProcessor.oldState == "False"
        assert self.failedDisableProcessor.newState == "True"
        assert self.failedDisableProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedDisableProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedDisableProcessor.targetComponentName == "test component"
        assert self.failedDisableProcessor.targetComponentType == "graphicCard"
        assert self.failedDisableProcessor.targetSystemId == 7
        assert self.failedDisableProcessor.targetId == 42
        assert self.failedDisableProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedDisableProcessor.targetClassName == "TestTarget"
        assert self.failedDisableProcessor.targetClassId == 10
        assert self.failedDisableProcessor.targetClassCode == 256
        assert self.failedDisableProcessor.eventType == "failedDisableProcessor"
        assert self.failedDisableProcessor.event == "failed disable processor"
        assert self.failedDisableProcessor.classType == "FailedDisableProcessor"
        assert self.failedDisableProcessor.className == "FailedDisableProcessor"
        assert self.failedDisableProcessor.isConform == True

    def test_creation(self):
        defaultFailedDisableProcessor = FailedDisableProcessor()
        assert defaultFailedDisableProcessor.id == 0
        assert defaultFailedDisableProcessor.readOnly == True
        assert defaultFailedDisableProcessor.stateName == "isActive"
        assert defaultFailedDisableProcessor.oldState == "True"
        assert defaultFailedDisableProcessor.newState == "False"
        assert defaultFailedDisableProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedDisableProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedDisableProcessor.targetComponentName == ""
        assert defaultFailedDisableProcessor.targetComponentType == ""
        assert defaultFailedDisableProcessor.targetSystemId == 0
        assert defaultFailedDisableProcessor.targetId == 0
        assert defaultFailedDisableProcessor.targetClassUuid == ""
        assert defaultFailedDisableProcessor.targetClassName == ""
        assert defaultFailedDisableProcessor.targetClassId == 0
        assert defaultFailedDisableProcessor.targetClassCode == 0
        assert defaultFailedDisableProcessor.eventType == "processorStateError"
        assert defaultFailedDisableProcessor.event == "failed disable processor"
        assert defaultFailedDisableProcessor.eventCode == 500
        assert defaultFailedDisableProcessor.eventLevel == 2
        assert defaultFailedDisableProcessor.classType == "FailedDisableProcessor"
        assert defaultFailedDisableProcessor.className == "FailedDisableProcessor"
        assert defaultFailedDisableProcessor.isConform == True

        with self.assertRaises(FailedDisableProcessor):
            raise defaultFailedDisableProcessor
        with self.assertRaises(ProcessorStateError):
            raise defaultFailedDisableProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedDisableProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedDisableProcessor
        with self.assertRaises(FailedDisableSystemComponent):
            raise defaultFailedDisableProcessor
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedDisableProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedDisableProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedDisableProcessor
        with self.assertRaises(ClassStateError):
            raise defaultFailedDisableProcessor
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedDisableProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedDisableProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedDisableProcessor
        with self.assertRaises(Error):
            raise defaultFailedDisableProcessor
        with self.assertRaises(Event):
            raise defaultFailedDisableProcessor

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
                FailedDisableProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedDisableProcessor.to_dict()
        createdFailedDisableProcessor = FailedDisableProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedDisableProcessor, FailedDisableProcessor)
        assert createdFailedDisableProcessor == self.failedDisableProcessor
        assert createdFailedDisableProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedDisableProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedDisableProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedDisableProcessor = FailedDisableProcessor.__init_from_json__(self.failedDisableProcessor.to_json())
        assert isinstance(createdFailedDisableProcessor, FailedDisableProcessor)
        assert createdFailedDisableProcessor == self.failedDisableProcessor

        with self.assertRaises(TypeError):
            FailedDisableProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedDisableProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedDisableProcessor = FailedDisableProcessor.__init_from_bytes__(self.failedDisableProcessor.to_bytes())
        assert isinstance(createdFailedDisableProcessor, FailedDisableProcessor)
        assert createdFailedDisableProcessor == self.failedDisableProcessor

        with self.assertRaises(TypeError):
            FailedDisableProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedDisableProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedDisableProcessor, attributeName, newValue)
            assert getattr(self.failedDisableProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedDisableProcessor, attributeName, badValue)
            assert getattr(self.failedDisableProcessor, attributeName) == newValue

            self.failedDisableProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedDisableProcessor, attributeName, newValue)
            self.failedDisableProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedDisableProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedDisableProcessor, attributeName)
            setattr(self.failedDisableProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedDisableProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedDisableProcessor.check_attributes_conformity() == False
            assert self.failedDisableProcessor.isConform == False
            assert str(self.failedDisableProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedDisableProcessor, f"_{attributeName}", value)
            assert getattr(self.failedDisableProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedDisableProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedDisableProcessor.set_target_from_instance(source) == True
        assert self.failedDisableProcessor.targetId == 55
        assert self.failedDisableProcessor.targetClassUuid == source.uuid
        assert self.failedDisableProcessor.targetClassName == source.className
        assert self.failedDisableProcessor.targetClassId == 12
        assert self.failedDisableProcessor.targetClassCode == 0x120
        assert self.failedDisableProcessor.targetComponentName == source.componentName
        assert self.failedDisableProcessor.targetComponentType == source.componentType
        assert self.failedDisableProcessor.targetSystemId == source.systemId
        assert self.failedDisableProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedDisableProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedDisableProcessor.set_target_from_instance(badSource) == False
        assert self.failedDisableProcessor.targetId == 55

        source._componentName = 123
        assert self.failedDisableProcessor.set_target_from_instance(source) == False

        self.failedDisableProcessor.lock()
        assert self.failedDisableProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedDisableProcessor.set_target_from_component(source) == True
        assert self.failedDisableProcessor.targetId == 55
        assert self.failedDisableProcessor.targetClassUuid == source.uuid
        assert self.failedDisableProcessor.targetClassName == source.className
        assert self.failedDisableProcessor.targetClassId == 12
        assert self.failedDisableProcessor.targetClassCode == 0x120
        assert self.failedDisableProcessor.targetComponentName == source.componentName
        assert self.failedDisableProcessor.targetComponentType == source.componentType
        assert self.failedDisableProcessor.targetSystemId == source.systemId
        assert self.failedDisableProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedDisableProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedDisableProcessor.set_target_from_component(badSource) == False
        assert self.failedDisableProcessor.targetId == 55

        source._componentName = 123
        assert self.failedDisableProcessor.set_target_from_component(source) == False

        self.failedDisableProcessor.lock()
        assert self.failedDisableProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedDisableProcessor.update({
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
        assert self.failedDisableProcessor.stateName == "isActive"
        assert self.failedDisableProcessor.oldState == "old"
        assert self.failedDisableProcessor.newState == "new"
        assert self.failedDisableProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedDisableProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedDisableProcessor.targetComponentName == "new component"
        assert self.failedDisableProcessor.targetComponentType == "soundCard"
        assert self.failedDisableProcessor.targetSystemId == 8
        assert self.failedDisableProcessor.targetId == 43
        assert self.failedDisableProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedDisableProcessor.targetClassName == "NewTarget"
        assert self.failedDisableProcessor.targetClassId == 11
        assert self.failedDisableProcessor.targetClassCode == 257
        assert self.failedDisableProcessor.description == "updated"

        assert self.failedDisableProcessor.update({"unknownKey": 1}) == False
        assert self.failedDisableProcessor.update("not_a_dict") == False
        assert self.failedDisableProcessor.update({"readOnly": True}) == True
        assert self.failedDisableProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedDisableProcessor.to_dict()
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
        assert data["checksum"] == self.failedDisableProcessor.checksum
        assert "checksum" not in self.failedDisableProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedDisableProcessor(readOnly=False)
        assert target.from_dict(self.failedDisableProcessor.to_dict()) == True
        assert target == self.failedDisableProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedDisableProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedDisableProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedDisableProcessor)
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
        assert self.failedDisableProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedDisableProcessor.uuid == "restored-uuid"
        assert self.failedDisableProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedDisableProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedDisableProcessor.checksum
        assert self.failedDisableProcessor.restore_identity({}) == False
        assert self.failedDisableProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedDisableProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedDisableProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedDisableProcessor.clone()
            assert clone.uuid != self.failedDisableProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedDisableProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedDisableProcessor = self.build_failedDisableProcessor(readOnly=True)
        assert lockedFailedDisableProcessor.unlock() == True
        assert lockedFailedDisableProcessor.instanceVersion == 2
        assert lockedFailedDisableProcessor.unlock() == False
        assert lockedFailedDisableProcessor.instanceVersion == 2
