"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorPriorityError import *

class Test_processorPriorityError_u(unittest.TestCase):
    """
        testing class of the ProcessorPriorityError

            attribute:
                processorPriorityError: class to test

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

    def build_processorPriorityError(self, readOnly: bool = False):
        return ProcessorPriorityError(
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
            eventType="processorPriorityError",
            event="processor priority error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorPriorityError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorPriorityError",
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
            self.processorPriorityError = self.build_processorPriorityError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorPriorityError, ProcessorPriorityError)
        assert isinstance(self.processorPriorityError, ProcessorStateError)
        assert isinstance(self.processorPriorityError, ProcessorError)
        assert isinstance(self.processorPriorityError, ProcessorEvent)
        assert isinstance(self.processorPriorityError, SystemComponentPriorityError)
        assert isinstance(self.processorPriorityError, SystemComponentStateError)
        assert isinstance(self.processorPriorityError, SystemComponentError)
        assert isinstance(self.processorPriorityError, SystemComponentEvent)
        assert isinstance(self.processorPriorityError, ClassStateError)
        assert isinstance(self.processorPriorityError, ClassStateEvent)
        assert isinstance(self.processorPriorityError, ClassError)
        assert isinstance(self.processorPriorityError, ClassEvent)
        assert isinstance(self.processorPriorityError, Error)
        assert isinstance(self.processorPriorityError, Event)
        assert isinstance(self.processorPriorityError, MainClass)
        assert isinstance(self.processorPriorityError, Exception)

        assert self.processorPriorityError.id == 1
        assert self.processorPriorityError.stateName == "readOnly"
        assert self.processorPriorityError.oldState == "False"
        assert self.processorPriorityError.newState == "True"
        assert self.processorPriorityError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorPriorityError.targetProcessorUsagePercentage == 12.5
        assert self.processorPriorityError.targetComponentName == "test component"
        assert self.processorPriorityError.targetComponentType == "graphicCard"
        assert self.processorPriorityError.targetSystemId == 7
        assert self.processorPriorityError.targetId == 42
        assert self.processorPriorityError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorPriorityError.targetClassName == "TestTarget"
        assert self.processorPriorityError.targetClassId == 10
        assert self.processorPriorityError.targetClassCode == 256
        assert self.processorPriorityError.eventType == "processorPriorityError"
        assert self.processorPriorityError.event == "processor priority error"
        assert self.processorPriorityError.classType == "ProcessorPriorityError"
        assert self.processorPriorityError.className == "ProcessorPriorityError"
        assert self.processorPriorityError.isConform == True

    def test_creation(self):
        defaultProcessorPriorityError = ProcessorPriorityError()
        assert defaultProcessorPriorityError.id == 0
        assert defaultProcessorPriorityError.readOnly == True
        assert defaultProcessorPriorityError.stateName == "priority"
        assert defaultProcessorPriorityError.oldState == "0"
        assert defaultProcessorPriorityError.newState == "3"
        assert defaultProcessorPriorityError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorPriorityError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorPriorityError.targetComponentName == ""
        assert defaultProcessorPriorityError.targetComponentType == ""
        assert defaultProcessorPriorityError.targetSystemId == 0
        assert defaultProcessorPriorityError.targetId == 0
        assert defaultProcessorPriorityError.targetClassUuid == ""
        assert defaultProcessorPriorityError.targetClassName == ""
        assert defaultProcessorPriorityError.targetClassId == 0
        assert defaultProcessorPriorityError.targetClassCode == 0
        assert defaultProcessorPriorityError.eventType == "processorStateError"
        assert defaultProcessorPriorityError.event == "processor priority error"
        assert defaultProcessorPriorityError.eventCode == 403
        assert defaultProcessorPriorityError.eventLevel == 2
        assert defaultProcessorPriorityError.classType == "ProcessorPriorityError"
        assert defaultProcessorPriorityError.className == "ProcessorPriorityError"
        assert defaultProcessorPriorityError.isConform == True

        with self.assertRaises(ProcessorPriorityError):
            raise defaultProcessorPriorityError
        with self.assertRaises(ProcessorStateError):
            raise defaultProcessorPriorityError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorPriorityError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorPriorityError
        with self.assertRaises(SystemComponentPriorityError):
            raise defaultProcessorPriorityError
        with self.assertRaises(SystemComponentStateError):
            raise defaultProcessorPriorityError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorPriorityError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorPriorityError
        with self.assertRaises(ClassStateError):
            raise defaultProcessorPriorityError
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorPriorityError
        with self.assertRaises(ClassError):
            raise defaultProcessorPriorityError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorPriorityError
        with self.assertRaises(Error):
            raise defaultProcessorPriorityError
        with self.assertRaises(Event):
            raise defaultProcessorPriorityError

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
                ProcessorPriorityError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorPriorityError.to_dict()
        createdProcessorPriorityError = ProcessorPriorityError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorPriorityError, ProcessorPriorityError)
        assert createdProcessorPriorityError == self.processorPriorityError
        assert createdProcessorPriorityError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorPriorityError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorPriorityError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorPriorityError = ProcessorPriorityError.__init_from_json__(self.processorPriorityError.to_json())
        assert isinstance(createdProcessorPriorityError, ProcessorPriorityError)
        assert createdProcessorPriorityError == self.processorPriorityError

        with self.assertRaises(TypeError):
            ProcessorPriorityError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorPriorityError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorPriorityError = ProcessorPriorityError.__init_from_bytes__(self.processorPriorityError.to_bytes())
        assert isinstance(createdProcessorPriorityError, ProcessorPriorityError)
        assert createdProcessorPriorityError == self.processorPriorityError

        with self.assertRaises(TypeError):
            ProcessorPriorityError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorPriorityError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorPriorityError, attributeName, newValue)
            assert getattr(self.processorPriorityError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorPriorityError, attributeName, badValue)
            assert getattr(self.processorPriorityError, attributeName) == newValue

            self.processorPriorityError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorPriorityError, attributeName, newValue)
            self.processorPriorityError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorPriorityError.check_attributes_conformity() == True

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
            value = getattr(self.processorPriorityError, attributeName)
            setattr(self.processorPriorityError, f"_{attributeName}", badValue)
            assert getattr(self.processorPriorityError, f"check_{attributeName}_conformity")() == False
            assert self.processorPriorityError.check_attributes_conformity() == False
            assert self.processorPriorityError.isConform == False
            assert str(self.processorPriorityError) == NOT_CONFORM_TEXT

            setattr(self.processorPriorityError, f"_{attributeName}", value)
            assert getattr(self.processorPriorityError, f"check_{attributeName}_conformity")() == True
            assert self.processorPriorityError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorPriorityError.set_target_from_instance(source) == True
        assert self.processorPriorityError.targetId == 55
        assert self.processorPriorityError.targetClassUuid == source.uuid
        assert self.processorPriorityError.targetClassName == source.className
        assert self.processorPriorityError.targetClassId == 12
        assert self.processorPriorityError.targetClassCode == 0x120
        assert self.processorPriorityError.targetComponentName == source.componentName
        assert self.processorPriorityError.targetComponentType == source.componentType
        assert self.processorPriorityError.targetSystemId == source.systemId
        assert self.processorPriorityError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorPriorityError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorPriorityError.set_target_from_instance(badSource) == False
        assert self.processorPriorityError.targetId == 55

        source._componentName = 123
        assert self.processorPriorityError.set_target_from_instance(source) == False

        self.processorPriorityError.lock()
        assert self.processorPriorityError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorPriorityError.set_target_from_component(source) == True
        assert self.processorPriorityError.targetId == 55
        assert self.processorPriorityError.targetClassUuid == source.uuid
        assert self.processorPriorityError.targetClassName == source.className
        assert self.processorPriorityError.targetClassId == 12
        assert self.processorPriorityError.targetClassCode == 0x120
        assert self.processorPriorityError.targetComponentName == source.componentName
        assert self.processorPriorityError.targetComponentType == source.componentType
        assert self.processorPriorityError.targetSystemId == source.systemId
        assert self.processorPriorityError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorPriorityError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorPriorityError.set_target_from_component(badSource) == False
        assert self.processorPriorityError.targetId == 55

        source._componentName = 123
        assert self.processorPriorityError.set_target_from_component(source) == False

        self.processorPriorityError.lock()
        assert self.processorPriorityError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorPriorityError.update({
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
        assert self.processorPriorityError.stateName == "isActive"
        assert self.processorPriorityError.oldState == "old"
        assert self.processorPriorityError.newState == "new"
        assert self.processorPriorityError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorPriorityError.targetProcessorUsagePercentage == 95.5
        assert self.processorPriorityError.targetComponentName == "new component"
        assert self.processorPriorityError.targetComponentType == "soundCard"
        assert self.processorPriorityError.targetSystemId == 8
        assert self.processorPriorityError.targetId == 43
        assert self.processorPriorityError.targetClassUuid == "new-target-uuid"
        assert self.processorPriorityError.targetClassName == "NewTarget"
        assert self.processorPriorityError.targetClassId == 11
        assert self.processorPriorityError.targetClassCode == 257
        assert self.processorPriorityError.description == "updated"

        assert self.processorPriorityError.update({"unknownKey": 1}) == False
        assert self.processorPriorityError.update("not_a_dict") == False
        assert self.processorPriorityError.update({"readOnly": True}) == True
        assert self.processorPriorityError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorPriorityError.to_dict()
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
        assert data["checksum"] == self.processorPriorityError.checksum
        assert "checksum" not in self.processorPriorityError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorPriorityError(readOnly=False)
        assert target.from_dict(self.processorPriorityError.to_dict()) == True
        assert target == self.processorPriorityError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorPriorityError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorPriorityError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorPriorityError)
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
        assert self.processorPriorityError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorPriorityError.uuid == "restored-uuid"
        assert self.processorPriorityError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorPriorityError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorPriorityError.checksum
        assert self.processorPriorityError.restore_identity({}) == False
        assert self.processorPriorityError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorPriorityError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorPriorityError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorPriorityError.clone()
            assert clone.uuid != self.processorPriorityError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorPriorityError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorPriorityError = self.build_processorPriorityError(readOnly=True)
        assert lockedProcessorPriorityError.unlock() == True
        assert lockedProcessorPriorityError.instanceVersion == 2
        assert lockedProcessorPriorityError.unlock() == False
        assert lockedProcessorPriorityError.instanceVersion == 2
