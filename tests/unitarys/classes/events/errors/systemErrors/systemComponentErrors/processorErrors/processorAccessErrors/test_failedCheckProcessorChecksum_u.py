"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedCheckProcessorChecksum import *

class Test_failedCheckProcessorChecksum_u(unittest.TestCase):
    """
        testing class of the FailedCheckProcessorChecksum

            attribute:
                failedCheckProcessorChecksum: class to test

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

    def build_failedCheckProcessorChecksum(self, readOnly: bool = False):
        return FailedCheckProcessorChecksum(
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
            eventType="failedCheckProcessorChecksum",
            event="failed check processor checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckProcessorChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckProcessorChecksum",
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
            self.failedCheckProcessorChecksum = self.build_failedCheckProcessorChecksum()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckProcessorChecksum, FailedCheckProcessorChecksum)
        assert isinstance(self.failedCheckProcessorChecksum, ProcessorAccessError)
        assert isinstance(self.failedCheckProcessorChecksum, ProcessorError)
        assert isinstance(self.failedCheckProcessorChecksum, ProcessorEvent)
        assert isinstance(self.failedCheckProcessorChecksum, FailedCheckSystemComponentChecksum)
        assert isinstance(self.failedCheckProcessorChecksum, SystemComponentAccessError)
        assert isinstance(self.failedCheckProcessorChecksum, SystemComponentError)
        assert isinstance(self.failedCheckProcessorChecksum, SystemComponentEvent)
        assert isinstance(self.failedCheckProcessorChecksum, ClassAccessError)
        assert isinstance(self.failedCheckProcessorChecksum, ClassAccessEvent)
        assert isinstance(self.failedCheckProcessorChecksum, ClassError)
        assert isinstance(self.failedCheckProcessorChecksum, ClassEvent)
        assert isinstance(self.failedCheckProcessorChecksum, Error)
        assert isinstance(self.failedCheckProcessorChecksum, Event)
        assert isinstance(self.failedCheckProcessorChecksum, MainClass)
        assert isinstance(self.failedCheckProcessorChecksum, Exception)

        assert self.failedCheckProcessorChecksum.id == 1
        assert self.failedCheckProcessorChecksum.accessorName == "test user"
        assert self.failedCheckProcessorChecksum.accessType == "read"
        assert self.failedCheckProcessorChecksum.targetProcessorCurrentFrequency == 3600.0
        assert self.failedCheckProcessorChecksum.targetProcessorUsagePercentage == 12.5
        assert self.failedCheckProcessorChecksum.targetComponentName == "test component"
        assert self.failedCheckProcessorChecksum.targetComponentType == "graphicCard"
        assert self.failedCheckProcessorChecksum.targetSystemId == 7
        assert self.failedCheckProcessorChecksum.targetId == 42
        assert self.failedCheckProcessorChecksum.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckProcessorChecksum.targetClassName == "TestTarget"
        assert self.failedCheckProcessorChecksum.targetClassId == 10
        assert self.failedCheckProcessorChecksum.targetClassCode == 256
        assert self.failedCheckProcessorChecksum.eventType == "failedCheckProcessorChecksum"
        assert self.failedCheckProcessorChecksum.event == "failed check processor checksum"
        assert self.failedCheckProcessorChecksum.classType == "FailedCheckProcessorChecksum"
        assert self.failedCheckProcessorChecksum.className == "FailedCheckProcessorChecksum"
        assert self.failedCheckProcessorChecksum.isConform == True

    def test_creation(self):
        defaultFailedCheckProcessorChecksum = FailedCheckProcessorChecksum()
        assert defaultFailedCheckProcessorChecksum.id == 0
        assert defaultFailedCheckProcessorChecksum.readOnly == True
        assert defaultFailedCheckProcessorChecksum.accessorName == ""
        assert defaultFailedCheckProcessorChecksum.accessType == "verify"
        assert defaultFailedCheckProcessorChecksum.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedCheckProcessorChecksum.targetProcessorUsagePercentage == -1.0
        assert defaultFailedCheckProcessorChecksum.targetComponentName == ""
        assert defaultFailedCheckProcessorChecksum.targetComponentType == ""
        assert defaultFailedCheckProcessorChecksum.targetSystemId == 0
        assert defaultFailedCheckProcessorChecksum.targetId == 0
        assert defaultFailedCheckProcessorChecksum.targetClassUuid == ""
        assert defaultFailedCheckProcessorChecksum.targetClassName == ""
        assert defaultFailedCheckProcessorChecksum.targetClassId == 0
        assert defaultFailedCheckProcessorChecksum.targetClassCode == 0
        assert defaultFailedCheckProcessorChecksum.eventType == "processorAccessError"
        assert defaultFailedCheckProcessorChecksum.event == "failed check processor checksum"
        assert defaultFailedCheckProcessorChecksum.eventCode == 500
        assert defaultFailedCheckProcessorChecksum.eventLevel == 2
        assert defaultFailedCheckProcessorChecksum.classType == "FailedCheckProcessorChecksum"
        assert defaultFailedCheckProcessorChecksum.className == "FailedCheckProcessorChecksum"
        assert defaultFailedCheckProcessorChecksum.isConform == True

        with self.assertRaises(FailedCheckProcessorChecksum):
            raise defaultFailedCheckProcessorChecksum
        with self.assertRaises(ProcessorAccessError):
            raise defaultFailedCheckProcessorChecksum
        with self.assertRaises(ProcessorError):
            raise defaultFailedCheckProcessorChecksum
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedCheckProcessorChecksum
        with self.assertRaises(FailedCheckSystemComponentChecksum):
            raise defaultFailedCheckProcessorChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedCheckProcessorChecksum
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckProcessorChecksum
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckProcessorChecksum
        with self.assertRaises(ClassAccessError):
            raise defaultFailedCheckProcessorChecksum
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedCheckProcessorChecksum
        with self.assertRaises(ClassError):
            raise defaultFailedCheckProcessorChecksum
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckProcessorChecksum
        with self.assertRaises(Error):
            raise defaultFailedCheckProcessorChecksum
        with self.assertRaises(Event):
            raise defaultFailedCheckProcessorChecksum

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
                FailedCheckProcessorChecksum(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckProcessorChecksum.to_dict()
        createdFailedCheckProcessorChecksum = FailedCheckProcessorChecksum.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckProcessorChecksum, FailedCheckProcessorChecksum)
        assert createdFailedCheckProcessorChecksum == self.failedCheckProcessorChecksum
        assert createdFailedCheckProcessorChecksum.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckProcessorChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckProcessorChecksum.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckProcessorChecksum = FailedCheckProcessorChecksum.__init_from_json__(self.failedCheckProcessorChecksum.to_json())
        assert isinstance(createdFailedCheckProcessorChecksum, FailedCheckProcessorChecksum)
        assert createdFailedCheckProcessorChecksum == self.failedCheckProcessorChecksum

        with self.assertRaises(TypeError):
            FailedCheckProcessorChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckProcessorChecksum.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckProcessorChecksum = FailedCheckProcessorChecksum.__init_from_bytes__(self.failedCheckProcessorChecksum.to_bytes())
        assert isinstance(createdFailedCheckProcessorChecksum, FailedCheckProcessorChecksum)
        assert createdFailedCheckProcessorChecksum == self.failedCheckProcessorChecksum

        with self.assertRaises(TypeError):
            FailedCheckProcessorChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckProcessorChecksum.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckProcessorChecksum, attributeName, newValue)
            assert getattr(self.failedCheckProcessorChecksum, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckProcessorChecksum, attributeName, badValue)
            assert getattr(self.failedCheckProcessorChecksum, attributeName) == newValue

            self.failedCheckProcessorChecksum.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckProcessorChecksum, attributeName, newValue)
            self.failedCheckProcessorChecksum.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckProcessorChecksum.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckProcessorChecksum, attributeName)
            setattr(self.failedCheckProcessorChecksum, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckProcessorChecksum, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckProcessorChecksum.check_attributes_conformity() == False
            assert self.failedCheckProcessorChecksum.isConform == False
            assert str(self.failedCheckProcessorChecksum) == NOT_CONFORM_TEXT

            setattr(self.failedCheckProcessorChecksum, f"_{attributeName}", value)
            assert getattr(self.failedCheckProcessorChecksum, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckProcessorChecksum.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckProcessorChecksum.set_target_from_instance(source) == True
        assert self.failedCheckProcessorChecksum.targetId == 55
        assert self.failedCheckProcessorChecksum.targetClassUuid == source.uuid
        assert self.failedCheckProcessorChecksum.targetClassName == source.className
        assert self.failedCheckProcessorChecksum.targetClassId == 12
        assert self.failedCheckProcessorChecksum.targetClassCode == 0x120
        assert self.failedCheckProcessorChecksum.targetComponentName == source.componentName
        assert self.failedCheckProcessorChecksum.targetComponentType == source.componentType
        assert self.failedCheckProcessorChecksum.targetSystemId == source.systemId
        assert self.failedCheckProcessorChecksum.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCheckProcessorChecksum.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedCheckProcessorChecksum.set_target_from_instance(badSource) == False
        assert self.failedCheckProcessorChecksum.targetId == 55

        source._componentName = 123
        assert self.failedCheckProcessorChecksum.set_target_from_instance(source) == False

        self.failedCheckProcessorChecksum.lock()
        assert self.failedCheckProcessorChecksum.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckProcessorChecksum.set_target_from_component(source) == True
        assert self.failedCheckProcessorChecksum.targetId == 55
        assert self.failedCheckProcessorChecksum.targetClassUuid == source.uuid
        assert self.failedCheckProcessorChecksum.targetClassName == source.className
        assert self.failedCheckProcessorChecksum.targetClassId == 12
        assert self.failedCheckProcessorChecksum.targetClassCode == 0x120
        assert self.failedCheckProcessorChecksum.targetComponentName == source.componentName
        assert self.failedCheckProcessorChecksum.targetComponentType == source.componentType
        assert self.failedCheckProcessorChecksum.targetSystemId == source.systemId
        assert self.failedCheckProcessorChecksum.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCheckProcessorChecksum.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedCheckProcessorChecksum.set_target_from_component(badSource) == False
        assert self.failedCheckProcessorChecksum.targetId == 55

        source._componentName = 123
        assert self.failedCheckProcessorChecksum.set_target_from_component(source) == False

        self.failedCheckProcessorChecksum.lock()
        assert self.failedCheckProcessorChecksum.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckProcessorChecksum.update({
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
        assert self.failedCheckProcessorChecksum.accessorName == "new user"
        assert self.failedCheckProcessorChecksum.accessType == "write"
        assert self.failedCheckProcessorChecksum.targetProcessorCurrentFrequency == 4200.5
        assert self.failedCheckProcessorChecksum.targetProcessorUsagePercentage == 95.5
        assert self.failedCheckProcessorChecksum.targetComponentName == "new component"
        assert self.failedCheckProcessorChecksum.targetComponentType == "soundCard"
        assert self.failedCheckProcessorChecksum.targetSystemId == 8
        assert self.failedCheckProcessorChecksum.targetId == 43
        assert self.failedCheckProcessorChecksum.targetClassUuid == "new-target-uuid"
        assert self.failedCheckProcessorChecksum.targetClassName == "NewTarget"
        assert self.failedCheckProcessorChecksum.targetClassId == 11
        assert self.failedCheckProcessorChecksum.targetClassCode == 257
        assert self.failedCheckProcessorChecksum.description == "updated"

        assert self.failedCheckProcessorChecksum.update({"unknownKey": 1}) == False
        assert self.failedCheckProcessorChecksum.update("not_a_dict") == False
        assert self.failedCheckProcessorChecksum.update({"readOnly": True}) == True
        assert self.failedCheckProcessorChecksum.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckProcessorChecksum.to_dict()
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
        assert data["checksum"] == self.failedCheckProcessorChecksum.checksum
        assert "checksum" not in self.failedCheckProcessorChecksum.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckProcessorChecksum(readOnly=False)
        assert target.from_dict(self.failedCheckProcessorChecksum.to_dict()) == True
        assert target == self.failedCheckProcessorChecksum

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckProcessorChecksum.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckProcessorChecksum.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckProcessorChecksum)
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
        assert self.failedCheckProcessorChecksum.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckProcessorChecksum.uuid == "restored-uuid"
        assert self.failedCheckProcessorChecksum.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckProcessorChecksum.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckProcessorChecksum.checksum
        assert self.failedCheckProcessorChecksum.restore_identity({}) == False
        assert self.failedCheckProcessorChecksum.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckProcessorChecksum.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckProcessorChecksum.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckProcessorChecksum.clone()
            assert clone.uuid != self.failedCheckProcessorChecksum.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckProcessorChecksum.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckProcessorChecksum = self.build_failedCheckProcessorChecksum(readOnly=True)
        assert lockedFailedCheckProcessorChecksum.unlock() == True
        assert lockedFailedCheckProcessorChecksum.instanceVersion == 2
        assert lockedFailedCheckProcessorChecksum.unlock() == False
        assert lockedFailedCheckProcessorChecksum.instanceVersion == 2
