"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.processorReadOnlyError import *

class Test_processorReadOnlyError_u(unittest.TestCase):
    """
        testing class of the ProcessorReadOnlyError

            attribute:
                processorReadOnlyError: class to test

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

    def build_processorReadOnlyError(self, readOnly: bool = False):
        return ProcessorReadOnlyError(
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
            eventType="processorReadOnlyError",
            event="processor read only error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorReadOnlyError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorReadOnlyError",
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
            self.processorReadOnlyError = self.build_processorReadOnlyError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorReadOnlyError, ProcessorReadOnlyError)
        assert isinstance(self.processorReadOnlyError, ProcessorStateError)
        assert isinstance(self.processorReadOnlyError, ProcessorError)
        assert isinstance(self.processorReadOnlyError, ProcessorEvent)
        assert isinstance(self.processorReadOnlyError, SystemComponentReadOnlyError)
        assert isinstance(self.processorReadOnlyError, SystemComponentStateError)
        assert isinstance(self.processorReadOnlyError, SystemComponentError)
        assert isinstance(self.processorReadOnlyError, SystemComponentEvent)
        assert isinstance(self.processorReadOnlyError, ClassStateError)
        assert isinstance(self.processorReadOnlyError, ClassStateEvent)
        assert isinstance(self.processorReadOnlyError, ClassError)
        assert isinstance(self.processorReadOnlyError, ClassEvent)
        assert isinstance(self.processorReadOnlyError, Error)
        assert isinstance(self.processorReadOnlyError, Event)
        assert isinstance(self.processorReadOnlyError, MainClass)
        assert isinstance(self.processorReadOnlyError, Exception)

        assert self.processorReadOnlyError.id == 1
        assert self.processorReadOnlyError.stateName == "readOnly"
        assert self.processorReadOnlyError.oldState == "False"
        assert self.processorReadOnlyError.newState == "True"
        assert self.processorReadOnlyError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorReadOnlyError.targetProcessorUsagePercentage == 12.5
        assert self.processorReadOnlyError.targetComponentName == "test component"
        assert self.processorReadOnlyError.targetComponentType == "graphicCard"
        assert self.processorReadOnlyError.targetSystemId == 7
        assert self.processorReadOnlyError.targetId == 42
        assert self.processorReadOnlyError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorReadOnlyError.targetClassName == "TestTarget"
        assert self.processorReadOnlyError.targetClassId == 10
        assert self.processorReadOnlyError.targetClassCode == 256
        assert self.processorReadOnlyError.eventType == "processorReadOnlyError"
        assert self.processorReadOnlyError.event == "processor read only error"
        assert self.processorReadOnlyError.classType == "ProcessorReadOnlyError"
        assert self.processorReadOnlyError.className == "ProcessorReadOnlyError"
        assert self.processorReadOnlyError.isConform == True

    def test_creation(self):
        defaultProcessorReadOnlyError = ProcessorReadOnlyError()
        assert defaultProcessorReadOnlyError.id == 0
        assert defaultProcessorReadOnlyError.readOnly == True
        assert defaultProcessorReadOnlyError.stateName == "readOnly"
        assert defaultProcessorReadOnlyError.oldState == "True"
        assert defaultProcessorReadOnlyError.newState == "False"
        assert defaultProcessorReadOnlyError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorReadOnlyError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorReadOnlyError.targetComponentName == ""
        assert defaultProcessorReadOnlyError.targetComponentType == ""
        assert defaultProcessorReadOnlyError.targetSystemId == 0
        assert defaultProcessorReadOnlyError.targetId == 0
        assert defaultProcessorReadOnlyError.targetClassUuid == ""
        assert defaultProcessorReadOnlyError.targetClassName == ""
        assert defaultProcessorReadOnlyError.targetClassId == 0
        assert defaultProcessorReadOnlyError.targetClassCode == 0
        assert defaultProcessorReadOnlyError.eventType == "processorStateError"
        assert defaultProcessorReadOnlyError.event == "processor read only error"
        assert defaultProcessorReadOnlyError.eventCode == 403
        assert defaultProcessorReadOnlyError.eventLevel == 2
        assert defaultProcessorReadOnlyError.classType == "ProcessorReadOnlyError"
        assert defaultProcessorReadOnlyError.className == "ProcessorReadOnlyError"
        assert defaultProcessorReadOnlyError.isConform == True

        with self.assertRaises(ProcessorReadOnlyError):
            raise defaultProcessorReadOnlyError
        with self.assertRaises(ProcessorStateError):
            raise defaultProcessorReadOnlyError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorReadOnlyError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorReadOnlyError
        with self.assertRaises(SystemComponentReadOnlyError):
            raise defaultProcessorReadOnlyError
        with self.assertRaises(SystemComponentStateError):
            raise defaultProcessorReadOnlyError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorReadOnlyError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorReadOnlyError
        with self.assertRaises(ClassStateError):
            raise defaultProcessorReadOnlyError
        with self.assertRaises(ClassStateEvent):
            raise defaultProcessorReadOnlyError
        with self.assertRaises(ClassError):
            raise defaultProcessorReadOnlyError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorReadOnlyError
        with self.assertRaises(Error):
            raise defaultProcessorReadOnlyError
        with self.assertRaises(Event):
            raise defaultProcessorReadOnlyError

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
                ProcessorReadOnlyError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorReadOnlyError.to_dict()
        createdProcessorReadOnlyError = ProcessorReadOnlyError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorReadOnlyError, ProcessorReadOnlyError)
        assert createdProcessorReadOnlyError == self.processorReadOnlyError
        assert createdProcessorReadOnlyError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorReadOnlyError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorReadOnlyError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorReadOnlyError = ProcessorReadOnlyError.__init_from_json__(self.processorReadOnlyError.to_json())
        assert isinstance(createdProcessorReadOnlyError, ProcessorReadOnlyError)
        assert createdProcessorReadOnlyError == self.processorReadOnlyError

        with self.assertRaises(TypeError):
            ProcessorReadOnlyError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorReadOnlyError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorReadOnlyError = ProcessorReadOnlyError.__init_from_bytes__(self.processorReadOnlyError.to_bytes())
        assert isinstance(createdProcessorReadOnlyError, ProcessorReadOnlyError)
        assert createdProcessorReadOnlyError == self.processorReadOnlyError

        with self.assertRaises(TypeError):
            ProcessorReadOnlyError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorReadOnlyError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.processorReadOnlyError, attributeName, newValue)
            assert getattr(self.processorReadOnlyError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorReadOnlyError, attributeName, badValue)
            assert getattr(self.processorReadOnlyError, attributeName) == newValue

            self.processorReadOnlyError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorReadOnlyError, attributeName, newValue)
            self.processorReadOnlyError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorReadOnlyError.check_attributes_conformity() == True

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
            value = getattr(self.processorReadOnlyError, attributeName)
            setattr(self.processorReadOnlyError, f"_{attributeName}", badValue)
            assert getattr(self.processorReadOnlyError, f"check_{attributeName}_conformity")() == False
            assert self.processorReadOnlyError.check_attributes_conformity() == False
            assert self.processorReadOnlyError.isConform == False
            assert str(self.processorReadOnlyError) == NOT_CONFORM_TEXT

            setattr(self.processorReadOnlyError, f"_{attributeName}", value)
            assert getattr(self.processorReadOnlyError, f"check_{attributeName}_conformity")() == True
            assert self.processorReadOnlyError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorReadOnlyError.set_target_from_instance(source) == True
        assert self.processorReadOnlyError.targetId == 55
        assert self.processorReadOnlyError.targetClassUuid == source.uuid
        assert self.processorReadOnlyError.targetClassName == source.className
        assert self.processorReadOnlyError.targetClassId == 12
        assert self.processorReadOnlyError.targetClassCode == 0x120
        assert self.processorReadOnlyError.targetComponentName == source.componentName
        assert self.processorReadOnlyError.targetComponentType == source.componentType
        assert self.processorReadOnlyError.targetSystemId == source.systemId
        assert self.processorReadOnlyError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorReadOnlyError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorReadOnlyError.set_target_from_instance(badSource) == False
        assert self.processorReadOnlyError.targetId == 55

        source._componentName = 123
        assert self.processorReadOnlyError.set_target_from_instance(source) == False

        self.processorReadOnlyError.lock()
        assert self.processorReadOnlyError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorReadOnlyError.set_target_from_component(source) == True
        assert self.processorReadOnlyError.targetId == 55
        assert self.processorReadOnlyError.targetClassUuid == source.uuid
        assert self.processorReadOnlyError.targetClassName == source.className
        assert self.processorReadOnlyError.targetClassId == 12
        assert self.processorReadOnlyError.targetClassCode == 0x120
        assert self.processorReadOnlyError.targetComponentName == source.componentName
        assert self.processorReadOnlyError.targetComponentType == source.componentType
        assert self.processorReadOnlyError.targetSystemId == source.systemId
        assert self.processorReadOnlyError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorReadOnlyError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorReadOnlyError.set_target_from_component(badSource) == False
        assert self.processorReadOnlyError.targetId == 55

        source._componentName = 123
        assert self.processorReadOnlyError.set_target_from_component(source) == False

        self.processorReadOnlyError.lock()
        assert self.processorReadOnlyError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorReadOnlyError.update({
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
        assert self.processorReadOnlyError.stateName == "isActive"
        assert self.processorReadOnlyError.oldState == "old"
        assert self.processorReadOnlyError.newState == "new"
        assert self.processorReadOnlyError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorReadOnlyError.targetProcessorUsagePercentage == 95.5
        assert self.processorReadOnlyError.targetComponentName == "new component"
        assert self.processorReadOnlyError.targetComponentType == "soundCard"
        assert self.processorReadOnlyError.targetSystemId == 8
        assert self.processorReadOnlyError.targetId == 43
        assert self.processorReadOnlyError.targetClassUuid == "new-target-uuid"
        assert self.processorReadOnlyError.targetClassName == "NewTarget"
        assert self.processorReadOnlyError.targetClassId == 11
        assert self.processorReadOnlyError.targetClassCode == 257
        assert self.processorReadOnlyError.description == "updated"

        assert self.processorReadOnlyError.update({"unknownKey": 1}) == False
        assert self.processorReadOnlyError.update("not_a_dict") == False
        assert self.processorReadOnlyError.update({"readOnly": True}) == True
        assert self.processorReadOnlyError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorReadOnlyError.to_dict()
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
        assert data["checksum"] == self.processorReadOnlyError.checksum
        assert "checksum" not in self.processorReadOnlyError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorReadOnlyError(readOnly=False)
        assert target.from_dict(self.processorReadOnlyError.to_dict()) == True
        assert target == self.processorReadOnlyError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorReadOnlyError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorReadOnlyError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorReadOnlyError)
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
        assert self.processorReadOnlyError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorReadOnlyError.uuid == "restored-uuid"
        assert self.processorReadOnlyError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorReadOnlyError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorReadOnlyError.checksum
        assert self.processorReadOnlyError.restore_identity({}) == False
        assert self.processorReadOnlyError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorReadOnlyError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorReadOnlyError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorReadOnlyError.clone()
            assert clone.uuid != self.processorReadOnlyError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorReadOnlyError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorReadOnlyError = self.build_processorReadOnlyError(readOnly=True)
        assert lockedProcessorReadOnlyError.unlock() == True
        assert lockedProcessorReadOnlyError.instanceVersion == 2
        assert lockedProcessorReadOnlyError.unlock() == False
        assert lockedProcessorReadOnlyError.instanceVersion == 2
