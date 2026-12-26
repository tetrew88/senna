"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorUnlockedError import *

class Test_processorUnlockedError_u(unittest.TestCase):
    """
        testing class of the ProcessorUnlockedError

            attribute:
                processorUnlockedError: class to test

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

    def build_processorUnlockedError(self, readOnly: bool = False):
        return ProcessorUnlockedError(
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
            eventType="processorUnlockedError",
            event="processor unlocked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorUnlockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorUnlockedError",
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
            self.processorUnlockedError = self.build_processorUnlockedError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorUnlockedError, ProcessorUnlockedError)
        assert isinstance(self.processorUnlockedError, ProcessorStateError)
        assert isinstance(self.processorUnlockedError, ProcessorError)
        assert isinstance(self.processorUnlockedError, ProcessorEvent)
        assert isinstance(self.processorUnlockedError, SystemComponentUnlockedError)
        assert isinstance(self.processorUnlockedError, SystemComponentStateError)
        assert isinstance(self.processorUnlockedError, SystemComponentError)
        assert isinstance(self.processorUnlockedError, SystemComponentEvent)
        assert isinstance(self.processorUnlockedError, ClassStateError)
        assert isinstance(self.processorUnlockedError, ClassStateEvent)
        assert isinstance(self.processorUnlockedError, ClassError)
        assert isinstance(self.processorUnlockedError, ClassEvent)
        assert isinstance(self.processorUnlockedError, Error)
        assert isinstance(self.processorUnlockedError, Event)
        assert isinstance(self.processorUnlockedError, MainClass)
        assert isinstance(self.processorUnlockedError, Exception)

        assert self.processorUnlockedError.id == 1
        assert self.processorUnlockedError.stateName == "readOnly"
        assert self.processorUnlockedError.oldState == "False"
        assert self.processorUnlockedError.newState == "True"
        assert self.processorUnlockedError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorUnlockedError.targetProcessorUsagePercentage == 12.5
        assert self.processorUnlockedError.targetComponentName == "test component"
        assert self.processorUnlockedError.targetComponentType == "graphicCard"
        assert self.processorUnlockedError.targetSystemId == 7
        assert self.processorUnlockedError.targetId == 42
        assert self.processorUnlockedError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorUnlockedError.targetClassName == "TestTarget"
        assert self.processorUnlockedError.targetClassId == 10
        assert self.processorUnlockedError.targetClassCode == 256
        assert self.processorUnlockedError.eventType == "processorUnlockedError"
        assert self.processorUnlockedError.event == "processor unlocked error"
        assert self.processorUnlockedError.classType == "ProcessorUnlockedError"
        assert self.processorUnlockedError.className == "ProcessorUnlockedError"
        assert self.processorUnlockedError.isConform == True

    def test_creation(self):
        defaultProcessorUnlockedError = ProcessorUnlockedError()
        assert defaultProcessorUnlockedError.id == 0
        assert defaultProcessorUnlockedError.readOnly == True
        assert defaultProcessorUnlockedError.stateName == "readOnly"
        assert defaultProcessorUnlockedError.oldState == "False"
        assert defaultProcessorUnlockedError.newState == "True"
        assert defaultProcessorUnlockedError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorUnlockedError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorUnlockedError.targetComponentName == ""
        assert defaultProcessorUnlockedError.targetComponentType == ""
        assert defaultProcessorUnlockedError.targetSystemId == 0
        assert defaultProcessorUnlockedError.targetId == 0
        assert defaultProcessorUnlockedError.targetClassUuid == ""
        assert defaultProcessorUnlockedError.targetClassName == ""
        assert defaultProcessorUnlockedError.targetClassId == 0
        assert defaultProcessorUnlockedError.targetClassCode == 0
        assert defaultProcessorUnlockedError.eventType == "processorStateError"
        assert defaultProcessorUnlockedError.event == "processor unlocked error"
        assert defaultProcessorUnlockedError.eventCode == 409
        assert defaultProcessorUnlockedError.eventLevel == 2
        assert defaultProcessorUnlockedError.classType == "ProcessorUnlockedError"
        assert defaultProcessorUnlockedError.className == "ProcessorUnlockedError"
        assert defaultProcessorUnlockedError.isConform == True

        with self.assertRaises(ProcessorUnlockedError):
            raise defaultProcessorUnlockedError
        with self.assertRaises(ProcessorStateError):
            raise defaultProcessorUnlockedError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorUnlockedError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorUnlockedError
        with self.assertRaises(SystemComponentUnlockedError):
            raise defaultProcessorUnlockedError
        with self.assertRaises(SystemComponentStateError):
            raise defaultProcessorUnlockedError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorUnlockedError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorUnlockedError
        with self.assertRaises(ClassStateError):
            raise defaultProcessorUnlockedError
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorUnlockedError
        with self.assertRaises(ClassError):
            raise defaultProcessorUnlockedError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorUnlockedError
        with self.assertRaises(Error):
            raise defaultProcessorUnlockedError
        with self.assertRaises(Event):
            raise defaultProcessorUnlockedError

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
                ProcessorUnlockedError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorUnlockedError.to_dict()
        createdProcessorUnlockedError = ProcessorUnlockedError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorUnlockedError, ProcessorUnlockedError)
        assert createdProcessorUnlockedError == self.processorUnlockedError
        assert createdProcessorUnlockedError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorUnlockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorUnlockedError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorUnlockedError = ProcessorUnlockedError.__init_from_json__(self.processorUnlockedError.to_json())
        assert isinstance(createdProcessorUnlockedError, ProcessorUnlockedError)
        assert createdProcessorUnlockedError == self.processorUnlockedError

        with self.assertRaises(TypeError):
            ProcessorUnlockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorUnlockedError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorUnlockedError = ProcessorUnlockedError.__init_from_bytes__(self.processorUnlockedError.to_bytes())
        assert isinstance(createdProcessorUnlockedError, ProcessorUnlockedError)
        assert createdProcessorUnlockedError == self.processorUnlockedError

        with self.assertRaises(TypeError):
            ProcessorUnlockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorUnlockedError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorUnlockedError, attributeName, newValue)
            assert getattr(self.processorUnlockedError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorUnlockedError, attributeName, badValue)
            assert getattr(self.processorUnlockedError, attributeName) == newValue

            self.processorUnlockedError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorUnlockedError, attributeName, newValue)
            self.processorUnlockedError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorUnlockedError.check_attributes_conformity() == True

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
            value = getattr(self.processorUnlockedError, attributeName)
            setattr(self.processorUnlockedError, f"_{attributeName}", badValue)
            assert getattr(self.processorUnlockedError, f"check_{attributeName}_conformity")() == False
            assert self.processorUnlockedError.check_attributes_conformity() == False
            assert self.processorUnlockedError.isConform == False
            assert str(self.processorUnlockedError) == NOT_CONFORM_TEXT

            setattr(self.processorUnlockedError, f"_{attributeName}", value)
            assert getattr(self.processorUnlockedError, f"check_{attributeName}_conformity")() == True
            assert self.processorUnlockedError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorUnlockedError.set_target_from_instance(source) == True
        assert self.processorUnlockedError.targetId == 55
        assert self.processorUnlockedError.targetClassUuid == source.uuid
        assert self.processorUnlockedError.targetClassName == source.className
        assert self.processorUnlockedError.targetClassId == 12
        assert self.processorUnlockedError.targetClassCode == 0x120
        assert self.processorUnlockedError.targetComponentName == source.componentName
        assert self.processorUnlockedError.targetComponentType == source.componentType
        assert self.processorUnlockedError.targetSystemId == source.systemId
        assert self.processorUnlockedError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorUnlockedError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorUnlockedError.set_target_from_instance(badSource) == False
        assert self.processorUnlockedError.targetId == 55

        source._componentName = 123
        assert self.processorUnlockedError.set_target_from_instance(source) == False

        self.processorUnlockedError.lock()
        assert self.processorUnlockedError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorUnlockedError.set_target_from_component(source) == True
        assert self.processorUnlockedError.targetId == 55
        assert self.processorUnlockedError.targetClassUuid == source.uuid
        assert self.processorUnlockedError.targetClassName == source.className
        assert self.processorUnlockedError.targetClassId == 12
        assert self.processorUnlockedError.targetClassCode == 0x120
        assert self.processorUnlockedError.targetComponentName == source.componentName
        assert self.processorUnlockedError.targetComponentType == source.componentType
        assert self.processorUnlockedError.targetSystemId == source.systemId
        assert self.processorUnlockedError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorUnlockedError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorUnlockedError.set_target_from_component(badSource) == False
        assert self.processorUnlockedError.targetId == 55

        source._componentName = 123
        assert self.processorUnlockedError.set_target_from_component(source) == False

        self.processorUnlockedError.lock()
        assert self.processorUnlockedError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorUnlockedError.update({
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
        assert self.processorUnlockedError.stateName == "isActive"
        assert self.processorUnlockedError.oldState == "old"
        assert self.processorUnlockedError.newState == "new"
        assert self.processorUnlockedError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorUnlockedError.targetProcessorUsagePercentage == 95.5
        assert self.processorUnlockedError.targetComponentName == "new component"
        assert self.processorUnlockedError.targetComponentType == "soundCard"
        assert self.processorUnlockedError.targetSystemId == 8
        assert self.processorUnlockedError.targetId == 43
        assert self.processorUnlockedError.targetClassUuid == "new-target-uuid"
        assert self.processorUnlockedError.targetClassName == "NewTarget"
        assert self.processorUnlockedError.targetClassId == 11
        assert self.processorUnlockedError.targetClassCode == 257
        assert self.processorUnlockedError.description == "updated"

        assert self.processorUnlockedError.update({"unknownKey": 1}) == False
        assert self.processorUnlockedError.update("not_a_dict") == False
        assert self.processorUnlockedError.update({"readOnly": True}) == True
        assert self.processorUnlockedError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorUnlockedError.to_dict()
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
        assert data["checksum"] == self.processorUnlockedError.checksum
        assert "checksum" not in self.processorUnlockedError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorUnlockedError(readOnly=False)
        assert target.from_dict(self.processorUnlockedError.to_dict()) == True
        assert target == self.processorUnlockedError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorUnlockedError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorUnlockedError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorUnlockedError)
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
        assert self.processorUnlockedError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorUnlockedError.uuid == "restored-uuid"
        assert self.processorUnlockedError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorUnlockedError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorUnlockedError.checksum
        assert self.processorUnlockedError.restore_identity({}) == False
        assert self.processorUnlockedError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorUnlockedError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorUnlockedError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorUnlockedError.clone()
            assert clone.uuid != self.processorUnlockedError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorUnlockedError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorUnlockedError = self.build_processorUnlockedError(readOnly=True)
        assert lockedProcessorUnlockedError.unlock() == True
        assert lockedProcessorUnlockedError.instanceVersion == 2
        assert lockedProcessorUnlockedError.unlock() == False
        assert lockedProcessorUnlockedError.instanceVersion == 2
