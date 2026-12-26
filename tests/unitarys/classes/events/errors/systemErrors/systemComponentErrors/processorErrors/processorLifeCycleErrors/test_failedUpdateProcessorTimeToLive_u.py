"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedUpdateProcessorTimeToLive import *

class Test_failedUpdateProcessorTimeToLive_u(unittest.TestCase):
    """
        testing class of the FailedUpdateProcessorTimeToLive

            attribute:
                failedUpdateProcessorTimeToLive: class to test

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

    def build_failedUpdateProcessorTimeToLive(self, readOnly: bool = False):
        return FailedUpdateProcessorTimeToLive(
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
            eventType="failedUpdateProcessorTimeToLive",
            event="failed update processor time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateProcessorTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateProcessorTimeToLive",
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
            self.failedUpdateProcessorTimeToLive = self.build_failedUpdateProcessorTimeToLive()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateProcessorTimeToLive, FailedUpdateProcessorTimeToLive)
        assert isinstance(self.failedUpdateProcessorTimeToLive, ProcessorLifeCycleError)
        assert isinstance(self.failedUpdateProcessorTimeToLive, ProcessorError)
        assert isinstance(self.failedUpdateProcessorTimeToLive, ProcessorEvent)
        assert isinstance(self.failedUpdateProcessorTimeToLive, FailedUpdateSystemComponentTimeToLive)
        assert isinstance(self.failedUpdateProcessorTimeToLive, SystemComponentLifeCycleError)
        assert isinstance(self.failedUpdateProcessorTimeToLive, SystemComponentError)
        assert isinstance(self.failedUpdateProcessorTimeToLive, SystemComponentEvent)
        assert isinstance(self.failedUpdateProcessorTimeToLive, ClassLifeCycleError)
        assert isinstance(self.failedUpdateProcessorTimeToLive, ClassLifeCycleEvent)
        assert isinstance(self.failedUpdateProcessorTimeToLive, ClassError)
        assert isinstance(self.failedUpdateProcessorTimeToLive, ClassEvent)
        assert isinstance(self.failedUpdateProcessorTimeToLive, Error)
        assert isinstance(self.failedUpdateProcessorTimeToLive, Event)
        assert isinstance(self.failedUpdateProcessorTimeToLive, MainClass)
        assert isinstance(self.failedUpdateProcessorTimeToLive, Exception)

        assert self.failedUpdateProcessorTimeToLive.id == 1
        assert self.failedUpdateProcessorTimeToLive.targetProcessorCurrentFrequency == 3600.0
        assert self.failedUpdateProcessorTimeToLive.targetProcessorUsagePercentage == 12.5
        assert self.failedUpdateProcessorTimeToLive.targetComponentName == "test component"
        assert self.failedUpdateProcessorTimeToLive.targetComponentType == "graphicCard"
        assert self.failedUpdateProcessorTimeToLive.targetSystemId == 7
        assert self.failedUpdateProcessorTimeToLive.targetId == 42
        assert self.failedUpdateProcessorTimeToLive.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateProcessorTimeToLive.targetClassName == "TestTarget"
        assert self.failedUpdateProcessorTimeToLive.targetClassId == 10
        assert self.failedUpdateProcessorTimeToLive.targetClassCode == 256
        assert self.failedUpdateProcessorTimeToLive.eventType == "failedUpdateProcessorTimeToLive"
        assert self.failedUpdateProcessorTimeToLive.event == "failed update processor time to live"
        assert self.failedUpdateProcessorTimeToLive.classType == "FailedUpdateProcessorTimeToLive"
        assert self.failedUpdateProcessorTimeToLive.className == "FailedUpdateProcessorTimeToLive"
        assert self.failedUpdateProcessorTimeToLive.isConform == True

    def test_creation(self):
        defaultFailedUpdateProcessorTimeToLive = FailedUpdateProcessorTimeToLive()
        assert defaultFailedUpdateProcessorTimeToLive.id == 0
        assert defaultFailedUpdateProcessorTimeToLive.readOnly == True
        assert defaultFailedUpdateProcessorTimeToLive.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedUpdateProcessorTimeToLive.targetProcessorUsagePercentage == -1.0
        assert defaultFailedUpdateProcessorTimeToLive.targetComponentName == ""
        assert defaultFailedUpdateProcessorTimeToLive.targetComponentType == ""
        assert defaultFailedUpdateProcessorTimeToLive.targetSystemId == 0
        assert defaultFailedUpdateProcessorTimeToLive.targetId == 0
        assert defaultFailedUpdateProcessorTimeToLive.targetClassUuid == ""
        assert defaultFailedUpdateProcessorTimeToLive.targetClassName == ""
        assert defaultFailedUpdateProcessorTimeToLive.targetClassId == 0
        assert defaultFailedUpdateProcessorTimeToLive.targetClassCode == 0
        assert defaultFailedUpdateProcessorTimeToLive.eventType == "processorLifeCycleError"
        assert defaultFailedUpdateProcessorTimeToLive.event == "failed update processor time to live"
        assert defaultFailedUpdateProcessorTimeToLive.eventCode == 500
        assert defaultFailedUpdateProcessorTimeToLive.eventLevel == 2
        assert defaultFailedUpdateProcessorTimeToLive.classType == "FailedUpdateProcessorTimeToLive"
        assert defaultFailedUpdateProcessorTimeToLive.className == "FailedUpdateProcessorTimeToLive"
        assert defaultFailedUpdateProcessorTimeToLive.isConform == True

        with self.assertRaises(FailedUpdateProcessorTimeToLive):
            raise defaultFailedUpdateProcessorTimeToLive
        with self.assertRaises(ProcessorLifeCycleError):
            raise defaultFailedUpdateProcessorTimeToLive
        with self.assertRaises(ProcessorError):
            raise defaultFailedUpdateProcessorTimeToLive
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedUpdateProcessorTimeToLive
        with self.assertRaises(FailedUpdateSystemComponentTimeToLive):
            raise defaultFailedUpdateProcessorTimeToLive
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultFailedUpdateProcessorTimeToLive
        with self.assertRaises(SystemComponentError):
            raise defaultFailedUpdateProcessorTimeToLive
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedUpdateProcessorTimeToLive
        with self.assertRaises(ClassLifeCycleError):
            raise defaultFailedUpdateProcessorTimeToLive
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultFailedUpdateProcessorTimeToLive
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateProcessorTimeToLive
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateProcessorTimeToLive
        with self.assertRaises(Error):
            raise defaultFailedUpdateProcessorTimeToLive
        with self.assertRaises(Event):
            raise defaultFailedUpdateProcessorTimeToLive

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
                FailedUpdateProcessorTimeToLive(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateProcessorTimeToLive.to_dict()
        createdFailedUpdateProcessorTimeToLive = FailedUpdateProcessorTimeToLive.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateProcessorTimeToLive, FailedUpdateProcessorTimeToLive)
        assert createdFailedUpdateProcessorTimeToLive == self.failedUpdateProcessorTimeToLive
        assert createdFailedUpdateProcessorTimeToLive.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateProcessorTimeToLive.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorTimeToLive.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateProcessorTimeToLive = FailedUpdateProcessorTimeToLive.__init_from_json__(self.failedUpdateProcessorTimeToLive.to_json())
        assert isinstance(createdFailedUpdateProcessorTimeToLive, FailedUpdateProcessorTimeToLive)
        assert createdFailedUpdateProcessorTimeToLive == self.failedUpdateProcessorTimeToLive

        with self.assertRaises(TypeError):
            FailedUpdateProcessorTimeToLive.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorTimeToLive.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateProcessorTimeToLive = FailedUpdateProcessorTimeToLive.__init_from_bytes__(self.failedUpdateProcessorTimeToLive.to_bytes())
        assert isinstance(createdFailedUpdateProcessorTimeToLive, FailedUpdateProcessorTimeToLive)
        assert createdFailedUpdateProcessorTimeToLive == self.failedUpdateProcessorTimeToLive

        with self.assertRaises(TypeError):
            FailedUpdateProcessorTimeToLive.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateProcessorTimeToLive.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedUpdateProcessorTimeToLive, attributeName, newValue)
            assert getattr(self.failedUpdateProcessorTimeToLive, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateProcessorTimeToLive, attributeName, badValue)
            assert getattr(self.failedUpdateProcessorTimeToLive, attributeName) == newValue

            self.failedUpdateProcessorTimeToLive.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateProcessorTimeToLive, attributeName, newValue)
            self.failedUpdateProcessorTimeToLive.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateProcessorTimeToLive.check_attributes_conformity() == True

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
            value = getattr(self.failedUpdateProcessorTimeToLive, attributeName)
            setattr(self.failedUpdateProcessorTimeToLive, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateProcessorTimeToLive, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateProcessorTimeToLive.check_attributes_conformity() == False
            assert self.failedUpdateProcessorTimeToLive.isConform == False
            assert str(self.failedUpdateProcessorTimeToLive) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateProcessorTimeToLive, f"_{attributeName}", value)
            assert getattr(self.failedUpdateProcessorTimeToLive, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateProcessorTimeToLive.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateProcessorTimeToLive.set_target_from_instance(source) == True
        assert self.failedUpdateProcessorTimeToLive.targetId == 55
        assert self.failedUpdateProcessorTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorTimeToLive.targetClassName == source.className
        assert self.failedUpdateProcessorTimeToLive.targetClassId == 12
        assert self.failedUpdateProcessorTimeToLive.targetClassCode == 0x120
        assert self.failedUpdateProcessorTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateProcessorTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateProcessorTimeToLive.targetSystemId == source.systemId
        assert self.failedUpdateProcessorTimeToLive.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorTimeToLive.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessorTimeToLive.set_target_from_instance(badSource) == False
        assert self.failedUpdateProcessorTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessorTimeToLive.set_target_from_instance(source) == False

        self.failedUpdateProcessorTimeToLive.lock()
        assert self.failedUpdateProcessorTimeToLive.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedUpdateProcessorTimeToLive.set_target_from_component(source) == True
        assert self.failedUpdateProcessorTimeToLive.targetId == 55
        assert self.failedUpdateProcessorTimeToLive.targetClassUuid == source.uuid
        assert self.failedUpdateProcessorTimeToLive.targetClassName == source.className
        assert self.failedUpdateProcessorTimeToLive.targetClassId == 12
        assert self.failedUpdateProcessorTimeToLive.targetClassCode == 0x120
        assert self.failedUpdateProcessorTimeToLive.targetComponentName == source.componentName
        assert self.failedUpdateProcessorTimeToLive.targetComponentType == source.componentType
        assert self.failedUpdateProcessorTimeToLive.targetSystemId == source.systemId
        assert self.failedUpdateProcessorTimeToLive.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedUpdateProcessorTimeToLive.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedUpdateProcessorTimeToLive.set_target_from_component(badSource) == False
        assert self.failedUpdateProcessorTimeToLive.targetId == 55

        source._componentName = 123
        assert self.failedUpdateProcessorTimeToLive.set_target_from_component(source) == False

        self.failedUpdateProcessorTimeToLive.lock()
        assert self.failedUpdateProcessorTimeToLive.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateProcessorTimeToLive.update({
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
        assert self.failedUpdateProcessorTimeToLive.targetProcessorCurrentFrequency == 4200.5
        assert self.failedUpdateProcessorTimeToLive.targetProcessorUsagePercentage == 95.5
        assert self.failedUpdateProcessorTimeToLive.targetComponentName == "new component"
        assert self.failedUpdateProcessorTimeToLive.targetComponentType == "soundCard"
        assert self.failedUpdateProcessorTimeToLive.targetSystemId == 8
        assert self.failedUpdateProcessorTimeToLive.targetId == 43
        assert self.failedUpdateProcessorTimeToLive.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateProcessorTimeToLive.targetClassName == "NewTarget"
        assert self.failedUpdateProcessorTimeToLive.targetClassId == 11
        assert self.failedUpdateProcessorTimeToLive.targetClassCode == 257
        assert self.failedUpdateProcessorTimeToLive.description == "updated"

        assert self.failedUpdateProcessorTimeToLive.update({"unknownKey": 1}) == False
        assert self.failedUpdateProcessorTimeToLive.update("not_a_dict") == False
        assert self.failedUpdateProcessorTimeToLive.update({"readOnly": True}) == True
        assert self.failedUpdateProcessorTimeToLive.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateProcessorTimeToLive.to_dict()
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
        assert data["checksum"] == self.failedUpdateProcessorTimeToLive.checksum
        assert "checksum" not in self.failedUpdateProcessorTimeToLive.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateProcessorTimeToLive(readOnly=False)
        assert target.from_dict(self.failedUpdateProcessorTimeToLive.to_dict()) == True
        assert target == self.failedUpdateProcessorTimeToLive

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateProcessorTimeToLive.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateProcessorTimeToLive.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateProcessorTimeToLive)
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
        assert self.failedUpdateProcessorTimeToLive.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateProcessorTimeToLive.uuid == "restored-uuid"
        assert self.failedUpdateProcessorTimeToLive.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateProcessorTimeToLive.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateProcessorTimeToLive.checksum
        assert self.failedUpdateProcessorTimeToLive.restore_identity({}) == False
        assert self.failedUpdateProcessorTimeToLive.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateProcessorTimeToLive.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateProcessorTimeToLive.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateProcessorTimeToLive.clone()
            assert clone.uuid != self.failedUpdateProcessorTimeToLive.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateProcessorTimeToLive.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateProcessorTimeToLive = self.build_failedUpdateProcessorTimeToLive(readOnly=True)
        assert lockedFailedUpdateProcessorTimeToLive.unlock() == True
        assert lockedFailedUpdateProcessorTimeToLive.instanceVersion == 2
        assert lockedFailedUpdateProcessorTimeToLive.unlock() == False
        assert lockedFailedUpdateProcessorTimeToLive.instanceVersion == 2
