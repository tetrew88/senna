"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.invalidProcessorChecksum import *

class Test_invalidProcessorChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidProcessorChecksum

            attribute:
                invalidProcessorChecksum: class to test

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
                verify_instance_checksum
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_invalidProcessorChecksum(self, readOnly: bool = False):
        return InvalidProcessorChecksum(
            id=1,
            expectedChecksum="aaaaaaaa",
            actualChecksum="bbbbbbbb",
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
            eventType="invalidProcessorChecksum",
            event="invalid processor checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="InvalidProcessorChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="InvalidProcessorChecksum",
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
            self.invalidProcessorChecksum = self.build_invalidProcessorChecksum()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.invalidProcessorChecksum, InvalidProcessorChecksum)
        assert isinstance(self.invalidProcessorChecksum, ProcessorAccessError)
        assert isinstance(self.invalidProcessorChecksum, ProcessorError)
        assert isinstance(self.invalidProcessorChecksum, ProcessorEvent)
        assert isinstance(self.invalidProcessorChecksum, InvalidSystemComponentChecksum)
        assert isinstance(self.invalidProcessorChecksum, SystemComponentAccessError)
        assert isinstance(self.invalidProcessorChecksum, SystemComponentError)
        assert isinstance(self.invalidProcessorChecksum, SystemComponentEvent)
        assert isinstance(self.invalidProcessorChecksum, ClassAccessError)
        assert isinstance(self.invalidProcessorChecksum, ClassAccessEvent)
        assert isinstance(self.invalidProcessorChecksum, ClassError)
        assert isinstance(self.invalidProcessorChecksum, ClassEvent)
        assert isinstance(self.invalidProcessorChecksum, Error)
        assert isinstance(self.invalidProcessorChecksum, Event)
        assert isinstance(self.invalidProcessorChecksum, MainClass)
        assert isinstance(self.invalidProcessorChecksum, Exception)

        assert self.invalidProcessorChecksum.id == 1
        assert self.invalidProcessorChecksum.expectedChecksum == "aaaaaaaa"
        assert self.invalidProcessorChecksum.actualChecksum == "bbbbbbbb"
        assert self.invalidProcessorChecksum.accessorName == "test user"
        assert self.invalidProcessorChecksum.accessType == "read"
        assert self.invalidProcessorChecksum.targetProcessorCurrentFrequency == 3600.0
        assert self.invalidProcessorChecksum.targetProcessorUsagePercentage == 12.5
        assert self.invalidProcessorChecksum.targetComponentName == "test component"
        assert self.invalidProcessorChecksum.targetComponentType == "graphicCard"
        assert self.invalidProcessorChecksum.targetSystemId == 7
        assert self.invalidProcessorChecksum.targetId == 42
        assert self.invalidProcessorChecksum.targetClassUuid == "test-target-uuid-1234"
        assert self.invalidProcessorChecksum.targetClassName == "TestTarget"
        assert self.invalidProcessorChecksum.targetClassId == 10
        assert self.invalidProcessorChecksum.targetClassCode == 256
        assert self.invalidProcessorChecksum.eventType == "invalidProcessorChecksum"
        assert self.invalidProcessorChecksum.event == "invalid processor checksum"
        assert self.invalidProcessorChecksum.classType == "InvalidProcessorChecksum"
        assert self.invalidProcessorChecksum.className == "InvalidProcessorChecksum"
        assert self.invalidProcessorChecksum.isConform == True

    def test_creation(self):
        defaultInvalidProcessorChecksum = InvalidProcessorChecksum()
        assert defaultInvalidProcessorChecksum.id == 0
        assert defaultInvalidProcessorChecksum.readOnly == True
        assert defaultInvalidProcessorChecksum.expectedChecksum == ""
        assert defaultInvalidProcessorChecksum.actualChecksum == ""
        assert defaultInvalidProcessorChecksum.accessorName == ""
        assert defaultInvalidProcessorChecksum.accessType == "verify"
        assert defaultInvalidProcessorChecksum.targetProcessorCurrentFrequency == -1.0
        assert defaultInvalidProcessorChecksum.targetProcessorUsagePercentage == -1.0
        assert defaultInvalidProcessorChecksum.targetComponentName == ""
        assert defaultInvalidProcessorChecksum.targetComponentType == ""
        assert defaultInvalidProcessorChecksum.targetSystemId == 0
        assert defaultInvalidProcessorChecksum.targetId == 0
        assert defaultInvalidProcessorChecksum.targetClassUuid == ""
        assert defaultInvalidProcessorChecksum.targetClassName == ""
        assert defaultInvalidProcessorChecksum.targetClassId == 0
        assert defaultInvalidProcessorChecksum.targetClassCode == 0
        assert defaultInvalidProcessorChecksum.eventType == "processorAccessError"
        assert defaultInvalidProcessorChecksum.event == "invalid processor checksum"
        assert defaultInvalidProcessorChecksum.eventCode == 422
        assert defaultInvalidProcessorChecksum.eventLevel == 3
        assert defaultInvalidProcessorChecksum.classType == "InvalidProcessorChecksum"
        assert defaultInvalidProcessorChecksum.className == "InvalidProcessorChecksum"
        assert defaultInvalidProcessorChecksum.isConform == True

        with self.assertRaises(InvalidProcessorChecksum):
            raise defaultInvalidProcessorChecksum
        with self.assertRaises(ProcessorAccessError):
            raise defaultInvalidProcessorChecksum
        with self.assertRaises(ProcessorError):
            raise defaultInvalidProcessorChecksum
        with self.assertRaises(ProcessorEvent):
            raise defaultInvalidProcessorChecksum
        with self.assertRaises(InvalidSystemComponentChecksum):
            raise defaultInvalidProcessorChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise defaultInvalidProcessorChecksum
        with self.assertRaises(SystemComponentError):
            raise defaultInvalidProcessorChecksum
        with self.assertRaises(SystemComponentEvent):
            raise defaultInvalidProcessorChecksum
        with self.assertRaises(ClassAccessError):
            raise defaultInvalidProcessorChecksum
        with self.assertRaises(ClassAccessEvent):
            raise defaultInvalidProcessorChecksum
        with self.assertRaises(ClassError):
            raise defaultInvalidProcessorChecksum
        with self.assertRaises(ClassEvent):
            raise defaultInvalidProcessorChecksum
        with self.assertRaises(Error):
            raise defaultInvalidProcessorChecksum
        with self.assertRaises(Event):
            raise defaultInvalidProcessorChecksum

        for attributeName, badValue in [
            ("expectedChecksum", 123),
            ("actualChecksum", 123),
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
                InvalidProcessorChecksum(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.invalidProcessorChecksum.to_dict()
        createdInvalidProcessorChecksum = InvalidProcessorChecksum.__init_from_dict__(validDict)
        assert isinstance(createdInvalidProcessorChecksum, InvalidProcessorChecksum)
        assert createdInvalidProcessorChecksum == self.invalidProcessorChecksum
        assert createdInvalidProcessorChecksum.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            InvalidProcessorChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidProcessorChecksum.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdInvalidProcessorChecksum = InvalidProcessorChecksum.__init_from_json__(self.invalidProcessorChecksum.to_json())
        assert isinstance(createdInvalidProcessorChecksum, InvalidProcessorChecksum)
        assert createdInvalidProcessorChecksum == self.invalidProcessorChecksum

        with self.assertRaises(TypeError):
            InvalidProcessorChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidProcessorChecksum.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdInvalidProcessorChecksum = InvalidProcessorChecksum.__init_from_bytes__(self.invalidProcessorChecksum.to_bytes())
        assert isinstance(createdInvalidProcessorChecksum, InvalidProcessorChecksum)
        assert createdInvalidProcessorChecksum == self.invalidProcessorChecksum

        with self.assertRaises(TypeError):
            InvalidProcessorChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidProcessorChecksum.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("expectedChecksum", "cccccccc", 123),
            ("actualChecksum", "dddddddd", 123),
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
            setattr(self.invalidProcessorChecksum, attributeName, newValue)
            assert getattr(self.invalidProcessorChecksum, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidProcessorChecksum, attributeName, badValue)
            assert getattr(self.invalidProcessorChecksum, attributeName) == newValue

            self.invalidProcessorChecksum.lock()
            with self.assertRaises(PermissionError):
                setattr(self.invalidProcessorChecksum, attributeName, newValue)
            self.invalidProcessorChecksum.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.invalidProcessorChecksum.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("expectedChecksum", 123),
            ("actualChecksum", 123),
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
            value = getattr(self.invalidProcessorChecksum, attributeName)
            setattr(self.invalidProcessorChecksum, f"_{attributeName}", badValue)
            assert getattr(self.invalidProcessorChecksum, f"check_{attributeName}_conformity")() == False
            assert self.invalidProcessorChecksum.check_attributes_conformity() == False
            assert self.invalidProcessorChecksum.isConform == False
            assert str(self.invalidProcessorChecksum) == NOT_CONFORM_TEXT

            setattr(self.invalidProcessorChecksum, f"_{attributeName}", value)
            assert getattr(self.invalidProcessorChecksum, f"check_{attributeName}_conformity")() == True
            assert self.invalidProcessorChecksum.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.invalidProcessorChecksum.set_target_from_instance(source) == True
        assert self.invalidProcessorChecksum.targetId == 55
        assert self.invalidProcessorChecksum.targetClassUuid == source.uuid
        assert self.invalidProcessorChecksum.targetClassName == source.className
        assert self.invalidProcessorChecksum.targetClassId == 12
        assert self.invalidProcessorChecksum.targetClassCode == 0x120
        assert self.invalidProcessorChecksum.targetComponentName == source.componentName
        assert self.invalidProcessorChecksum.targetComponentType == source.componentType
        assert self.invalidProcessorChecksum.targetSystemId == source.systemId
        assert self.invalidProcessorChecksum.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.invalidProcessorChecksum.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.invalidProcessorChecksum.set_target_from_instance(badSource) == False
        assert self.invalidProcessorChecksum.targetId == 55

        source._componentName = 123
        assert self.invalidProcessorChecksum.set_target_from_instance(source) == False

        self.invalidProcessorChecksum.lock()
        assert self.invalidProcessorChecksum.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.invalidProcessorChecksum.set_target_from_component(source) == True
        assert self.invalidProcessorChecksum.targetId == 55
        assert self.invalidProcessorChecksum.targetClassUuid == source.uuid
        assert self.invalidProcessorChecksum.targetClassName == source.className
        assert self.invalidProcessorChecksum.targetClassId == 12
        assert self.invalidProcessorChecksum.targetClassCode == 0x120
        assert self.invalidProcessorChecksum.targetComponentName == source.componentName
        assert self.invalidProcessorChecksum.targetComponentType == source.componentType
        assert self.invalidProcessorChecksum.targetSystemId == source.systemId
        assert self.invalidProcessorChecksum.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.invalidProcessorChecksum.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.invalidProcessorChecksum.set_target_from_component(badSource) == False
        assert self.invalidProcessorChecksum.targetId == 55

        source._componentName = 123
        assert self.invalidProcessorChecksum.set_target_from_component(source) == False

        self.invalidProcessorChecksum.lock()
        assert self.invalidProcessorChecksum.set_target_from_component(self.build_source()) == False

    """verify methods tests"""
    def test_verify_instance_checksum(self):
        source = self.build_source()
        assert self.invalidProcessorChecksum.verify_instance_checksum(source, "bad checksum") == True
        assert self.invalidProcessorChecksum.expectedChecksum == "bad checksum"
        assert self.invalidProcessorChecksum.actualChecksum == source.checksum
        assert self.invalidProcessorChecksum.targetId == 55

        # good checksum: there is no error to fill
        assert self.invalidProcessorChecksum.verify_instance_checksum(source, source.checksum) == False
        assert self.invalidProcessorChecksum.verify_instance_checksum(source, 123) == False
        assert self.invalidProcessorChecksum.verify_instance_checksum(SystemComponent(), "bad checksum") == False

        source._componentName = 123
        assert self.invalidProcessorChecksum.verify_instance_checksum(source, "bad checksum") == False

        self.invalidProcessorChecksum.lock()
        assert self.invalidProcessorChecksum.verify_instance_checksum(self.build_source(), "bad checksum") == False

    """update methods tests"""
    def test_update(self):
        assert self.invalidProcessorChecksum.update({
            "expectedChecksum": "cccccccc",
            "actualChecksum": "dddddddd",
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
        assert self.invalidProcessorChecksum.expectedChecksum == "cccccccc"
        assert self.invalidProcessorChecksum.actualChecksum == "dddddddd"
        assert self.invalidProcessorChecksum.accessorName == "new user"
        assert self.invalidProcessorChecksum.accessType == "write"
        assert self.invalidProcessorChecksum.targetProcessorCurrentFrequency == 4200.5
        assert self.invalidProcessorChecksum.targetProcessorUsagePercentage == 95.5
        assert self.invalidProcessorChecksum.targetComponentName == "new component"
        assert self.invalidProcessorChecksum.targetComponentType == "soundCard"
        assert self.invalidProcessorChecksum.targetSystemId == 8
        assert self.invalidProcessorChecksum.targetId == 43
        assert self.invalidProcessorChecksum.targetClassUuid == "new-target-uuid"
        assert self.invalidProcessorChecksum.targetClassName == "NewTarget"
        assert self.invalidProcessorChecksum.targetClassId == 11
        assert self.invalidProcessorChecksum.targetClassCode == 257
        assert self.invalidProcessorChecksum.description == "updated"

        assert self.invalidProcessorChecksum.update({"unknownKey": 1}) == False
        assert self.invalidProcessorChecksum.update("not_a_dict") == False
        assert self.invalidProcessorChecksum.update({"readOnly": True}) == True
        assert self.invalidProcessorChecksum.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.invalidProcessorChecksum.to_dict()
        assert data["expectedChecksum"] == "aaaaaaaa"
        assert data["actualChecksum"] == "bbbbbbbb"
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
        assert data["checksum"] == self.invalidProcessorChecksum.checksum
        assert "checksum" not in self.invalidProcessorChecksum.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = InvalidProcessorChecksum(readOnly=False)
        assert target.from_dict(self.invalidProcessorChecksum.to_dict()) == True
        assert target == self.invalidProcessorChecksum

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.invalidProcessorChecksum.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.invalidProcessorChecksum.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.invalidProcessorChecksum)
        assert "expectedChecksum: aaaaaaaa" in text
        assert "actualChecksum: bbbbbbbb" in text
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
        assert self.invalidProcessorChecksum.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.invalidProcessorChecksum.uuid == "restored-uuid"
        assert self.invalidProcessorChecksum.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.invalidProcessorChecksum.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.invalidProcessorChecksum.checksum
        assert self.invalidProcessorChecksum.restore_identity({}) == False
        assert self.invalidProcessorChecksum.checksum == checksum

        with self.assertRaises(TypeError):
            self.invalidProcessorChecksum.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.invalidProcessorChecksum.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.invalidProcessorChecksum.clone()
            assert clone.uuid != self.invalidProcessorChecksum.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.invalidProcessorChecksum.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedInvalidProcessorChecksum = self.build_invalidProcessorChecksum(readOnly=True)
        assert lockedInvalidProcessorChecksum.unlock() == True
        assert lockedInvalidProcessorChecksum.instanceVersion == 2
        assert lockedInvalidProcessorChecksum.unlock() == False
        assert lockedInvalidProcessorChecksum.instanceVersion == 2
