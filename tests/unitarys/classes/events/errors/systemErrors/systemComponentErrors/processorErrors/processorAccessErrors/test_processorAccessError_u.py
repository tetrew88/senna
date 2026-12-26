"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.processorAccessError import *

class Test_processorAccessError_u(unittest.TestCase):
    """
        testing class of the ProcessorAccessError

            attribute:
                processorAccessError: class to test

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

    def build_processorAccessError(self, readOnly: bool = False):
        return ProcessorAccessError(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="processorAccessError",
            event="processor access error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorAccessError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorAccessError",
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
            self.processorAccessError = self.build_processorAccessError()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorAccessError, ProcessorAccessError)
        assert isinstance(self.processorAccessError, ProcessorError)
        assert isinstance(self.processorAccessError, ProcessorEvent)
        assert isinstance(self.processorAccessError, SystemComponentAccessError)
        assert isinstance(self.processorAccessError, SystemComponentError)
        assert isinstance(self.processorAccessError, SystemComponentEvent)
        assert isinstance(self.processorAccessError, ClassAccessError)
        assert isinstance(self.processorAccessError, ClassAccessEvent)
        assert isinstance(self.processorAccessError, ClassError)
        assert isinstance(self.processorAccessError, ClassEvent)
        assert isinstance(self.processorAccessError, Error)
        assert isinstance(self.processorAccessError, Event)
        assert isinstance(self.processorAccessError, MainClass)
        assert isinstance(self.processorAccessError, Exception)

        assert self.processorAccessError.id == 1
        assert self.processorAccessError.accessorName == "test user"
        assert self.processorAccessError.accessType == "read"
        assert self.processorAccessError.targetProcessorCurrentFrequency == 3600.0
        assert self.processorAccessError.targetProcessorUsagePercentage == 12.5
        assert self.processorAccessError.targetComponentName == "test component"
        assert self.processorAccessError.targetComponentType == "graphicCard"
        assert self.processorAccessError.targetSystemId == 7
        assert self.processorAccessError.targetId == 42
        assert self.processorAccessError.targetClassUuid == "test-target-uuid-1234"
        assert self.processorAccessError.targetClassName == "TestTarget"
        assert self.processorAccessError.targetClassId == 10
        assert self.processorAccessError.targetClassCode == 256
        assert self.processorAccessError.eventType == "processorAccessError"
        assert self.processorAccessError.event == "processor access error"
        assert self.processorAccessError.classType == "ProcessorAccessError"
        assert self.processorAccessError.className == "ProcessorAccessError"
        assert self.processorAccessError.isConform == True

    def test_creation(self):
        defaultProcessorAccessError = ProcessorAccessError()
        assert defaultProcessorAccessError.id == 0
        assert defaultProcessorAccessError.readOnly == True
        assert defaultProcessorAccessError.accessorName == ""
        assert defaultProcessorAccessError.accessType == "read"
        assert defaultProcessorAccessError.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorAccessError.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorAccessError.targetComponentName == ""
        assert defaultProcessorAccessError.targetComponentType == ""
        assert defaultProcessorAccessError.targetSystemId == 0
        assert defaultProcessorAccessError.targetId == 0
        assert defaultProcessorAccessError.targetClassUuid == ""
        assert defaultProcessorAccessError.targetClassName == ""
        assert defaultProcessorAccessError.targetClassId == 0
        assert defaultProcessorAccessError.targetClassCode == 0
        assert defaultProcessorAccessError.eventType == "processorAccessError"
        assert defaultProcessorAccessError.event == "processor access error"
        assert defaultProcessorAccessError.eventCode == 403
        assert defaultProcessorAccessError.eventLevel == 2
        assert defaultProcessorAccessError.classType == "ProcessorAccessError"
        assert defaultProcessorAccessError.className == "ProcessorAccessError"
        assert defaultProcessorAccessError.isConform == True

        with self.assertRaises(ProcessorAccessError):
            raise defaultProcessorAccessError
        with self.assertRaises(ProcessorError):
            raise defaultProcessorAccessError
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorAccessError
        with self.assertRaises(SystemComponentAccessError):
            raise defaultProcessorAccessError
        with self.assertRaises(SystemComponentError):
            raise defaultProcessorAccessError
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorAccessError
        with self.assertRaises(ClassAccessError):
            raise defaultProcessorAccessError
        with self.assertRaises(ClassAccessEvent):
            raise defaultProcessorAccessError
        with self.assertRaises(ClassError):
            raise defaultProcessorAccessError
        with self.assertRaises(ClassEvent):
            raise defaultProcessorAccessError
        with self.assertRaises(Error):
            raise defaultProcessorAccessError
        with self.assertRaises(Event):
            raise defaultProcessorAccessError

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                ProcessorAccessError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorAccessError.to_dict()
        createdProcessorAccessError = ProcessorAccessError.__init_from_dict__(validDict)
        assert isinstance(createdProcessorAccessError, ProcessorAccessError)
        assert createdProcessorAccessError == self.processorAccessError
        assert createdProcessorAccessError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorAccessError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorAccessError = ProcessorAccessError.__init_from_json__(self.processorAccessError.to_json())
        assert isinstance(createdProcessorAccessError, ProcessorAccessError)
        assert createdProcessorAccessError == self.processorAccessError

        with self.assertRaises(TypeError):
            ProcessorAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorAccessError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorAccessError = ProcessorAccessError.__init_from_bytes__(self.processorAccessError.to_bytes())
        assert isinstance(createdProcessorAccessError, ProcessorAccessError)
        assert createdProcessorAccessError == self.processorAccessError

        with self.assertRaises(TypeError):
            ProcessorAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorAccessError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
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
            setattr(self.processorAccessError, attributeName, newValue)
            assert getattr(self.processorAccessError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorAccessError, attributeName, badValue)
            assert getattr(self.processorAccessError, attributeName) == newValue

            self.processorAccessError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorAccessError, attributeName, newValue)
            self.processorAccessError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorAccessError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
            value = getattr(self.processorAccessError, attributeName)
            setattr(self.processorAccessError, f"_{attributeName}", badValue)
            assert getattr(self.processorAccessError, f"check_{attributeName}_conformity")() == False
            assert self.processorAccessError.check_attributes_conformity() == False
            assert self.processorAccessError.isConform == False
            assert str(self.processorAccessError) == NOT_CONFORM_TEXT

            setattr(self.processorAccessError, f"_{attributeName}", value)
            assert getattr(self.processorAccessError, f"check_{attributeName}_conformity")() == True
            assert self.processorAccessError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorAccessError.set_target_from_instance(source) == True
        assert self.processorAccessError.targetId == 55
        assert self.processorAccessError.targetClassUuid == source.uuid
        assert self.processorAccessError.targetClassName == source.className
        assert self.processorAccessError.targetClassId == 12
        assert self.processorAccessError.targetClassCode == 0x120
        assert self.processorAccessError.targetComponentName == source.componentName
        assert self.processorAccessError.targetComponentType == source.componentType
        assert self.processorAccessError.targetSystemId == source.systemId
        assert self.processorAccessError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorAccessError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorAccessError.set_target_from_instance(badSource) == False
        assert self.processorAccessError.targetId == 55

        source._componentName = 123
        assert self.processorAccessError.set_target_from_instance(source) == False

        self.processorAccessError.lock()
        assert self.processorAccessError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorAccessError.set_target_from_component(source) == True
        assert self.processorAccessError.targetId == 55
        assert self.processorAccessError.targetClassUuid == source.uuid
        assert self.processorAccessError.targetClassName == source.className
        assert self.processorAccessError.targetClassId == 12
        assert self.processorAccessError.targetClassCode == 0x120
        assert self.processorAccessError.targetComponentName == source.componentName
        assert self.processorAccessError.targetComponentType == source.componentType
        assert self.processorAccessError.targetSystemId == source.systemId
        assert self.processorAccessError.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorAccessError.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorAccessError.set_target_from_component(badSource) == False
        assert self.processorAccessError.targetId == 55

        source._componentName = 123
        assert self.processorAccessError.set_target_from_component(source) == False

        self.processorAccessError.lock()
        assert self.processorAccessError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.processorAccessError.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.processorAccessError.accessorName == "new user"
        assert self.processorAccessError.accessType == "write"
        assert self.processorAccessError.targetProcessorCurrentFrequency == 4200.5
        assert self.processorAccessError.targetProcessorUsagePercentage == 95.5
        assert self.processorAccessError.targetComponentName == "new component"
        assert self.processorAccessError.targetComponentType == "soundCard"
        assert self.processorAccessError.targetSystemId == 8
        assert self.processorAccessError.targetId == 43
        assert self.processorAccessError.targetClassUuid == "new-target-uuid"
        assert self.processorAccessError.targetClassName == "NewTarget"
        assert self.processorAccessError.targetClassId == 11
        assert self.processorAccessError.targetClassCode == 257
        assert self.processorAccessError.description == "updated"

        assert self.processorAccessError.update({"unknownKey": 1}) == False
        assert self.processorAccessError.update("not_a_dict") == False
        assert self.processorAccessError.update({"readOnly": True}) == True
        assert self.processorAccessError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorAccessError.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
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
        assert data["checksum"] == self.processorAccessError.checksum
        assert "checksum" not in self.processorAccessError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorAccessError(readOnly=False)
        assert target.from_dict(self.processorAccessError.to_dict()) == True
        assert target == self.processorAccessError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorAccessError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorAccessError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorAccessError)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.processorAccessError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorAccessError.uuid == "restored-uuid"
        assert self.processorAccessError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorAccessError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorAccessError.checksum
        assert self.processorAccessError.restore_identity({}) == False
        assert self.processorAccessError.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorAccessError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorAccessError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorAccessError.clone()
            assert clone.uuid != self.processorAccessError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorAccessError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorAccessError = self.build_processorAccessError(readOnly=True)
        assert lockedProcessorAccessError.unlock() == True
        assert lockedProcessorAccessError.instanceVersion == 2
        assert lockedProcessorAccessError.unlock() == False
        assert lockedProcessorAccessError.instanceVersion == 2
