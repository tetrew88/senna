"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorActiveError import *

class Test_processorActiveError_u(unittest.TestCase):
    """
        testing class of the ProcessorActiveError

            attribute:
                processorActiveError: class to test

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

    def build_processorActiveError(self, readOnly: bool = False):
        return ProcessorActiveError(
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
            eventType="processorActiveError",
            event="processor active error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorActiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorActiveError",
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
            self.processorActiveError = self.build_processorActiveError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorActiveError, ProcessorActiveError)
        assert isinstance(self.processorActiveError, ProcessorStateError)
        assert isinstance(self.processorActiveError, ProcessorError)
        assert isinstance(self.processorActiveError, ProcessorEvent)
        assert isinstance(self.processorActiveError, SystemComponentActiveError)
        assert isinstance(self.processorActiveError, SystemComponentStateError)
        assert isinstance(self.processorActiveError, SystemComponentError)
        assert isinstance(self.processorActiveError, SystemComponentEvent)
        assert isinstance(self.processorActiveError, ClassStateError)
        assert isinstance(self.processorActiveError, ClassStateEvent)
        assert isinstance(self.processorActiveError, ClassError)
        assert isinstance(self.processorActiveError, ClassEvent)
        assert isinstance(self.processorActiveError, Error)
        assert isinstance(self.processorActiveError, Event)
        assert isinstance(self.processorActiveError, MainClass)
        assert isinstance(self.processorActiveError, Exception)

        assert self.processorActiveError.id == 1
        assert self.processorActiveError.stateName == "readOnly"
        assert self.processorActiveError.oldState == "False"
        assert self.processorActiveError.newState == "True"
        assert self.processorActiveError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorActiveError.targetProcessorUsagePercentage == 12.5
        assert self.processorActiveError.targetComponentName == "test component"
        assert self.processorActiveError.targetComponentType == "graphicCard"
        assert self.processorActiveError.targetSystemId == 7
        assert self.processorActiveError.targetId == 42
        assert self.processorActiveError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorActiveError.targetClassName == "TestTarget"
        assert self.processorActiveError.targetClassId == 10
        assert self.processorActiveError.targetClassCode == 256
        assert self.processorActiveError.eventType == "processorActiveError"
        assert self.processorActiveError.event == "processor active error"
        assert self.processorActiveError.classType == "ProcessorActiveError"
        assert self.processorActiveError.className == "ProcessorActiveError"
        assert self.processorActiveError.isConform == True

    def test_creation(self):
        defaultProcessorActiveError = ProcessorActiveError()
        assert defaultProcessorActiveError.id == 0
        assert defaultProcessorActiveError.readOnly == True
        assert defaultProcessorActiveError.stateName == "isActive"
        assert defaultProcessorActiveError.oldState == "True"
        assert defaultProcessorActiveError.newState == "False"
        assert defaultProcessorActiveError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorActiveError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorActiveError.targetComponentName == ""
        assert defaultProcessorActiveError.targetComponentType == ""
        assert defaultProcessorActiveError.targetSystemId == 0
        assert defaultProcessorActiveError.targetId == 0
        assert defaultProcessorActiveError.targetClassUuid == ""
        assert defaultProcessorActiveError.targetClassName == ""
        assert defaultProcessorActiveError.targetClassId == 0
        assert defaultProcessorActiveError.targetClassCode == 0
        assert defaultProcessorActiveError.eventType == "processorStateError"
        assert defaultProcessorActiveError.event == "processor active error"
        assert defaultProcessorActiveError.eventCode == 409
        assert defaultProcessorActiveError.eventLevel == 2
        assert defaultProcessorActiveError.classType == "ProcessorActiveError"
        assert defaultProcessorActiveError.className == "ProcessorActiveError"
        assert defaultProcessorActiveError.isConform == True

        with self.assertRaises(ProcessorActiveError):
            raise defaultProcessorActiveError
        with self.assertRaises(ProcessorStateError):
            raise defaultProcessorActiveError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorActiveError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorActiveError
        with self.assertRaises(SystemComponentActiveError):
            raise defaultProcessorActiveError
        with self.assertRaises(SystemComponentStateError):
            raise defaultProcessorActiveError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorActiveError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorActiveError
        with self.assertRaises(ClassStateError):
            raise defaultProcessorActiveError
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorActiveError
        with self.assertRaises(ClassError):
            raise defaultProcessorActiveError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorActiveError
        with self.assertRaises(Error):
            raise defaultProcessorActiveError
        with self.assertRaises(Event):
            raise defaultProcessorActiveError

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
                ProcessorActiveError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorActiveError.to_dict()
        createdProcessorActiveError = ProcessorActiveError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorActiveError, ProcessorActiveError)
        assert createdProcessorActiveError == self.processorActiveError
        assert createdProcessorActiveError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorActiveError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorActiveError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorActiveError = ProcessorActiveError.__init_from_json__(self.processorActiveError.to_json())
        assert isinstance(createdProcessorActiveError, ProcessorActiveError)
        assert createdProcessorActiveError == self.processorActiveError

        with self.assertRaises(TypeError):
            ProcessorActiveError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorActiveError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorActiveError = ProcessorActiveError.__init_from_bytes__(self.processorActiveError.to_bytes())
        assert isinstance(createdProcessorActiveError, ProcessorActiveError)
        assert createdProcessorActiveError == self.processorActiveError

        with self.assertRaises(TypeError):
            ProcessorActiveError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorActiveError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorActiveError, attributeName, newValue)
            assert getattr(self.processorActiveError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorActiveError, attributeName, badValue)
            assert getattr(self.processorActiveError, attributeName) == newValue

            self.processorActiveError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorActiveError, attributeName, newValue)
            self.processorActiveError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorActiveError.check_attributes_conformity() == True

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
            value = getattr(self.processorActiveError, attributeName)
            setattr(self.processorActiveError, f"_{attributeName}", badValue)
            assert getattr(self.processorActiveError, f"check_{attributeName}_conformity")() == False
            assert self.processorActiveError.check_attributes_conformity() == False
            assert self.processorActiveError.isConform == False
            assert str(self.processorActiveError) == NOT_CONFORM_TEXT

            setattr(self.processorActiveError, f"_{attributeName}", value)
            assert getattr(self.processorActiveError, f"check_{attributeName}_conformity")() == True
            assert self.processorActiveError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorActiveError.set_target_from_instance(source) == True
        assert self.processorActiveError.targetId == 55
        assert self.processorActiveError.targetClassUuid == source.uuid
        assert self.processorActiveError.targetClassName == source.className
        assert self.processorActiveError.targetClassId == 12
        assert self.processorActiveError.targetClassCode == 0x120
        assert self.processorActiveError.targetComponentName == source.componentName
        assert self.processorActiveError.targetComponentType == source.componentType
        assert self.processorActiveError.targetSystemId == source.systemId
        assert self.processorActiveError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorActiveError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorActiveError.set_target_from_instance(badSource) == False
        assert self.processorActiveError.targetId == 55

        source._componentName = 123
        assert self.processorActiveError.set_target_from_instance(source) == False

        self.processorActiveError.lock()
        assert self.processorActiveError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorActiveError.set_target_from_component(source) == True
        assert self.processorActiveError.targetId == 55
        assert self.processorActiveError.targetClassUuid == source.uuid
        assert self.processorActiveError.targetClassName == source.className
        assert self.processorActiveError.targetClassId == 12
        assert self.processorActiveError.targetClassCode == 0x120
        assert self.processorActiveError.targetComponentName == source.componentName
        assert self.processorActiveError.targetComponentType == source.componentType
        assert self.processorActiveError.targetSystemId == source.systemId
        assert self.processorActiveError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorActiveError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorActiveError.set_target_from_component(badSource) == False
        assert self.processorActiveError.targetId == 55

        source._componentName = 123
        assert self.processorActiveError.set_target_from_component(source) == False

        self.processorActiveError.lock()
        assert self.processorActiveError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorActiveError.update({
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
        assert self.processorActiveError.stateName == "isActive"
        assert self.processorActiveError.oldState == "old"
        assert self.processorActiveError.newState == "new"
        assert self.processorActiveError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorActiveError.targetProcessorUsagePercentage == 95.5
        assert self.processorActiveError.targetComponentName == "new component"
        assert self.processorActiveError.targetComponentType == "soundCard"
        assert self.processorActiveError.targetSystemId == 8
        assert self.processorActiveError.targetId == 43
        assert self.processorActiveError.targetClassUuid == "new-target-uuid"
        assert self.processorActiveError.targetClassName == "NewTarget"
        assert self.processorActiveError.targetClassId == 11
        assert self.processorActiveError.targetClassCode == 257
        assert self.processorActiveError.description == "updated"

        assert self.processorActiveError.update({"unknownKey": 1}) == False
        assert self.processorActiveError.update("not_a_dict") == False
        assert self.processorActiveError.update({"readOnly": True}) == True
        assert self.processorActiveError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorActiveError.to_dict()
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
        assert data["checksum"] == self.processorActiveError.checksum
        assert "checksum" not in self.processorActiveError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorActiveError(readOnly=False)
        assert target.from_dict(self.processorActiveError.to_dict()) == True
        assert target == self.processorActiveError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorActiveError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorActiveError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorActiveError)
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
        assert self.processorActiveError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorActiveError.uuid == "restored-uuid"
        assert self.processorActiveError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorActiveError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorActiveError.checksum
        assert self.processorActiveError.restore_identity({}) == False
        assert self.processorActiveError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorActiveError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorActiveError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorActiveError.clone()
            assert clone.uuid != self.processorActiveError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorActiveError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorActiveError = self.build_processorActiveError(readOnly=True)
        assert lockedProcessorActiveError.unlock() == True
        assert lockedProcessorActiveError.instanceVersion == 2
        assert lockedProcessorActiveError.unlock() == False
        assert lockedProcessorActiveError.instanceVersion == 2
