"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorAccessEvents.processorChecksumVerified import *

class Test_processorChecksumVerified_u(unittest.TestCase):
    """
        testing class of the ProcessorChecksumVerified

            attribute:
                processorChecksumVerified: class to test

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

    def build_processorChecksumVerified(self, readOnly: bool = False):
        return ProcessorChecksumVerified(
            id=1,
            isValid=False,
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
            eventType="processorChecksumVerified",
            event="processor checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorChecksumVerified",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorChecksumVerified",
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
            self.processorChecksumVerified = self.build_processorChecksumVerified()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.processorChecksumVerified, ProcessorChecksumVerified)
        assert isinstance(self.processorChecksumVerified, ProcessorAccessEvent)
        assert isinstance(self.processorChecksumVerified, ProcessorEvent)
        assert isinstance(self.processorChecksumVerified, SystemComponentChecksumVerified)
        assert isinstance(self.processorChecksumVerified, SystemComponentAccessEvent)
        assert isinstance(self.processorChecksumVerified, SystemComponentEvent)
        assert isinstance(self.processorChecksumVerified, ClassAccessEvent)
        assert isinstance(self.processorChecksumVerified, ClassEvent)
        assert isinstance(self.processorChecksumVerified, Event)
        assert isinstance(self.processorChecksumVerified, MainClass)
        assert isinstance(self.processorChecksumVerified, Exception)

        assert self.processorChecksumVerified.id == 1
        assert self.processorChecksumVerified.isValid == False
        assert self.processorChecksumVerified.accessorName == "test user"
        assert self.processorChecksumVerified.accessType == "read"
        assert self.processorChecksumVerified.targetProcessorCurrentFrequency == 3600.0
        assert self.processorChecksumVerified.targetProcessorUsagePercentage == 12.5
        assert self.processorChecksumVerified.targetComponentName == "test component"
        assert self.processorChecksumVerified.targetComponentType == "graphicCard"
        assert self.processorChecksumVerified.targetSystemId == 7
        assert self.processorChecksumVerified.targetId == 42
        assert self.processorChecksumVerified.targetClassUuid == "test-target-uuid-1234"
        assert self.processorChecksumVerified.targetClassName == "TestTarget"
        assert self.processorChecksumVerified.targetClassId == 10
        assert self.processorChecksumVerified.targetClassCode == 256
        assert self.processorChecksumVerified.eventType == "processorChecksumVerified"
        assert self.processorChecksumVerified.event == "processor checksum verified"
        assert self.processorChecksumVerified.classType == "ProcessorChecksumVerified"
        assert self.processorChecksumVerified.className == "ProcessorChecksumVerified"
        assert self.processorChecksumVerified.isConform == True

    def test_creation(self):
        defaultProcessorChecksumVerified = ProcessorChecksumVerified()
        assert defaultProcessorChecksumVerified.id == 0
        assert defaultProcessorChecksumVerified.readOnly == True
        assert defaultProcessorChecksumVerified.isValid == True
        assert defaultProcessorChecksumVerified.accessorName == ""
        assert defaultProcessorChecksumVerified.accessType == "verify"
        assert defaultProcessorChecksumVerified.targetProcessorCurrentFrequency == -1.0
        assert defaultProcessorChecksumVerified.targetProcessorUsagePercentage == -1.0
        assert defaultProcessorChecksumVerified.targetComponentName == ""
        assert defaultProcessorChecksumVerified.targetComponentType == ""
        assert defaultProcessorChecksumVerified.targetSystemId == 0
        assert defaultProcessorChecksumVerified.targetId == 0
        assert defaultProcessorChecksumVerified.targetClassUuid == ""
        assert defaultProcessorChecksumVerified.targetClassName == ""
        assert defaultProcessorChecksumVerified.targetClassId == 0
        assert defaultProcessorChecksumVerified.targetClassCode == 0
        assert defaultProcessorChecksumVerified.eventType == "processorAccessEvent"
        assert defaultProcessorChecksumVerified.event == "processor checksum verified"
        assert defaultProcessorChecksumVerified.eventCode == 0
        assert defaultProcessorChecksumVerified.eventLevel == 0
        assert defaultProcessorChecksumVerified.classType == "ProcessorChecksumVerified"
        assert defaultProcessorChecksumVerified.className == "ProcessorChecksumVerified"
        assert defaultProcessorChecksumVerified.isConform == True

        with self.assertRaises(ProcessorChecksumVerified):
            raise defaultProcessorChecksumVerified
        with self.assertRaises(ProcessorAccessEvent):
            raise defaultProcessorChecksumVerified
        with self.assertRaises(ProcessorEvent):
            raise defaultProcessorChecksumVerified
        with self.assertRaises(SystemComponentChecksumVerified):
            raise defaultProcessorChecksumVerified
        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultProcessorChecksumVerified
        with self.assertRaises(SystemComponentEvent):
            raise defaultProcessorChecksumVerified
        with self.assertRaises(ClassAccessEvent):
            raise defaultProcessorChecksumVerified
        with self.assertRaises(ClassEvent):
            raise defaultProcessorChecksumVerified
        with self.assertRaises(Event):
            raise defaultProcessorChecksumVerified

        for attributeName, badValue in [
            ("isValid", "bad_bool"),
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
                ProcessorChecksumVerified(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.processorChecksumVerified.to_dict()
        createdProcessorChecksumVerified = ProcessorChecksumVerified.__init_from_dict__(validDict)
        assert isinstance(createdProcessorChecksumVerified, ProcessorChecksumVerified)
        assert createdProcessorChecksumVerified == self.processorChecksumVerified
        assert createdProcessorChecksumVerified.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            ProcessorChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            ProcessorChecksumVerified.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdProcessorChecksumVerified = ProcessorChecksumVerified.__init_from_json__(self.processorChecksumVerified.to_json())
        assert isinstance(createdProcessorChecksumVerified, ProcessorChecksumVerified)
        assert createdProcessorChecksumVerified == self.processorChecksumVerified

        with self.assertRaises(TypeError):
            ProcessorChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            ProcessorChecksumVerified.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdProcessorChecksumVerified = ProcessorChecksumVerified.__init_from_bytes__(self.processorChecksumVerified.to_bytes())
        assert isinstance(createdProcessorChecksumVerified, ProcessorChecksumVerified)
        assert createdProcessorChecksumVerified == self.processorChecksumVerified

        with self.assertRaises(TypeError):
            ProcessorChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            ProcessorChecksumVerified.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("isValid", True, "bad_bool"),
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
            setattr(self.processorChecksumVerified, attributeName, newValue)
            assert getattr(self.processorChecksumVerified, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.processorChecksumVerified, attributeName, badValue)
            assert getattr(self.processorChecksumVerified, attributeName) == newValue

            self.processorChecksumVerified.lock()
            with self.assertRaises(PermissionError):
                setattr(self.processorChecksumVerified, attributeName, newValue)
            self.processorChecksumVerified.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.processorChecksumVerified.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("isValid", "bad_bool"),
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
            value = getattr(self.processorChecksumVerified, attributeName)
            setattr(self.processorChecksumVerified, f"_{attributeName}", badValue)
            assert getattr(self.processorChecksumVerified, f"check_{attributeName}_conformity")() == False
            assert self.processorChecksumVerified.check_attributes_conformity() == False
            assert self.processorChecksumVerified.isConform == False
            assert str(self.processorChecksumVerified) == NOT_CONFORM_TEXT

            setattr(self.processorChecksumVerified, f"_{attributeName}", value)
            assert getattr(self.processorChecksumVerified, f"check_{attributeName}_conformity")() == True
            assert self.processorChecksumVerified.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.processorChecksumVerified.set_target_from_instance(source) == True
        assert self.processorChecksumVerified.targetId == 55
        assert self.processorChecksumVerified.targetClassUuid == source.uuid
        assert self.processorChecksumVerified.targetClassName == source.className
        assert self.processorChecksumVerified.targetClassId == 12
        assert self.processorChecksumVerified.targetClassCode == 0x120
        assert self.processorChecksumVerified.targetComponentName == source.componentName
        assert self.processorChecksumVerified.targetComponentType == source.componentType
        assert self.processorChecksumVerified.targetSystemId == source.systemId
        assert self.processorChecksumVerified.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorChecksumVerified.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorChecksumVerified.set_target_from_instance(badSource) == False
        assert self.processorChecksumVerified.targetId == 55

        source._componentName = 123
        assert self.processorChecksumVerified.set_target_from_instance(source) == False

        self.processorChecksumVerified.lock()
        assert self.processorChecksumVerified.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.processorChecksumVerified.set_target_from_component(source) == True
        assert self.processorChecksumVerified.targetId == 55
        assert self.processorChecksumVerified.targetClassUuid == source.uuid
        assert self.processorChecksumVerified.targetClassName == source.className
        assert self.processorChecksumVerified.targetClassId == 12
        assert self.processorChecksumVerified.targetClassCode == 0x120
        assert self.processorChecksumVerified.targetComponentName == source.componentName
        assert self.processorChecksumVerified.targetComponentType == source.componentType
        assert self.processorChecksumVerified.targetSystemId == source.systemId
        assert self.processorChecksumVerified.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.processorChecksumVerified.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.processorChecksumVerified.set_target_from_component(badSource) == False
        assert self.processorChecksumVerified.targetId == 55

        source._componentName = 123
        assert self.processorChecksumVerified.set_target_from_component(source) == False

        self.processorChecksumVerified.lock()
        assert self.processorChecksumVerified.set_target_from_component(self.build_source()) == False

    """verify methods tests"""
    def test_verify_instance_checksum(self):
        source = self.build_source()
        assert self.processorChecksumVerified.verify_instance_checksum(source, source.checksum) == True
        assert self.processorChecksumVerified.isValid == True
        assert self.processorChecksumVerified.targetId == 55
        assert self.processorChecksumVerified.verify_instance_checksum(source, "bad checksum") == True
        assert self.processorChecksumVerified.isValid == False
        assert self.processorChecksumVerified.verify_instance_checksum(source, 123) == False
        assert self.processorChecksumVerified.verify_instance_checksum(SystemComponent(), "bad checksum") == False

        source._componentName = 123
        assert self.processorChecksumVerified.verify_instance_checksum(source, "bad checksum") == False

        self.processorChecksumVerified.lock()
        assert self.processorChecksumVerified.verify_instance_checksum(self.build_source(), "bad checksum") == False

    """update methods tests"""
    def test_update(self):
        assert self.processorChecksumVerified.update({
            "isValid": True,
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
        assert self.processorChecksumVerified.isValid == True
        assert self.processorChecksumVerified.accessorName == "new user"
        assert self.processorChecksumVerified.accessType == "write"
        assert self.processorChecksumVerified.targetProcessorCurrentFrequency == 4200.5
        assert self.processorChecksumVerified.targetProcessorUsagePercentage == 95.5
        assert self.processorChecksumVerified.targetComponentName == "new component"
        assert self.processorChecksumVerified.targetComponentType == "soundCard"
        assert self.processorChecksumVerified.targetSystemId == 8
        assert self.processorChecksumVerified.targetId == 43
        assert self.processorChecksumVerified.targetClassUuid == "new-target-uuid"
        assert self.processorChecksumVerified.targetClassName == "NewTarget"
        assert self.processorChecksumVerified.targetClassId == 11
        assert self.processorChecksumVerified.targetClassCode == 257
        assert self.processorChecksumVerified.description == "updated"

        assert self.processorChecksumVerified.update({"unknownKey": 1}) == False
        assert self.processorChecksumVerified.update("not_a_dict") == False
        assert self.processorChecksumVerified.update({"readOnly": True}) == True
        assert self.processorChecksumVerified.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.processorChecksumVerified.to_dict()
        assert data["isValid"] == False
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
        assert data["checksum"] == self.processorChecksumVerified.checksum
        assert "checksum" not in self.processorChecksumVerified.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = ProcessorChecksumVerified(readOnly=False)
        assert target.from_dict(self.processorChecksumVerified.to_dict()) == True
        assert target == self.processorChecksumVerified

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.processorChecksumVerified.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.processorChecksumVerified.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.processorChecksumVerified)
        assert "isValid: False" in text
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
        assert self.processorChecksumVerified.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.processorChecksumVerified.uuid == "restored-uuid"
        assert self.processorChecksumVerified.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.processorChecksumVerified.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.processorChecksumVerified.checksum
        assert self.processorChecksumVerified.restore_identity({}) == False
        assert self.processorChecksumVerified.checksum == checksum

        with self.assertRaises(TypeError):
            self.processorChecksumVerified.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.processorChecksumVerified.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.processorChecksumVerified.clone()
            assert clone.uuid != self.processorChecksumVerified.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.processorChecksumVerified.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedProcessorChecksumVerified = self.build_processorChecksumVerified(readOnly=True)
        assert lockedProcessorChecksumVerified.unlock() == True
        assert lockedProcessorChecksumVerified.instanceVersion == 2
        assert lockedProcessorChecksumVerified.unlock() == False
        assert lockedProcessorChecksumVerified.instanceVersion == 2
