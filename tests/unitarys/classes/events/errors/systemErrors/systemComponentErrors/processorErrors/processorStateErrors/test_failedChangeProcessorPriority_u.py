"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedChangeProcessorPriority import *

class Test_failedChangeProcessorPriority_u(unittest.TestCase):
    """
        testing class of the FailedChangeProcessorPriority

            attribute:
                failedChangeProcessorPriority: class to test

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

    def build_failedChangeProcessorPriority(self, readOnly: bool = False):
        return FailedChangeProcessorPriority(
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
            eventType="failedChangeProcessorPriority",
            event="failed change processor priority",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeProcessorPriority",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeProcessorPriority",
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
            self.failedChangeProcessorPriority = self.build_failedChangeProcessorPriority()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedChangeProcessorPriority, FailedChangeProcessorPriority)
        assert isinstance(self.failedChangeProcessorPriority, ProcessorStateError)
        assert isinstance(self.failedChangeProcessorPriority, ProcessorError)
        assert isinstance(self.failedChangeProcessorPriority, ProcessorEvent)
        assert isinstance(self.failedChangeProcessorPriority, FailedChangeSystemComponentPriority)
        assert isinstance(self.failedChangeProcessorPriority, SystemComponentStateError)
        assert isinstance(self.failedChangeProcessorPriority, SystemComponentError)
        assert isinstance(self.failedChangeProcessorPriority, SystemComponentEvent)
        assert isinstance(self.failedChangeProcessorPriority, ClassStateError)
        assert isinstance(self.failedChangeProcessorPriority, ClassStateEvent)
        assert isinstance(self.failedChangeProcessorPriority, ClassError)
        assert isinstance(self.failedChangeProcessorPriority, ClassEvent)
        assert isinstance(self.failedChangeProcessorPriority, Error)
        assert isinstance(self.failedChangeProcessorPriority, Event)
        assert isinstance(self.failedChangeProcessorPriority, MainClass)
        assert isinstance(self.failedChangeProcessorPriority, Exception)

        assert self.failedChangeProcessorPriority.id == 1
        assert self.failedChangeProcessorPriority.stateName == "readOnly"
        assert self.failedChangeProcessorPriority.oldState == "False"
        assert self.failedChangeProcessorPriority.newState == "True"
        assert self.failedChangeProcessorPriority.targetProcessorCurrentFrequency == 3600.0
        assert self.failedChangeProcessorPriority.targetProcessorUsagePercentage == 12.5
        assert self.failedChangeProcessorPriority.targetComponentName == "test component"
        assert self.failedChangeProcessorPriority.targetComponentType == "graphicCard"
        assert self.failedChangeProcessorPriority.targetSystemId == 7
        assert self.failedChangeProcessorPriority.targetId == 42
        assert self.failedChangeProcessorPriority.targetClassUuid == "test-target-uuid-1234"
        assert self.failedChangeProcessorPriority.targetClassName == "TestTarget"
        assert self.failedChangeProcessorPriority.targetClassId == 10
        assert self.failedChangeProcessorPriority.targetClassCode == 256
        assert self.failedChangeProcessorPriority.eventType == "failedChangeProcessorPriority"
        assert self.failedChangeProcessorPriority.event == "failed change processor priority"
        assert self.failedChangeProcessorPriority.classType == "FailedChangeProcessorPriority"
        assert self.failedChangeProcessorPriority.className == "FailedChangeProcessorPriority"
        assert self.failedChangeProcessorPriority.isConform == True

    def test_creation(self):
        defaultFailedChangeProcessorPriority = FailedChangeProcessorPriority()
        assert defaultFailedChangeProcessorPriority.id == 0
        assert defaultFailedChangeProcessorPriority.readOnly == True
        assert defaultFailedChangeProcessorPriority.stateName == "priority"
        assert defaultFailedChangeProcessorPriority.oldState == "0"
        assert defaultFailedChangeProcessorPriority.newState == "1"
        assert defaultFailedChangeProcessorPriority.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedChangeProcessorPriority.targetProcessorUsagePercentage == -1.0
        assert defaultFailedChangeProcessorPriority.targetComponentName == ""
        assert defaultFailedChangeProcessorPriority.targetComponentType == ""
        assert defaultFailedChangeProcessorPriority.targetSystemId == 0
        assert defaultFailedChangeProcessorPriority.targetId == 0
        assert defaultFailedChangeProcessorPriority.targetClassUuid == ""
        assert defaultFailedChangeProcessorPriority.targetClassName == ""
        assert defaultFailedChangeProcessorPriority.targetClassId == 0
        assert defaultFailedChangeProcessorPriority.targetClassCode == 0
        assert defaultFailedChangeProcessorPriority.eventType == "processorStateError"
        assert defaultFailedChangeProcessorPriority.event == "failed change processor priority"
        assert defaultFailedChangeProcessorPriority.eventCode == 500
        assert defaultFailedChangeProcessorPriority.eventLevel == 2
        assert defaultFailedChangeProcessorPriority.classType == "FailedChangeProcessorPriority"
        assert defaultFailedChangeProcessorPriority.className == "FailedChangeProcessorPriority"
        assert defaultFailedChangeProcessorPriority.isConform == True

        with self.assertRaises(FailedChangeProcessorPriority):
            raise defaultFailedChangeProcessorPriority
        with self.assertRaises(ProcessorStateError):
            raise defaultFailedChangeProcessorPriority
        with self.assertRaises(ProcessorError):
            raise defaultFailedChangeProcessorPriority
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedChangeProcessorPriority
        with self.assertRaises(FailedChangeSystemComponentPriority):
            raise defaultFailedChangeProcessorPriority
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedChangeProcessorPriority
        with self.assertRaises(SystemComponentError):
            raise defaultFailedChangeProcessorPriority
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedChangeProcessorPriority
        with self.assertRaises(ClassStateError):
            raise defaultFailedChangeProcessorPriority
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedChangeProcessorPriority
        with self.assertRaises(ClassError):
            raise defaultFailedChangeProcessorPriority
        with self.assertRaises(ClassEvent):
            raise defaultFailedChangeProcessorPriority
        with self.assertRaises(Error):
            raise defaultFailedChangeProcessorPriority
        with self.assertRaises(Event):
            raise defaultFailedChangeProcessorPriority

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
                FailedChangeProcessorPriority(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedChangeProcessorPriority.to_dict()
        createdFailedChangeProcessorPriority = FailedChangeProcessorPriority.__init_from_dict__(validDict)
        assert isinstance(createdFailedChangeProcessorPriority, FailedChangeProcessorPriority)
        assert createdFailedChangeProcessorPriority == self.failedChangeProcessorPriority
        assert createdFailedChangeProcessorPriority.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedChangeProcessorPriority.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedChangeProcessorPriority.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedChangeProcessorPriority = FailedChangeProcessorPriority.__init_from_json__(self.failedChangeProcessorPriority.to_json())
        assert isinstance(createdFailedChangeProcessorPriority, FailedChangeProcessorPriority)
        assert createdFailedChangeProcessorPriority == self.failedChangeProcessorPriority

        with self.assertRaises(TypeError):
            FailedChangeProcessorPriority.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedChangeProcessorPriority.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedChangeProcessorPriority = FailedChangeProcessorPriority.__init_from_bytes__(self.failedChangeProcessorPriority.to_bytes())
        assert isinstance(createdFailedChangeProcessorPriority, FailedChangeProcessorPriority)
        assert createdFailedChangeProcessorPriority == self.failedChangeProcessorPriority

        with self.assertRaises(TypeError):
            FailedChangeProcessorPriority.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedChangeProcessorPriority.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedChangeProcessorPriority, attributeName, newValue)
            assert getattr(self.failedChangeProcessorPriority, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedChangeProcessorPriority, attributeName, badValue)
            assert getattr(self.failedChangeProcessorPriority, attributeName) == newValue

            self.failedChangeProcessorPriority.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedChangeProcessorPriority, attributeName, newValue)
            self.failedChangeProcessorPriority.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedChangeProcessorPriority.check_attributes_conformity() == True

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
            value = getattr(self.failedChangeProcessorPriority, attributeName)
            setattr(self.failedChangeProcessorPriority, f"_{attributeName}", badValue)
            assert getattr(self.failedChangeProcessorPriority, f"check_{attributeName}_conformity")() == False
            assert self.failedChangeProcessorPriority.check_attributes_conformity() == False
            assert self.failedChangeProcessorPriority.isConform == False
            assert str(self.failedChangeProcessorPriority) == NOT_CONFORM_TEXT

            setattr(self.failedChangeProcessorPriority, f"_{attributeName}", value)
            assert getattr(self.failedChangeProcessorPriority, f"check_{attributeName}_conformity")() == True
            assert self.failedChangeProcessorPriority.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedChangeProcessorPriority.set_target_from_instance(source) == True
        assert self.failedChangeProcessorPriority.targetId == 55
        assert self.failedChangeProcessorPriority.targetClassUuid == source.uuid
        assert self.failedChangeProcessorPriority.targetClassName == source.className
        assert self.failedChangeProcessorPriority.targetClassId == 12
        assert self.failedChangeProcessorPriority.targetClassCode == 0x120
        assert self.failedChangeProcessorPriority.targetComponentName == source.componentName
        assert self.failedChangeProcessorPriority.targetComponentType == source.componentType
        assert self.failedChangeProcessorPriority.targetSystemId == source.systemId
        assert self.failedChangeProcessorPriority.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedChangeProcessorPriority.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedChangeProcessorPriority.set_target_from_instance(badSource) == False
        assert self.failedChangeProcessorPriority.targetId == 55

        source._componentName = 123
        assert self.failedChangeProcessorPriority.set_target_from_instance(source) == False

        self.failedChangeProcessorPriority.lock()
        assert self.failedChangeProcessorPriority.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedChangeProcessorPriority.set_target_from_component(source) == True
        assert self.failedChangeProcessorPriority.targetId == 55
        assert self.failedChangeProcessorPriority.targetClassUuid == source.uuid
        assert self.failedChangeProcessorPriority.targetClassName == source.className
        assert self.failedChangeProcessorPriority.targetClassId == 12
        assert self.failedChangeProcessorPriority.targetClassCode == 0x120
        assert self.failedChangeProcessorPriority.targetComponentName == source.componentName
        assert self.failedChangeProcessorPriority.targetComponentType == source.componentType
        assert self.failedChangeProcessorPriority.targetSystemId == source.systemId
        assert self.failedChangeProcessorPriority.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedChangeProcessorPriority.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedChangeProcessorPriority.set_target_from_component(badSource) == False
        assert self.failedChangeProcessorPriority.targetId == 55

        source._componentName = 123
        assert self.failedChangeProcessorPriority.set_target_from_component(source) == False

        self.failedChangeProcessorPriority.lock()
        assert self.failedChangeProcessorPriority.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedChangeProcessorPriority.update({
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
        assert self.failedChangeProcessorPriority.stateName == "isActive"
        assert self.failedChangeProcessorPriority.oldState == "old"
        assert self.failedChangeProcessorPriority.newState == "new"
        assert self.failedChangeProcessorPriority.targetProcessorCurrentFrequency == 4200.5
        assert self.failedChangeProcessorPriority.targetProcessorUsagePercentage == 95.5
        assert self.failedChangeProcessorPriority.targetComponentName == "new component"
        assert self.failedChangeProcessorPriority.targetComponentType == "soundCard"
        assert self.failedChangeProcessorPriority.targetSystemId == 8
        assert self.failedChangeProcessorPriority.targetId == 43
        assert self.failedChangeProcessorPriority.targetClassUuid == "new-target-uuid"
        assert self.failedChangeProcessorPriority.targetClassName == "NewTarget"
        assert self.failedChangeProcessorPriority.targetClassId == 11
        assert self.failedChangeProcessorPriority.targetClassCode == 257
        assert self.failedChangeProcessorPriority.description == "updated"

        assert self.failedChangeProcessorPriority.update({"unknownKey": 1}) == False
        assert self.failedChangeProcessorPriority.update("not_a_dict") == False
        assert self.failedChangeProcessorPriority.update({"readOnly": True}) == True
        assert self.failedChangeProcessorPriority.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedChangeProcessorPriority.to_dict()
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
        assert data["checksum"] == self.failedChangeProcessorPriority.checksum
        assert "checksum" not in self.failedChangeProcessorPriority.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedChangeProcessorPriority(readOnly=False)
        assert target.from_dict(self.failedChangeProcessorPriority.to_dict()) == True
        assert target == self.failedChangeProcessorPriority

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedChangeProcessorPriority.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedChangeProcessorPriority.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedChangeProcessorPriority)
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
        assert self.failedChangeProcessorPriority.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedChangeProcessorPriority.uuid == "restored-uuid"
        assert self.failedChangeProcessorPriority.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedChangeProcessorPriority.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedChangeProcessorPriority.checksum
        assert self.failedChangeProcessorPriority.restore_identity({}) == False
        assert self.failedChangeProcessorPriority.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedChangeProcessorPriority.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedChangeProcessorPriority.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedChangeProcessorPriority.clone()
            assert clone.uuid != self.failedChangeProcessorPriority.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedChangeProcessorPriority.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedChangeProcessorPriority = self.build_failedChangeProcessorPriority(readOnly=True)
        assert lockedFailedChangeProcessorPriority.unlock() == True
        assert lockedFailedChangeProcessorPriority.instanceVersion == 2
        assert lockedFailedChangeProcessorPriority.unlock() == False
        assert lockedFailedChangeProcessorPriority.instanceVersion == 2
