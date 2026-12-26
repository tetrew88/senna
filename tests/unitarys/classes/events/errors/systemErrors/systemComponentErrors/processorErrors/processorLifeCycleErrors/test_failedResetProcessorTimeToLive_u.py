"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedResetProcessorTimeToLive import *

class Test_failedResetProcessorTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedResetProcessorTimeToLive

            attribute:
                failedResetProcessorTimeToLive: class to test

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

    def build_failedResetProcessorTimeToLive(self, readOnly: bool = False):
        return FailedResetProcessorTimeToLive(
            id=1,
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
            eventType="failedResetProcessorTimeToLive",
            event="failed reset processor time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedResetProcessorTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedResetProcessorTimeToLive",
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
            self.failedResetProcessorTimeToLive = self.build_failedResetProcessorTimeToLive()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedResetProcessorTimeToLive, FailedResetProcessorTimeToLive)
        assert isinstance(self.failedResetProcessorTimeToLive, ProcessorLifeCycleError)
        assert isinstance(self.failedResetProcessorTimeToLive, ProcessorError)
        assert isinstance(self.failedResetProcessorTimeToLive, ProcessorEvent)
        assert isinstance(self.failedResetProcessorTimeToLive, FailedResetSystemComponentTimeToLive)
        assert isinstance(self.failedResetProcessorTimeToLive, SystemComponentLifeCycleError)
        assert isinstance(self.failedResetProcessorTimeToLive, SystemComponentError)
        assert isinstance(self.failedResetProcessorTimeToLive, SystemComponentEvent)
        assert isinstance(self.failedResetProcessorTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedResetProcessorTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedResetProcessorTimeToLive, ClassError)
        assert isinstance(self.failedResetProcessorTimeToLive, ClassEvent)
        assert isinstance(self.failedResetProcessorTimeToLive, Error)
        assert isinstance(self.failedResetProcessorTimeToLive, Event)
        assert isinstance(self.failedResetProcessorTimeToLive, MainClass)
        assert isinstance(self.failedResetProcessorTimeToLive, Exception)

        assert self.failedResetProcessorTimeToLive.id == 1
        assert self.failedResetProcessorTimeToLive.targetProcessorCurrentFrequency == 3600.0
        assert self.failedResetProcessorTimeToLive.targetProcessorUsagePercentage == 12.5
        assert self.failedResetProcessorTimeToLive.targetComponentName == "test component"
        assert self.failedResetProcessorTimeToLive.targetComponentType == "graphicCard"
        assert self.failedResetProcessorTimeToLive.targetSystemId == 7
        assert self.failedResetProcessorTimeToLive.targetId == 42
        assert self.failedResetProcessorTimeToLive.targetClassUuid == "test-target-uuid-1234"
        assert self.failedResetProcessorTimeToLive.targetClassName == "TestTarget"
        assert self.failedResetProcessorTimeToLive.targetClassId == 10
        assert self.failedResetProcessorTimeToLive.targetClassCode == 256
        assert self.failedResetProcessorTimeToLive.eventType == "failedResetProcessorTimeToLive"
        assert self.failedResetProcessorTimeToLive.event == "failed reset processor time to live"
        assert self.failedResetProcessorTimeToLive.classType == "FailedResetProcessorTimeToLive"
        assert self.failedResetProcessorTimeToLive.className == "FailedResetProcessorTimeToLive"
        assert self.failedResetProcessorTimeToLive.isConform == True

    def test_creation(self):
        defaultFailedResetProcessorTimeToLive = FailedResetProcessorTimeToLive()
        assert defaultFailedResetProcessorTimeToLive.id == 0
        assert defaultFailedResetProcessorTimeToLive.readOnly == True
        assert defaultFailedResetProcessorTimeToLive.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedResetProcessorTimeToLive.targetProcessorUsagePercentage == -1.0
        assert defaultFailedResetProcessorTimeToLive.targetComponentName == ""
        assert defaultFailedResetProcessorTimeToLive.targetComponentType == ""
        assert defaultFailedResetProcessorTimeToLive.targetSystemId == 0
        assert defaultFailedResetProcessorTimeToLive.targetId == 0
        assert defaultFailedResetProcessorTimeToLive.targetClassUuid == ""
        assert defaultFailedResetProcessorTimeToLive.targetClassName == ""
        assert defaultFailedResetProcessorTimeToLive.targetClassId == 0
        assert defaultFailedResetProcessorTimeToLive.targetClassCode == 0
        assert defaultFailedResetProcessorTimeToLive.eventType == "processorLifeCycleError"
        assert defaultFailedResetProcessorTimeToLive.event == "failed reset processor time to live"
        assert defaultFailedResetProcessorTimeToLive.eventCode == 500
        assert defaultFailedResetProcessorTimeToLive.eventLevel == 2
        assert defaultFailedResetProcessorTimeToLive.classType == "FailedResetProcessorTimeToLive"
        assert defaultFailedResetProcessorTimeToLive.className == "FailedResetProcessorTimeToLive"
        assert defaultFailedResetProcessorTimeToLive.isConform == True

        with self.assertRaises(FailedResetProcessorTimeToLive):
            raise defaultFailedResetProcessorTimeToLive
        with self.assertRaises(ProcessorLifeCycleError):
            raise defaultFailedResetProcessorTimeToLive
        with self.assertRaises(ProcessorError):
            raise defaultFailedResetProcessorTimeToLive
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedResetProcessorTimeToLive
        with self.assertRaises(FailedResetSystemComponentTimeToLive):
            raise defaultFailedResetProcessorTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedResetProcessorTimeToLive
        with self.assertRaises(SystemComponentError):
            raise defaultFailedResetProcessorTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedResetProcessorTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedResetProcessorTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedResetProcessorTimeToLive
        with self.assertRaises(ClassError):
            raise defaultFailedResetProcessorTimeToLive
        with self.assertRaises(ClassEvent):
            raise defaultFailedResetProcessorTimeToLive
        with self.assertRaises(Error):
            raise defaultFailedResetProcessorTimeToLive
        with self.assertRaises(Event):
            raise defaultFailedResetProcessorTimeToLive

        for attributeName, badValue in [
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
                FailedResetProcessorTimeToLive(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedResetProcessorTimeToLive.to_dict()
        createdFailedResetProcessorTimeToLive = FailedResetProcessorTimeToLive.__init_from_dict__(validDict)
        assert isinstance(createdFailedResetProcessorTimeToLive, FailedResetProcessorTimeToLive)
        assert createdFailedResetProcessorTimeToLive == self.failedResetProcessorTimeToLive
        assert createdFailedResetProcessorTimeToLive.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedResetProcessorTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedResetProcessorTimeToLive.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedResetProcessorTimeToLive = FailedResetProcessorTimeToLive.__init_from_json__(self.failedResetProcessorTimeToLive.to_json())
        assert isinstance(createdFailedResetProcessorTimeToLive, FailedResetProcessorTimeToLive)
        assert createdFailedResetProcessorTimeToLive == self.failedResetProcessorTimeToLive

        with self.assertRaises(TypeError):
            FailedResetProcessorTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedResetProcessorTimeToLive.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedResetProcessorTimeToLive = FailedResetProcessorTimeToLive.__init_from_bytes__(self.failedResetProcessorTimeToLive.to_bytes())
        assert isinstance(createdFailedResetProcessorTimeToLive, FailedResetProcessorTimeToLive)
        assert createdFailedResetProcessorTimeToLive == self.failedResetProcessorTimeToLive

        with self.assertRaises(TypeError):
            FailedResetProcessorTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedResetProcessorTimeToLive.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.failedResetProcessorTimeToLive, attributeName, newValue)
            assert getattr(self.failedResetProcessorTimeToLive, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedResetProcessorTimeToLive, attributeName, badValue)
            assert getattr(self.failedResetProcessorTimeToLive, attributeName) == newValue

            self.failedResetProcessorTimeToLive.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedResetProcessorTimeToLive, attributeName, newValue)
            self.failedResetProcessorTimeToLive.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedResetProcessorTimeToLive.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.failedResetProcessorTimeToLive, attributeName)
            setattr(self.failedResetProcessorTimeToLive, f"_{attributeName}", badValue)
            assert getattr(self.failedResetProcessorTimeToLive, f"check_{attributeName}_conformity")() == False
            assert self.failedResetProcessorTimeToLive.check_attributes_conformity() == False
            assert self.failedResetProcessorTimeToLive.isConform == False
            assert str(self.failedResetProcessorTimeToLive) == NOT_CONFORM_TEXT

            setattr(self.failedResetProcessorTimeToLive, f"_{attributeName}", value)
            assert getattr(self.failedResetProcessorTimeToLive, f"check_{attributeName}_conformity")() == True
            assert self.failedResetProcessorTimeToLive.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedResetProcessorTimeToLive.set_target_from_instance(source) == True
        assert self.failedResetProcessorTimeToLive.targetId == 55
        assert self.failedResetProcessorTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetProcessorTimeToLive.targetClassName == source.className
        assert self.failedResetProcessorTimeToLive.targetClassId == 12
        assert self.failedResetProcessorTimeToLive.targetClassCode == 0x120
        assert self.failedResetProcessorTimeToLive.targetComponentName == source.componentName
        assert self.failedResetProcessorTimeToLive.targetComponentType == source.componentType
        assert self.failedResetProcessorTimeToLive.targetSystemId == source.systemId
        assert self.failedResetProcessorTimeToLive.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedResetProcessorTimeToLive.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedResetProcessorTimeToLive.set_target_from_instance(badSource) == False
        assert self.failedResetProcessorTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedResetProcessorTimeToLive.set_target_from_instance(source) == False

        self.failedResetProcessorTimeToLive.lock()
        assert self.failedResetProcessorTimeToLive.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedResetProcessorTimeToLive.set_target_from_component(source) == True
        assert self.failedResetProcessorTimeToLive.targetId == 55
        assert self.failedResetProcessorTimeToLive.targetClassUuid == source.uuid
        assert self.failedResetProcessorTimeToLive.targetClassName == source.className
        assert self.failedResetProcessorTimeToLive.targetClassId == 12
        assert self.failedResetProcessorTimeToLive.targetClassCode == 0x120
        assert self.failedResetProcessorTimeToLive.targetComponentName == source.componentName
        assert self.failedResetProcessorTimeToLive.targetComponentType == source.componentType
        assert self.failedResetProcessorTimeToLive.targetSystemId == source.systemId
        assert self.failedResetProcessorTimeToLive.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedResetProcessorTimeToLive.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedResetProcessorTimeToLive.set_target_from_component(badSource) == False
        assert self.failedResetProcessorTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedResetProcessorTimeToLive.set_target_from_component(source) == False

        self.failedResetProcessorTimeToLive.lock()
        assert self.failedResetProcessorTimeToLive.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedResetProcessorTimeToLive.update({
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
        assert self.failedResetProcessorTimeToLive.targetProcessorCurrentFrequency == 4200.5
        assert self.failedResetProcessorTimeToLive.targetProcessorUsagePercentage == 95.5
        assert self.failedResetProcessorTimeToLive.targetComponentName == "new component"
        assert self.failedResetProcessorTimeToLive.targetComponentType == "soundCard"
        assert self.failedResetProcessorTimeToLive.targetSystemId == 8
        assert self.failedResetProcessorTimeToLive.targetId == 43
        assert self.failedResetProcessorTimeToLive.targetClassUuid == "new-target-uuid"
        assert self.failedResetProcessorTimeToLive.targetClassName == "NewTarget"
        assert self.failedResetProcessorTimeToLive.targetClassId == 11
        assert self.failedResetProcessorTimeToLive.targetClassCode == 257
        assert self.failedResetProcessorTimeToLive.description == "updated"

        assert self.failedResetProcessorTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedResetProcessorTimeToLive.update("not_a_dict") == False
        assert self.failedResetProcessorTimeToLive.update({"readOnly": True}) == True
        assert self.failedResetProcessorTimeToLive.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedResetProcessorTimeToLive.to_dict()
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
        assert data["checksum"] == self.failedResetProcessorTimeToLive.checksum
        assert "checksum" not in self.failedResetProcessorTimeToLive.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedResetProcessorTimeToLive(readOnly=False)
        assert target.from_dict(self.failedResetProcessorTimeToLive.to_dict()) == True
        assert target == self.failedResetProcessorTimeToLive

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedResetProcessorTimeToLive.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedResetProcessorTimeToLive.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedResetProcessorTimeToLive)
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
        assert self.failedResetProcessorTimeToLive.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedResetProcessorTimeToLive.uuid == "restored-uuid"
        assert self.failedResetProcessorTimeToLive.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedResetProcessorTimeToLive.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedResetProcessorTimeToLive.checksum
        assert self.failedResetProcessorTimeToLive.restore_identity({}) == False
        assert self.failedResetProcessorTimeToLive.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedResetProcessorTimeToLive.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedResetProcessorTimeToLive.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedResetProcessorTimeToLive.clone()
            assert clone.uuid != self.failedResetProcessorTimeToLive.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedResetProcessorTimeToLive.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedResetProcessorTimeToLive = self.build_failedResetProcessorTimeToLive(readOnly=True)
        assert lockedFailedResetProcessorTimeToLive.unlock() == True
        assert lockedFailedResetProcessorTimeToLive.instanceVersion == 2
        assert lockedFailedResetProcessorTimeToLive.unlock() == False
        assert lockedFailedResetProcessorTimeToLive.instanceVersion == 2
