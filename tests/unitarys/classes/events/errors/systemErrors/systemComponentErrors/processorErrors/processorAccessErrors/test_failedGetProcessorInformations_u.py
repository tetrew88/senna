"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorAccessErrors.failedGetProcessorInformations import *

class Test_failedGetProcessorInformations_u(unittest.TestCase):
    """
        testing class of the FailedGetProcessorInformations

            attribute:
                failedGetProcessorInformations: class to test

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

    def build_failedGetProcessorInformations(self, readOnly: bool = False):
        return FailedGetProcessorInformations(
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
            eventType="failedGetProcessorInformations",
            event="failed get processor informations",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedGetProcessorInformations",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedGetProcessorInformations",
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
            self.failedGetProcessorInformations = self.build_failedGetProcessorInformations()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedGetProcessorInformations, FailedGetProcessorInformations)
        assert isinstance(self.failedGetProcessorInformations, ProcessorAccessError)
        assert isinstance(self.failedGetProcessorInformations, ProcessorError)
        assert isinstance(self.failedGetProcessorInformations, ProcessorEvent)
        assert isinstance(self.failedGetProcessorInformations, FailedGetSystemComponentInformations)
        assert isinstance(self.failedGetProcessorInformations, SystemComponentAccessError)
        assert isinstance(self.failedGetProcessorInformations, SystemComponentError)
        assert isinstance(self.failedGetProcessorInformations, SystemComponentEvent)
        assert isinstance(self.failedGetProcessorInformations, ClassAccessError)
        assert isinstance(self.failedGetProcessorInformations, ClassAccessEvent)
        assert isinstance(self.failedGetProcessorInformations, ClassError)
        assert isinstance(self.failedGetProcessorInformations, ClassEvent)
        assert isinstance(self.failedGetProcessorInformations, Error)
        assert isinstance(self.failedGetProcessorInformations, Event)
        assert isinstance(self.failedGetProcessorInformations, MainClass)
        assert isinstance(self.failedGetProcessorInformations, Exception)

        assert self.failedGetProcessorInformations.id == 1
        assert self.failedGetProcessorInformations.accessorName == "test user"
        assert self.failedGetProcessorInformations.accessType == "read"
        assert self.failedGetProcessorInformations.targetProcessorCurrentFrequency == 3600.0
        assert self.failedGetProcessorInformations.targetProcessorUsagePercentage == 12.5
        assert self.failedGetProcessorInformations.targetComponentName == "test component"
        assert self.failedGetProcessorInformations.targetComponentType == "graphicCard"
        assert self.failedGetProcessorInformations.targetSystemId == 7
        assert self.failedGetProcessorInformations.targetId == 42
        assert self.failedGetProcessorInformations.targetClassUuid == "test-target-uuid-1234"
        assert self.failedGetProcessorInformations.targetClassName == "TestTarget"
        assert self.failedGetProcessorInformations.targetClassId == 10
        assert self.failedGetProcessorInformations.targetClassCode == 256
        assert self.failedGetProcessorInformations.eventType == "failedGetProcessorInformations"
        assert self.failedGetProcessorInformations.event == "failed get processor informations"
        assert self.failedGetProcessorInformations.classType == "FailedGetProcessorInformations"
        assert self.failedGetProcessorInformations.className == "FailedGetProcessorInformations"
        assert self.failedGetProcessorInformations.isConform == True

    def test_creation(self):
        defaultFailedGetProcessorInformations = FailedGetProcessorInformations()
        assert defaultFailedGetProcessorInformations.id == 0
        assert defaultFailedGetProcessorInformations.readOnly == True
        assert defaultFailedGetProcessorInformations.accessorName == ""
        assert defaultFailedGetProcessorInformations.accessType == "inspect"
        assert defaultFailedGetProcessorInformations.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedGetProcessorInformations.targetProcessorUsagePercentage == -1.0
        assert defaultFailedGetProcessorInformations.targetComponentName == ""
        assert defaultFailedGetProcessorInformations.targetComponentType == ""
        assert defaultFailedGetProcessorInformations.targetSystemId == 0
        assert defaultFailedGetProcessorInformations.targetId == 0
        assert defaultFailedGetProcessorInformations.targetClassUuid == ""
        assert defaultFailedGetProcessorInformations.targetClassName == ""
        assert defaultFailedGetProcessorInformations.targetClassId == 0
        assert defaultFailedGetProcessorInformations.targetClassCode == 0
        assert defaultFailedGetProcessorInformations.eventType == "processorAccessError"
        assert defaultFailedGetProcessorInformations.event == "failed get processor informations"
        assert defaultFailedGetProcessorInformations.eventCode == 500
        assert defaultFailedGetProcessorInformations.eventLevel == 2
        assert defaultFailedGetProcessorInformations.classType == "FailedGetProcessorInformations"
        assert defaultFailedGetProcessorInformations.className == "FailedGetProcessorInformations"
        assert defaultFailedGetProcessorInformations.isConform == True

        with self.assertRaises(FailedGetProcessorInformations):
            raise defaultFailedGetProcessorInformations
        with self.assertRaises(ProcessorAccessError):
            raise defaultFailedGetProcessorInformations
        with self.assertRaises(ProcessorError):
            raise defaultFailedGetProcessorInformations
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedGetProcessorInformations
        with self.assertRaises(FailedGetSystemComponentInformations):
            raise defaultFailedGetProcessorInformations
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedGetProcessorInformations
        with self.assertRaises(SystemComponentError):
            raise defaultFailedGetProcessorInformations
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedGetProcessorInformations
        with self.assertRaises(ClassAccessError):
            raise defaultFailedGetProcessorInformations
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedGetProcessorInformations
        with self.assertRaises(ClassError):
            raise defaultFailedGetProcessorInformations
        with self.assertRaises(ClassEvent):
            raise defaultFailedGetProcessorInformations
        with self.assertRaises(Error):
            raise defaultFailedGetProcessorInformations
        with self.assertRaises(Event):
            raise defaultFailedGetProcessorInformations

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
                FailedGetProcessorInformations(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedGetProcessorInformations.to_dict()
        createdFailedGetProcessorInformations = FailedGetProcessorInformations.__init_from_dict__(validDict)
        assert isinstance(createdFailedGetProcessorInformations, FailedGetProcessorInformations)
        assert createdFailedGetProcessorInformations == self.failedGetProcessorInformations
        assert createdFailedGetProcessorInformations.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedGetProcessorInformations.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetProcessorInformations.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedGetProcessorInformations = FailedGetProcessorInformations.__init_from_json__(self.failedGetProcessorInformations.to_json())
        assert isinstance(createdFailedGetProcessorInformations, FailedGetProcessorInformations)
        assert createdFailedGetProcessorInformations == self.failedGetProcessorInformations

        with self.assertRaises(TypeError):
            FailedGetProcessorInformations.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetProcessorInformations.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedGetProcessorInformations = FailedGetProcessorInformations.__init_from_bytes__(self.failedGetProcessorInformations.to_bytes())
        assert isinstance(createdFailedGetProcessorInformations, FailedGetProcessorInformations)
        assert createdFailedGetProcessorInformations == self.failedGetProcessorInformations

        with self.assertRaises(TypeError):
            FailedGetProcessorInformations.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetProcessorInformations.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedGetProcessorInformations, attributeName, newValue)
            assert getattr(self.failedGetProcessorInformations, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetProcessorInformations, attributeName, badValue)
            assert getattr(self.failedGetProcessorInformations, attributeName) == newValue

            self.failedGetProcessorInformations.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedGetProcessorInformations, attributeName, newValue)
            self.failedGetProcessorInformations.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedGetProcessorInformations.check_attributes_conformity() == True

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
            value = getattr(self.failedGetProcessorInformations, attributeName)
            setattr(self.failedGetProcessorInformations, f"_{attributeName}", badValue)
            assert getattr(self.failedGetProcessorInformations, f"check_{attributeName}_conformity")() == False
            assert self.failedGetProcessorInformations.check_attributes_conformity() == False
            assert self.failedGetProcessorInformations.isConform == False
            assert str(self.failedGetProcessorInformations) == NOT_CONFORM_TEXT

            setattr(self.failedGetProcessorInformations, f"_{attributeName}", value)
            assert getattr(self.failedGetProcessorInformations, f"check_{attributeName}_conformity")() == True
            assert self.failedGetProcessorInformations.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedGetProcessorInformations.set_target_from_instance(source) == True
        assert self.failedGetProcessorInformations.targetId == 55
        assert self.failedGetProcessorInformations.targetClassUuid == source.uuid
        assert self.failedGetProcessorInformations.targetClassName == source.className
        assert self.failedGetProcessorInformations.targetClassId == 12
        assert self.failedGetProcessorInformations.targetClassCode == 0x120
        assert self.failedGetProcessorInformations.targetComponentName == source.componentName
        assert self.failedGetProcessorInformations.targetComponentType == source.componentType
        assert self.failedGetProcessorInformations.targetSystemId == source.systemId
        assert self.failedGetProcessorInformations.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedGetProcessorInformations.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedGetProcessorInformations.set_target_from_instance(badSource) == False
        assert self.failedGetProcessorInformations.targetId == 55

        source._componentName = 123
        assert self.failedGetProcessorInformations.set_target_from_instance(source) == False

        self.failedGetProcessorInformations.lock()
        assert self.failedGetProcessorInformations.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedGetProcessorInformations.set_target_from_component(source) == True
        assert self.failedGetProcessorInformations.targetId == 55
        assert self.failedGetProcessorInformations.targetClassUuid == source.uuid
        assert self.failedGetProcessorInformations.targetClassName == source.className
        assert self.failedGetProcessorInformations.targetClassId == 12
        assert self.failedGetProcessorInformations.targetClassCode == 0x120
        assert self.failedGetProcessorInformations.targetComponentName == source.componentName
        assert self.failedGetProcessorInformations.targetComponentType == source.componentType
        assert self.failedGetProcessorInformations.targetSystemId == source.systemId
        assert self.failedGetProcessorInformations.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedGetProcessorInformations.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedGetProcessorInformations.set_target_from_component(badSource) == False
        assert self.failedGetProcessorInformations.targetId == 55

        source._componentName = 123
        assert self.failedGetProcessorInformations.set_target_from_component(source) == False

        self.failedGetProcessorInformations.lock()
        assert self.failedGetProcessorInformations.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedGetProcessorInformations.update({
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
        assert self.failedGetProcessorInformations.accessorName == "new user"
        assert self.failedGetProcessorInformations.accessType == "write"
        assert self.failedGetProcessorInformations.targetProcessorCurrentFrequency == 4200.5
        assert self.failedGetProcessorInformations.targetProcessorUsagePercentage == 95.5
        assert self.failedGetProcessorInformations.targetComponentName == "new component"
        assert self.failedGetProcessorInformations.targetComponentType == "soundCard"
        assert self.failedGetProcessorInformations.targetSystemId == 8
        assert self.failedGetProcessorInformations.targetId == 43
        assert self.failedGetProcessorInformations.targetClassUuid == "new-target-uuid"
        assert self.failedGetProcessorInformations.targetClassName == "NewTarget"
        assert self.failedGetProcessorInformations.targetClassId == 11
        assert self.failedGetProcessorInformations.targetClassCode == 257
        assert self.failedGetProcessorInformations.description == "updated"

        assert self.failedGetProcessorInformations.update({"unknownKey": 1}) == False
        assert self.failedGetProcessorInformations.update("not_a_dict") == False
        assert self.failedGetProcessorInformations.update({"readOnly": True}) == True
        assert self.failedGetProcessorInformations.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedGetProcessorInformations.to_dict()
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
        assert data["checksum"] == self.failedGetProcessorInformations.checksum
        assert "checksum" not in self.failedGetProcessorInformations.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedGetProcessorInformations(readOnly=False)
        assert target.from_dict(self.failedGetProcessorInformations.to_dict()) == True
        assert target == self.failedGetProcessorInformations

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedGetProcessorInformations.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedGetProcessorInformations.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedGetProcessorInformations)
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
        assert self.failedGetProcessorInformations.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedGetProcessorInformations.uuid == "restored-uuid"
        assert self.failedGetProcessorInformations.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedGetProcessorInformations.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedGetProcessorInformations.checksum
        assert self.failedGetProcessorInformations.restore_identity({}) == False
        assert self.failedGetProcessorInformations.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedGetProcessorInformations.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedGetProcessorInformations.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedGetProcessorInformations.clone()
            assert clone.uuid != self.failedGetProcessorInformations.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedGetProcessorInformations.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedGetProcessorInformations = self.build_failedGetProcessorInformations(readOnly=True)
        assert lockedFailedGetProcessorInformations.unlock() == True
        assert lockedFailedGetProcessorInformations.instanceVersion == 2
        assert lockedFailedGetProcessorInformations.unlock() == False
        assert lockedFailedGetProcessorInformations.instanceVersion == 2
