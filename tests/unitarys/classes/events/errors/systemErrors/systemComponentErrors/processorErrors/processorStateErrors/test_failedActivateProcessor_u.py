"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedActivateProcessor import *

class Test_failedActivateProcessor_u(unittest.TestCase):
    """
        testing class of the FailedActivateProcessor

            attribute:
                failedActivateProcessor: class to test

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

    def build_failedActivateProcessor(self, readOnly: bool = False):
        return FailedActivateProcessor(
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
            eventType="failedActivateProcessor",
            event="failed activate processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedActivateProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedActivateProcessor",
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
            self.failedActivateProcessor = self.build_failedActivateProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedActivateProcessor, FailedActivateProcessor)
        assert isinstance(self.failedActivateProcessor, ProcessorStateError)
        assert isinstance(self.failedActivateProcessor, ProcessorError)
        assert isinstance(self.failedActivateProcessor, ProcessorEvent)
        assert isinstance(self.failedActivateProcessor, FailedActivateSystemComponent)
        assert isinstance(self.failedActivateProcessor, SystemComponentStateError)
        assert isinstance(self.failedActivateProcessor, SystemComponentError)
        assert isinstance(self.failedActivateProcessor, SystemComponentEvent)
        assert isinstance(self.failedActivateProcessor, ClassStateError)
        assert isinstance(self.failedActivateProcessor, ClassStateEvent)
        assert isinstance(self.failedActivateProcessor, ClassError)
        assert isinstance(self.failedActivateProcessor, ClassEvent)
        assert isinstance(self.failedActivateProcessor, Error)
        assert isinstance(self.failedActivateProcessor, Event)
        assert isinstance(self.failedActivateProcessor, MainClass)
        assert isinstance(self.failedActivateProcessor, Exception)

        assert self.failedActivateProcessor.id == 1
        assert self.failedActivateProcessor.stateName == "readOnly"
        assert self.failedActivateProcessor.oldState == "False"
        assert self.failedActivateProcessor.newState == "True"
        assert self.failedActivateProcessor.targetProcessorCurrentFrequency == 3600.0
        assert self.failedActivateProcessor.targetProcessorUsagePercentage == 12.5
        assert self.failedActivateProcessor.targetComponentName == "test component"
        assert self.failedActivateProcessor.targetComponentType == "graphicCard"
        assert self.failedActivateProcessor.targetSystemId == 7
        assert self.failedActivateProcessor.targetId == 42
        assert self.failedActivateProcessor.targetClassUuid == "test-target-uuid-1234"
        assert self.failedActivateProcessor.targetClassName == "TestTarget"
        assert self.failedActivateProcessor.targetClassId == 10
        assert self.failedActivateProcessor.targetClassCode == 256
        assert self.failedActivateProcessor.eventType == "failedActivateProcessor"
        assert self.failedActivateProcessor.event == "failed activate processor"
        assert self.failedActivateProcessor.classType == "FailedActivateProcessor"
        assert self.failedActivateProcessor.className == "FailedActivateProcessor"
        assert self.failedActivateProcessor.isConform == True

    def test_creation(self):
        defaultFailedActivateProcessor = FailedActivateProcessor()
        assert defaultFailedActivateProcessor.id == 0
        assert defaultFailedActivateProcessor.readOnly == True
        assert defaultFailedActivateProcessor.stateName == "isActive"
        assert defaultFailedActivateProcessor.oldState == "False"
        assert defaultFailedActivateProcessor.newState == "True"
        assert defaultFailedActivateProcessor.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedActivateProcessor.targetProcessorUsagePercentage == -1.0
        assert defaultFailedActivateProcessor.targetComponentName == ""
        assert defaultFailedActivateProcessor.targetComponentType == ""
        assert defaultFailedActivateProcessor.targetSystemId == 0
        assert defaultFailedActivateProcessor.targetId == 0
        assert defaultFailedActivateProcessor.targetClassUuid == ""
        assert defaultFailedActivateProcessor.targetClassName == ""
        assert defaultFailedActivateProcessor.targetClassId == 0
        assert defaultFailedActivateProcessor.targetClassCode == 0
        assert defaultFailedActivateProcessor.eventType == "processorStateError"
        assert defaultFailedActivateProcessor.event == "failed activate processor"
        assert defaultFailedActivateProcessor.eventCode == 500
        assert defaultFailedActivateProcessor.eventLevel == 2
        assert defaultFailedActivateProcessor.classType == "FailedActivateProcessor"
        assert defaultFailedActivateProcessor.className == "FailedActivateProcessor"
        assert defaultFailedActivateProcessor.isConform == True

        with self.assertRaises(FailedActivateProcessor):
            raise defaultFailedActivateProcessor
        with self.assertRaises(ProcessorStateError):
            raise defaultFailedActivateProcessor
        with self.assertRaises(ProcessorError):
            raise defaultFailedActivateProcessor
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedActivateProcessor
        with self.assertRaises(FailedActivateSystemComponent):
            raise defaultFailedActivateProcessor
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedActivateProcessor
        with self.assertRaises(SystemComponentError):
            raise defaultFailedActivateProcessor
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedActivateProcessor
        with self.assertRaises(ClassStateError):
            raise defaultFailedActivateProcessor
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedActivateProcessor
        with self.assertRaises(ClassError):
            raise defaultFailedActivateProcessor
        with self.assertRaises(ClassEvent):
            raise defaultFailedActivateProcessor
        with self.assertRaises(Error):
            raise defaultFailedActivateProcessor
        with self.assertRaises(Event):
            raise defaultFailedActivateProcessor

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
                FailedActivateProcessor(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedActivateProcessor.to_dict()
        createdFailedActivateProcessor = FailedActivateProcessor.__init_from_dict__(validDict)
        assert isinstance(createdFailedActivateProcessor, FailedActivateProcessor)
        assert createdFailedActivateProcessor == self.failedActivateProcessor
        assert createdFailedActivateProcessor.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedActivateProcessor.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedActivateProcessor.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedActivateProcessor = FailedActivateProcessor.__init_from_json__(self.failedActivateProcessor.to_json())
        assert isinstance(createdFailedActivateProcessor, FailedActivateProcessor)
        assert createdFailedActivateProcessor == self.failedActivateProcessor

        with self.assertRaises(TypeError):
            FailedActivateProcessor.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedActivateProcessor.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedActivateProcessor = FailedActivateProcessor.__init_from_bytes__(self.failedActivateProcessor.to_bytes())
        assert isinstance(createdFailedActivateProcessor, FailedActivateProcessor)
        assert createdFailedActivateProcessor == self.failedActivateProcessor

        with self.assertRaises(TypeError):
            FailedActivateProcessor.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedActivateProcessor.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedActivateProcessor, attributeName, newValue)
            assert getattr(self.failedActivateProcessor, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedActivateProcessor, attributeName, badValue)
            assert getattr(self.failedActivateProcessor, attributeName) == newValue

            self.failedActivateProcessor.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedActivateProcessor, attributeName, newValue)
            self.failedActivateProcessor.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedActivateProcessor.check_attributes_conformity() == True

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
            value = getattr(self.failedActivateProcessor, attributeName)
            setattr(self.failedActivateProcessor, f"_{attributeName}", badValue)
            assert getattr(self.failedActivateProcessor, f"check_{attributeName}_conformity")() == False
            assert self.failedActivateProcessor.check_attributes_conformity() == False
            assert self.failedActivateProcessor.isConform == False
            assert str(self.failedActivateProcessor) == NOT_CONFORM_TEXT

            setattr(self.failedActivateProcessor, f"_{attributeName}", value)
            assert getattr(self.failedActivateProcessor, f"check_{attributeName}_conformity")() == True
            assert self.failedActivateProcessor.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedActivateProcessor.set_target_from_instance(source) == True
        assert self.failedActivateProcessor.targetId == 55
        assert self.failedActivateProcessor.targetClassUuid == source.uuid
        assert self.failedActivateProcessor.targetClassName == source.className
        assert self.failedActivateProcessor.targetClassId == 12
        assert self.failedActivateProcessor.targetClassCode == 0x120
        assert self.failedActivateProcessor.targetComponentName == source.componentName
        assert self.failedActivateProcessor.targetComponentType == source.componentType
        assert self.failedActivateProcessor.targetSystemId == source.systemId
        assert self.failedActivateProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedActivateProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedActivateProcessor.set_target_from_instance(badSource) == False
        assert self.failedActivateProcessor.targetId == 55

        source._componentName = 123
        assert self.failedActivateProcessor.set_target_from_instance(source) == False

        self.failedActivateProcessor.lock()
        assert self.failedActivateProcessor.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedActivateProcessor.set_target_from_component(source) == True
        assert self.failedActivateProcessor.targetId == 55
        assert self.failedActivateProcessor.targetClassUuid == source.uuid
        assert self.failedActivateProcessor.targetClassName == source.className
        assert self.failedActivateProcessor.targetClassId == 12
        assert self.failedActivateProcessor.targetClassCode == 0x120
        assert self.failedActivateProcessor.targetComponentName == source.componentName
        assert self.failedActivateProcessor.targetComponentType == source.componentType
        assert self.failedActivateProcessor.targetSystemId == source.systemId
        assert self.failedActivateProcessor.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedActivateProcessor.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedActivateProcessor.set_target_from_component(badSource) == False
        assert self.failedActivateProcessor.targetId == 55

        source._componentName = 123
        assert self.failedActivateProcessor.set_target_from_component(source) == False

        self.failedActivateProcessor.lock()
        assert self.failedActivateProcessor.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedActivateProcessor.update({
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
        assert self.failedActivateProcessor.stateName == "isActive"
        assert self.failedActivateProcessor.oldState == "old"
        assert self.failedActivateProcessor.newState == "new"
        assert self.failedActivateProcessor.targetProcessorCurrentFrequency == 4200.5
        assert self.failedActivateProcessor.targetProcessorUsagePercentage == 95.5
        assert self.failedActivateProcessor.targetComponentName == "new component"
        assert self.failedActivateProcessor.targetComponentType == "soundCard"
        assert self.failedActivateProcessor.targetSystemId == 8
        assert self.failedActivateProcessor.targetId == 43
        assert self.failedActivateProcessor.targetClassUuid == "new-target-uuid"
        assert self.failedActivateProcessor.targetClassName == "NewTarget"
        assert self.failedActivateProcessor.targetClassId == 11
        assert self.failedActivateProcessor.targetClassCode == 257
        assert self.failedActivateProcessor.description == "updated"

        assert self.failedActivateProcessor.update({"unknownKey": 1}) == False
        assert self.failedActivateProcessor.update("not_a_dict") == False
        assert self.failedActivateProcessor.update({"readOnly": True}) == True
        assert self.failedActivateProcessor.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedActivateProcessor.to_dict()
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
        assert data["checksum"] == self.failedActivateProcessor.checksum
        assert "checksum" not in self.failedActivateProcessor.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedActivateProcessor(readOnly=False)
        assert target.from_dict(self.failedActivateProcessor.to_dict()) == True
        assert target == self.failedActivateProcessor

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedActivateProcessor.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedActivateProcessor.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedActivateProcessor)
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
        assert self.failedActivateProcessor.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedActivateProcessor.uuid == "restored-uuid"
        assert self.failedActivateProcessor.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedActivateProcessor.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedActivateProcessor.checksum
        assert self.failedActivateProcessor.restore_identity({}) == False
        assert self.failedActivateProcessor.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedActivateProcessor.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedActivateProcessor.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedActivateProcessor.clone()
            assert clone.uuid != self.failedActivateProcessor.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedActivateProcessor.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedActivateProcessor = self.build_failedActivateProcessor(readOnly=True)
        assert lockedFailedActivateProcessor.unlock() == True
        assert lockedFailedActivateProcessor.instanceVersion == 2
        assert lockedFailedActivateProcessor.unlock() == False
        assert lockedFailedActivateProcessor.instanceVersion == 2
