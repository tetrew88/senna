"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorLockedError import *

class Test_processorLockedError_u(unittest.TestCase):
    """
        testing class of the ProcessorLockedError

            attribute:
                processorLockedError: class to test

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

    def build_processorLockedError(self, readOnly: bool = False):
        return ProcessorLockedError(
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
            eventType="processorLockedError",
            event="processor locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorLockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorLockedError",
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
            self.processorLockedError = self.build_processorLockedError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorLockedError, ProcessorLockedError)
        assert isinstance(self.processorLockedError, ProcessorStateError)
        assert isinstance(self.processorLockedError, ProcessorError)
        assert isinstance(self.processorLockedError, ProcessorEvent)
        assert isinstance(self.processorLockedError, SystemComponentLockedError)
        assert isinstance(self.processorLockedError, SystemComponentStateError)
        assert isinstance(self.processorLockedError, SystemComponentError)
        assert isinstance(self.processorLockedError, SystemComponentEvent)
        assert isinstance(self.processorLockedError, ClassStateError)
        assert isinstance(self.processorLockedError, ClassStateEvent)
        assert isinstance(self.processorLockedError, ClassError)
        assert isinstance(self.processorLockedError, ClassEvent)
        assert isinstance(self.processorLockedError, Error)
        assert isinstance(self.processorLockedError, Event)
        assert isinstance(self.processorLockedError, MainClass)
        assert isinstance(self.processorLockedError, Exception)

        assert self.processorLockedError.id == 1
        assert self.processorLockedError.stateName == "readOnly"
        assert self.processorLockedError.oldState == "False"
        assert self.processorLockedError.newState == "True"
        assert self.processorLockedError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorLockedError.targetProcessorUsagePercentage == 12.5
        assert self.processorLockedError.targetComponentName == "test component"
        assert self.processorLockedError.targetComponentType == "graphicCard"
        assert self.processorLockedError.targetSystemId == 7
        assert self.processorLockedError.targetId == 42
        assert self.processorLockedError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorLockedError.targetClassName == "TestTarget"
        assert self.processorLockedError.targetClassId == 10
        assert self.processorLockedError.targetClassCode == 256
        assert self.processorLockedError.eventType == "processorLockedError"
        assert self.processorLockedError.event == "processor locked error"
        assert self.processorLockedError.classType == "ProcessorLockedError"
        assert self.processorLockedError.className == "ProcessorLockedError"
        assert self.processorLockedError.isConform == True

    def test_creation(self):
        defaultProcessorLockedError = ProcessorLockedError()
        assert defaultProcessorLockedError.id == 0
        assert defaultProcessorLockedError.readOnly == True
        assert defaultProcessorLockedError.stateName == "readOnly"
        assert defaultProcessorLockedError.oldState == "True"
        assert defaultProcessorLockedError.newState == "False"
        assert defaultProcessorLockedError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorLockedError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorLockedError.targetComponentName == ""
        assert defaultProcessorLockedError.targetComponentType == ""
        assert defaultProcessorLockedError.targetSystemId == 0
        assert defaultProcessorLockedError.targetId == 0
        assert defaultProcessorLockedError.targetClassUuid == ""
        assert defaultProcessorLockedError.targetClassName == ""
        assert defaultProcessorLockedError.targetClassId == 0
        assert defaultProcessorLockedError.targetClassCode == 0
        assert defaultProcessorLockedError.eventType == "processorStateError"
        assert defaultProcessorLockedError.event == "processor locked error"
        assert defaultProcessorLockedError.eventCode == 423
        assert defaultProcessorLockedError.eventLevel == 2
        assert defaultProcessorLockedError.classType == "ProcessorLockedError"
        assert defaultProcessorLockedError.className == "ProcessorLockedError"
        assert defaultProcessorLockedError.isConform == True

        with self.assertRaises(ProcessorLockedError):
            raise defaultProcessorLockedError
        with self.assertRaises(ProcessorStateError):
            raise defaultProcessorLockedError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorLockedError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorLockedError
        with self.assertRaises(SystemComponentLockedError):
            raise defaultProcessorLockedError
        with self.assertRaises(SystemComponentStateError):
            raise defaultProcessorLockedError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorLockedError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorLockedError
        with self.assertRaises(ClassStateError):
            raise defaultProcessorLockedError
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorLockedError
        with self.assertRaises(ClassError):
            raise defaultProcessorLockedError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorLockedError
        with self.assertRaises(Error):
            raise defaultProcessorLockedError
        with self.assertRaises(Event):
            raise defaultProcessorLockedError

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
                ProcessorLockedError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorLockedError.to_dict()
        createdProcessorLockedError = ProcessorLockedError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorLockedError, ProcessorLockedError)
        assert createdProcessorLockedError == self.processorLockedError
        assert createdProcessorLockedError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorLockedError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorLockedError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorLockedError = ProcessorLockedError.__init_from_json__(self.processorLockedError.to_json())
        assert isinstance(createdProcessorLockedError, ProcessorLockedError)
        assert createdProcessorLockedError == self.processorLockedError

        with self.assertRaises(TypeError):
            ProcessorLockedError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorLockedError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorLockedError = ProcessorLockedError.__init_from_bytes__(self.processorLockedError.to_bytes())
        assert isinstance(createdProcessorLockedError, ProcessorLockedError)
        assert createdProcessorLockedError == self.processorLockedError

        with self.assertRaises(TypeError):
            ProcessorLockedError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorLockedError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorLockedError, attributeName, newValue)
            assert getattr(self.processorLockedError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorLockedError, attributeName, badValue)
            assert getattr(self.processorLockedError, attributeName) == newValue

            self.processorLockedError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorLockedError, attributeName, newValue)
            self.processorLockedError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorLockedError.check_attributes_conformity() == True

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
            value = getattr(self.processorLockedError, attributeName)
            setattr(self.processorLockedError, f"_{attributeName}", badValue)
            assert getattr(self.processorLockedError, f"check_{attributeName}_conformity")() == False
            assert self.processorLockedError.check_attributes_conformity() == False
            assert self.processorLockedError.isConform == False
            assert str(self.processorLockedError) == NOT_CONFORM_TEXT

            setattr(self.processorLockedError, f"_{attributeName}", value)
            assert getattr(self.processorLockedError, f"check_{attributeName}_conformity")() == True
            assert self.processorLockedError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorLockedError.set_target_from_instance(source) == True
        assert self.processorLockedError.targetId == 55
        assert self.processorLockedError.targetClassUuid == source.uuid
        assert self.processorLockedError.targetClassName == source.className
        assert self.processorLockedError.targetClassId == 12
        assert self.processorLockedError.targetClassCode == 0x120
        assert self.processorLockedError.targetComponentName == source.componentName
        assert self.processorLockedError.targetComponentType == source.componentType
        assert self.processorLockedError.targetSystemId == source.systemId
        assert self.processorLockedError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLockedError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorLockedError.set_target_from_instance(badSource) == False
        assert self.processorLockedError.targetId == 55

        source._componentName = 123
        assert self.processorLockedError.set_target_from_instance(source) == False

        self.processorLockedError.lock()
        assert self.processorLockedError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorLockedError.set_target_from_component(source) == True
        assert self.processorLockedError.targetId == 55
        assert self.processorLockedError.targetClassUuid == source.uuid
        assert self.processorLockedError.targetClassName == source.className
        assert self.processorLockedError.targetClassId == 12
        assert self.processorLockedError.targetClassCode == 0x120
        assert self.processorLockedError.targetComponentName == source.componentName
        assert self.processorLockedError.targetComponentType == source.componentType
        assert self.processorLockedError.targetSystemId == source.systemId
        assert self.processorLockedError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorLockedError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorLockedError.set_target_from_component(badSource) == False
        assert self.processorLockedError.targetId == 55

        source._componentName = 123
        assert self.processorLockedError.set_target_from_component(source) == False

        self.processorLockedError.lock()
        assert self.processorLockedError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorLockedError.update({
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
        assert self.processorLockedError.stateName == "isActive"
        assert self.processorLockedError.oldState == "old"
        assert self.processorLockedError.newState == "new"
        assert self.processorLockedError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorLockedError.targetProcessorUsagePercentage == 95.5
        assert self.processorLockedError.targetComponentName == "new component"
        assert self.processorLockedError.targetComponentType == "soundCard"
        assert self.processorLockedError.targetSystemId == 8
        assert self.processorLockedError.targetId == 43
        assert self.processorLockedError.targetClassUuid == "new-target-uuid"
        assert self.processorLockedError.targetClassName == "NewTarget"
        assert self.processorLockedError.targetClassId == 11
        assert self.processorLockedError.targetClassCode == 257
        assert self.processorLockedError.description == "updated"

        assert self.processorLockedError.update({"unknownKey": 1}) == False
        assert self.processorLockedError.update("not_a_dict") == False
        assert self.processorLockedError.update({"readOnly": True}) == True
        assert self.processorLockedError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorLockedError.to_dict()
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
        assert data["checksum"] == self.processorLockedError.checksum
        assert "checksum" not in self.processorLockedError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorLockedError(readOnly=False)
        assert target.from_dict(self.processorLockedError.to_dict()) == True
        assert target == self.processorLockedError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorLockedError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorLockedError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorLockedError)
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
        assert self.processorLockedError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorLockedError.uuid == "restored-uuid"
        assert self.processorLockedError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorLockedError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorLockedError.checksum
        assert self.processorLockedError.restore_identity({}) == False
        assert self.processorLockedError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorLockedError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorLockedError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorLockedError.clone()
            assert clone.uuid != self.processorLockedError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorLockedError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorLockedError = self.build_processorLockedError(readOnly=True)
        assert lockedProcessorLockedError.unlock() == True
        assert lockedProcessorLockedError.instanceVersion == 2
        assert lockedProcessorLockedError.unlock() == False
        assert lockedProcessorLockedError.instanceVersion == 2
