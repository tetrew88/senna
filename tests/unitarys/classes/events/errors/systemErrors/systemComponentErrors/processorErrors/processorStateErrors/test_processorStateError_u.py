"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorStateError import *

class Test_processorStateError_u(unittest.TestCase):
    """
        testing class of the ProcessorStateError

            attribute:
                processorStateError: class to test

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

    def build_processorStateError(self, readOnly: bool = False):
        return ProcessorStateError(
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
            eventType="processorStateError",
            event="processor state error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorStateError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorStateError",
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
            self.processorStateError = self.build_processorStateError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorStateError, ProcessorStateError)
        assert isinstance(self.processorStateError, ProcessorError)
        assert isinstance(self.processorStateError, ProcessorEvent)
        assert isinstance(self.processorStateError, SystemComponentStateError)
        assert isinstance(self.processorStateError, SystemComponentError)
        assert isinstance(self.processorStateError, SystemComponentEvent)
        assert isinstance(self.processorStateError, ClassStateError)
        assert isinstance(self.processorStateError, ClassStateEvent)
        assert isinstance(self.processorStateError, ClassError)
        assert isinstance(self.processorStateError, ClassEvent)
        assert isinstance(self.processorStateError, Error)
        assert isinstance(self.processorStateError, Event)
        assert isinstance(self.processorStateError, MainClass)
        assert isinstance(self.processorStateError, Exception)

        assert self.processorStateError.id == 1
        assert self.processorStateError.stateName == "readOnly"
        assert self.processorStateError.oldState == "False"
        assert self.processorStateError.newState == "True"
        assert self.processorStateError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorStateError.targetProcessorUsagePercentage == 12.5
        assert self.processorStateError.targetComponentName == "test component"
        assert self.processorStateError.targetComponentType == "graphicCard"
        assert self.processorStateError.targetSystemId == 7
        assert self.processorStateError.targetId == 42
        assert self.processorStateError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorStateError.targetClassName == "TestTarget"
        assert self.processorStateError.targetClassId == 10
        assert self.processorStateError.targetClassCode == 256
        assert self.processorStateError.eventType == "processorStateError"
        assert self.processorStateError.event == "processor state error"
        assert self.processorStateError.classType == "ProcessorStateError"
        assert self.processorStateError.className == "ProcessorStateError"
        assert self.processorStateError.isConform == True

    def test_creation(self):
        defaultProcessorStateError = ProcessorStateError()
        assert defaultProcessorStateError.id == 0
        assert defaultProcessorStateError.readOnly == True
        assert defaultProcessorStateError.stateName == ""
        assert defaultProcessorStateError.oldState == ""
        assert defaultProcessorStateError.newState == ""
        assert defaultProcessorStateError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorStateError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorStateError.targetComponentName == ""
        assert defaultProcessorStateError.targetComponentType == ""
        assert defaultProcessorStateError.targetSystemId == 0
        assert defaultProcessorStateError.targetId == 0
        assert defaultProcessorStateError.targetClassUuid == ""
        assert defaultProcessorStateError.targetClassName == ""
        assert defaultProcessorStateError.targetClassId == 0
        assert defaultProcessorStateError.targetClassCode == 0
        assert defaultProcessorStateError.eventType == "processorStateError"
        assert defaultProcessorStateError.event == "processor state error"
        assert defaultProcessorStateError.eventCode == 0
        assert defaultProcessorStateError.eventLevel == 0
        assert defaultProcessorStateError.classType == "ProcessorStateError"
        assert defaultProcessorStateError.className == "ProcessorStateError"
        assert defaultProcessorStateError.isConform == True

        with self.assertRaises(ProcessorStateError):
            raise defaultProcessorStateError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorStateError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorStateError
        with self.assertRaises(SystemComponentStateError):
            raise defaultProcessorStateError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorStateError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorStateError
        with self.assertRaises(ClassStateError):
            raise defaultProcessorStateError
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorStateError
        with self.assertRaises(ClassError):
            raise defaultProcessorStateError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorStateError
        with self.assertRaises(Error):
            raise defaultProcessorStateError
        with self.assertRaises(Event):
            raise defaultProcessorStateError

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
                ProcessorStateError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorStateError.to_dict()
        createdProcessorStateError = ProcessorStateError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorStateError, ProcessorStateError)
        assert createdProcessorStateError == self.processorStateError
        assert createdProcessorStateError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorStateError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorStateError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorStateError = ProcessorStateError.__init_from_json__(self.processorStateError.to_json())
        assert isinstance(createdProcessorStateError, ProcessorStateError)
        assert createdProcessorStateError == self.processorStateError

        with self.assertRaises(TypeError):
            ProcessorStateError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorStateError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorStateError = ProcessorStateError.__init_from_bytes__(self.processorStateError.to_bytes())
        assert isinstance(createdProcessorStateError, ProcessorStateError)
        assert createdProcessorStateError == self.processorStateError

        with self.assertRaises(TypeError):
            ProcessorStateError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorStateError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorStateError, attributeName, newValue)
            assert getattr(self.processorStateError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorStateError, attributeName, badValue)
            assert getattr(self.processorStateError, attributeName) == newValue

            self.processorStateError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorStateError, attributeName, newValue)
            self.processorStateError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorStateError.check_attributes_conformity() == True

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
            value = getattr(self.processorStateError, attributeName)
            setattr(self.processorStateError, f"_{attributeName}", badValue)
            assert getattr(self.processorStateError, f"check_{attributeName}_conformity")() == False
            assert self.processorStateError.check_attributes_conformity() == False
            assert self.processorStateError.isConform == False
            assert str(self.processorStateError) == NOT_CONFORM_TEXT

            setattr(self.processorStateError, f"_{attributeName}", value)
            assert getattr(self.processorStateError, f"check_{attributeName}_conformity")() == True
            assert self.processorStateError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorStateError.set_target_from_instance(source) == True
        assert self.processorStateError.targetId == 55
        assert self.processorStateError.targetClassUuid == source.uuid
        assert self.processorStateError.targetClassName == source.className
        assert self.processorStateError.targetClassId == 12
        assert self.processorStateError.targetClassCode == 0x120
        assert self.processorStateError.targetComponentName == source.componentName
        assert self.processorStateError.targetComponentType == source.componentType
        assert self.processorStateError.targetSystemId == source.systemId
        assert self.processorStateError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorStateError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorStateError.set_target_from_instance(badSource) == False
        assert self.processorStateError.targetId == 55

        source._componentName = 123
        assert self.processorStateError.set_target_from_instance(source) == False

        self.processorStateError.lock()
        assert self.processorStateError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorStateError.set_target_from_component(source) == True
        assert self.processorStateError.targetId == 55
        assert self.processorStateError.targetClassUuid == source.uuid
        assert self.processorStateError.targetClassName == source.className
        assert self.processorStateError.targetClassId == 12
        assert self.processorStateError.targetClassCode == 0x120
        assert self.processorStateError.targetComponentName == source.componentName
        assert self.processorStateError.targetComponentType == source.componentType
        assert self.processorStateError.targetSystemId == source.systemId
        assert self.processorStateError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorStateError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorStateError.set_target_from_component(badSource) == False
        assert self.processorStateError.targetId == 55

        source._componentName = 123
        assert self.processorStateError.set_target_from_component(source) == False

        self.processorStateError.lock()
        assert self.processorStateError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorStateError.update({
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
        assert self.processorStateError.stateName == "isActive"
        assert self.processorStateError.oldState == "old"
        assert self.processorStateError.newState == "new"
        assert self.processorStateError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorStateError.targetProcessorUsagePercentage == 95.5
        assert self.processorStateError.targetComponentName == "new component"
        assert self.processorStateError.targetComponentType == "soundCard"
        assert self.processorStateError.targetSystemId == 8
        assert self.processorStateError.targetId == 43
        assert self.processorStateError.targetClassUuid == "new-target-uuid"
        assert self.processorStateError.targetClassName == "NewTarget"
        assert self.processorStateError.targetClassId == 11
        assert self.processorStateError.targetClassCode == 257
        assert self.processorStateError.description == "updated"

        assert self.processorStateError.update({"unknownKey": 1}) == False
        assert self.processorStateError.update("not_a_dict") == False
        assert self.processorStateError.update({"readOnly": True}) == True
        assert self.processorStateError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorStateError.to_dict()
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
        assert data["checksum"] == self.processorStateError.checksum
        assert "checksum" not in self.processorStateError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorStateError(readOnly=False)
        assert target.from_dict(self.processorStateError.to_dict()) == True
        assert target == self.processorStateError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorStateError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorStateError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorStateError)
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
        assert self.processorStateError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorStateError.uuid == "restored-uuid"
        assert self.processorStateError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorStateError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorStateError.checksum
        assert self.processorStateError.restore_identity({}) == False
        assert self.processorStateError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorStateError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorStateError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorStateError.clone()
            assert clone.uuid != self.processorStateError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorStateError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorStateError = self.build_processorStateError(readOnly=True)
        assert lockedProcessorStateError.unlock() == True
        assert lockedProcessorStateError.instanceVersion == 2
        assert lockedProcessorStateError.unlock() == False
        assert lockedProcessorStateError.instanceVersion == 2
