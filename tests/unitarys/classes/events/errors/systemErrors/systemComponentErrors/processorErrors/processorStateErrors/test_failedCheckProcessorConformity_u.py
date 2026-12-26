"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedCheckProcessorConformity import *

class Test_failedCheckProcessorConformity_u(unittest.TestCase):
    """
        testing class of the FailedCheckProcessorConformity

            attribute:
                failedCheckProcessorConformity: class to test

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

    def build_failedCheckProcessorConformity(self, readOnly: bool = False):
        return FailedCheckProcessorConformity(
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
            eventType="failedCheckProcessorConformity",
            event="failed check processor conformity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckProcessorConformity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckProcessorConformity",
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
            self.failedCheckProcessorConformity = self.build_failedCheckProcessorConformity()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckProcessorConformity, FailedCheckProcessorConformity)
        assert isinstance(self.failedCheckProcessorConformity, ProcessorStateError)
        assert isinstance(self.failedCheckProcessorConformity, ProcessorError)
        assert isinstance(self.failedCheckProcessorConformity, ProcessorEvent)
        assert isinstance(self.failedCheckProcessorConformity, FailedCheckSystemComponentConformity)
        assert isinstance(self.failedCheckProcessorConformity, SystemComponentStateError)
        assert isinstance(self.failedCheckProcessorConformity, SystemComponentError)
        assert isinstance(self.failedCheckProcessorConformity, SystemComponentEvent)
        assert isinstance(self.failedCheckProcessorConformity, ClassStateError)
        assert isinstance(self.failedCheckProcessorConformity, ClassStateEvent)
        assert isinstance(self.failedCheckProcessorConformity, ClassError)
        assert isinstance(self.failedCheckProcessorConformity, ClassEvent)
        assert isinstance(self.failedCheckProcessorConformity, Error)
        assert isinstance(self.failedCheckProcessorConformity, Event)
        assert isinstance(self.failedCheckProcessorConformity, MainClass)
        assert isinstance(self.failedCheckProcessorConformity, Exception)

        assert self.failedCheckProcessorConformity.id == 1
        assert self.failedCheckProcessorConformity.stateName == "readOnly"
        assert self.failedCheckProcessorConformity.oldState == "False"
        assert self.failedCheckProcessorConformity.newState == "True"
        assert self.failedCheckProcessorConformity.targetProcessorCurrentFrequency == 3600.0
        assert self.failedCheckProcessorConformity.targetProcessorUsagePercentage == 12.5
        assert self.failedCheckProcessorConformity.targetComponentName == "test component"
        assert self.failedCheckProcessorConformity.targetComponentType == "graphicCard"
        assert self.failedCheckProcessorConformity.targetSystemId == 7
        assert self.failedCheckProcessorConformity.targetId == 42
        assert self.failedCheckProcessorConformity.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckProcessorConformity.targetClassName == "TestTarget"
        assert self.failedCheckProcessorConformity.targetClassId == 10
        assert self.failedCheckProcessorConformity.targetClassCode == 256
        assert self.failedCheckProcessorConformity.eventType == "failedCheckProcessorConformity"
        assert self.failedCheckProcessorConformity.event == "failed check processor conformity"
        assert self.failedCheckProcessorConformity.classType == "FailedCheckProcessorConformity"
        assert self.failedCheckProcessorConformity.className == "FailedCheckProcessorConformity"
        assert self.failedCheckProcessorConformity.isConform == True

    def test_creation(self):
        defaultFailedCheckProcessorConformity = FailedCheckProcessorConformity()
        assert defaultFailedCheckProcessorConformity.id == 0
        assert defaultFailedCheckProcessorConformity.readOnly == True
        assert defaultFailedCheckProcessorConformity.stateName == "isConform"
        assert defaultFailedCheckProcessorConformity.oldState == "False"
        assert defaultFailedCheckProcessorConformity.newState == "True"
        assert defaultFailedCheckProcessorConformity.targetProcessorCurrentFrequency == -1.0
        assert defaultFailedCheckProcessorConformity.targetProcessorUsagePercentage == -1.0
        assert defaultFailedCheckProcessorConformity.targetComponentName == ""
        assert defaultFailedCheckProcessorConformity.targetComponentType == ""
        assert defaultFailedCheckProcessorConformity.targetSystemId == 0
        assert defaultFailedCheckProcessorConformity.targetId == 0
        assert defaultFailedCheckProcessorConformity.targetClassUuid == ""
        assert defaultFailedCheckProcessorConformity.targetClassName == ""
        assert defaultFailedCheckProcessorConformity.targetClassId == 0
        assert defaultFailedCheckProcessorConformity.targetClassCode == 0
        assert defaultFailedCheckProcessorConformity.eventType == "processorStateError"
        assert defaultFailedCheckProcessorConformity.event == "failed check processor conformity"
        assert defaultFailedCheckProcessorConformity.eventCode == 500
        assert defaultFailedCheckProcessorConformity.eventLevel == 2
        assert defaultFailedCheckProcessorConformity.classType == "FailedCheckProcessorConformity"
        assert defaultFailedCheckProcessorConformity.className == "FailedCheckProcessorConformity"
        assert defaultFailedCheckProcessorConformity.isConform == True

        with self.assertRaises(FailedCheckProcessorConformity):
            raise defaultFailedCheckProcessorConformity
        with self.assertRaises(ProcessorStateError):
            raise defaultFailedCheckProcessorConformity
        with self.assertRaises(ProcessorError):
            raise defaultFailedCheckProcessorConformity
        with self.assertRaises(ProcessorEvent):
            raise defaultFailedCheckProcessorConformity
        with self.assertRaises(FailedCheckSystemComponentConformity):
            raise defaultFailedCheckProcessorConformity
        with self.assertRaises(SystemComponentStateError):
            raise defaultFailedCheckProcessorConformity
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckProcessorConformity
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckProcessorConformity
        with self.assertRaises(ClassStateError):
            raise defaultFailedCheckProcessorConformity
        with self.assertRaises(ClassStateEvent):
            raise defaultFailedCheckProcessorConformity
        with self.assertRaises(ClassError):
            raise defaultFailedCheckProcessorConformity
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckProcessorConformity
        with self.assertRaises(Error):
            raise defaultFailedCheckProcessorConformity
        with self.assertRaises(Event):
            raise defaultFailedCheckProcessorConformity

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
                FailedCheckProcessorConformity(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckProcessorConformity.to_dict()
        createdFailedCheckProcessorConformity = FailedCheckProcessorConformity.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckProcessorConformity, FailedCheckProcessorConformity)
        assert createdFailedCheckProcessorConformity == self.failedCheckProcessorConformity
        assert createdFailedCheckProcessorConformity.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckProcessorConformity.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckProcessorConformity.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckProcessorConformity = FailedCheckProcessorConformity.__init_from_json__(self.failedCheckProcessorConformity.to_json())
        assert isinstance(createdFailedCheckProcessorConformity, FailedCheckProcessorConformity)
        assert createdFailedCheckProcessorConformity == self.failedCheckProcessorConformity

        with self.assertRaises(TypeError):
            FailedCheckProcessorConformity.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckProcessorConformity.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckProcessorConformity = FailedCheckProcessorConformity.__init_from_bytes__(self.failedCheckProcessorConformity.to_bytes())
        assert isinstance(createdFailedCheckProcessorConformity, FailedCheckProcessorConformity)
        assert createdFailedCheckProcessorConformity == self.failedCheckProcessorConformity

        with self.assertRaises(TypeError):
            FailedCheckProcessorConformity.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckProcessorConformity.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckProcessorConformity, attributeName, newValue)
            assert getattr(self.failedCheckProcessorConformity, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckProcessorConformity, attributeName, badValue)
            assert getattr(self.failedCheckProcessorConformity, attributeName) == newValue

            self.failedCheckProcessorConformity.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckProcessorConformity, attributeName, newValue)
            self.failedCheckProcessorConformity.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckProcessorConformity.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckProcessorConformity, attributeName)
            setattr(self.failedCheckProcessorConformity, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckProcessorConformity, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckProcessorConformity.check_attributes_conformity() == False
            assert self.failedCheckProcessorConformity.isConform == False
            assert str(self.failedCheckProcessorConformity) == NOT_CONFORM_TEXT

            setattr(self.failedCheckProcessorConformity, f"_{attributeName}", value)
            assert getattr(self.failedCheckProcessorConformity, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckProcessorConformity.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckProcessorConformity.set_target_from_instance(source) == True
        assert self.failedCheckProcessorConformity.targetId == 55
        assert self.failedCheckProcessorConformity.targetClassUuid == source.uuid
        assert self.failedCheckProcessorConformity.targetClassName == source.className
        assert self.failedCheckProcessorConformity.targetClassId == 12
        assert self.failedCheckProcessorConformity.targetClassCode == 0x120
        assert self.failedCheckProcessorConformity.targetComponentName == source.componentName
        assert self.failedCheckProcessorConformity.targetComponentType == source.componentType
        assert self.failedCheckProcessorConformity.targetSystemId == source.systemId
        assert self.failedCheckProcessorConformity.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCheckProcessorConformity.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedCheckProcessorConformity.set_target_from_instance(badSource) == False
        assert self.failedCheckProcessorConformity.targetId == 55

        source._componentName = 123
        assert self.failedCheckProcessorConformity.set_target_from_instance(source) == False

        self.failedCheckProcessorConformity.lock()
        assert self.failedCheckProcessorConformity.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckProcessorConformity.set_target_from_component(source) == True
        assert self.failedCheckProcessorConformity.targetId == 55
        assert self.failedCheckProcessorConformity.targetClassUuid == source.uuid
        assert self.failedCheckProcessorConformity.targetClassName == source.className
        assert self.failedCheckProcessorConformity.targetClassId == 12
        assert self.failedCheckProcessorConformity.targetClassCode == 0x120
        assert self.failedCheckProcessorConformity.targetComponentName == source.componentName
        assert self.failedCheckProcessorConformity.targetComponentType == source.componentType
        assert self.failedCheckProcessorConformity.targetSystemId == source.systemId
        assert self.failedCheckProcessorConformity.targetProcessorCurrentFrequency == source.processorCurrentFrequency
        assert self.failedCheckProcessorConformity.targetProcessorUsagePercentage == source.processorUsagePercentage

        # only a processor can be the target
        for badSource in [SystemComponent(), "not_a_processor", None]:
            assert self.failedCheckProcessorConformity.set_target_from_component(badSource) == False
        assert self.failedCheckProcessorConformity.targetId == 55

        source._componentName = 123
        assert self.failedCheckProcessorConformity.set_target_from_component(source) == False

        self.failedCheckProcessorConformity.lock()
        assert self.failedCheckProcessorConformity.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckProcessorConformity.update({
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
        assert self.failedCheckProcessorConformity.stateName == "isActive"
        assert self.failedCheckProcessorConformity.oldState == "old"
        assert self.failedCheckProcessorConformity.newState == "new"
        assert self.failedCheckProcessorConformity.targetProcessorCurrentFrequency == 4200.5
        assert self.failedCheckProcessorConformity.targetProcessorUsagePercentage == 95.5
        assert self.failedCheckProcessorConformity.targetComponentName == "new component"
        assert self.failedCheckProcessorConformity.targetComponentType == "soundCard"
        assert self.failedCheckProcessorConformity.targetSystemId == 8
        assert self.failedCheckProcessorConformity.targetId == 43
        assert self.failedCheckProcessorConformity.targetClassUuid == "new-target-uuid"
        assert self.failedCheckProcessorConformity.targetClassName == "NewTarget"
        assert self.failedCheckProcessorConformity.targetClassId == 11
        assert self.failedCheckProcessorConformity.targetClassCode == 257
        assert self.failedCheckProcessorConformity.description == "updated"

        assert self.failedCheckProcessorConformity.update({"unknownKey": 1}) == False
        assert self.failedCheckProcessorConformity.update("not_a_dict") == False
        assert self.failedCheckProcessorConformity.update({"readOnly": True}) == True
        assert self.failedCheckProcessorConformity.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckProcessorConformity.to_dict()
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
        assert data["checksum"] == self.failedCheckProcessorConformity.checksum
        assert "checksum" not in self.failedCheckProcessorConformity.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckProcessorConformity(readOnly=False)
        assert target.from_dict(self.failedCheckProcessorConformity.to_dict()) == True
        assert target == self.failedCheckProcessorConformity

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckProcessorConformity.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckProcessorConformity.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckProcessorConformity)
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
        assert self.failedCheckProcessorConformity.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckProcessorConformity.uuid == "restored-uuid"
        assert self.failedCheckProcessorConformity.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckProcessorConformity.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckProcessorConformity.checksum
        assert self.failedCheckProcessorConformity.restore_identity({}) == False
        assert self.failedCheckProcessorConformity.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckProcessorConformity.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckProcessorConformity.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckProcessorConformity.clone()
            assert clone.uuid != self.failedCheckProcessorConformity.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckProcessorConformity.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckProcessorConformity = self.build_failedCheckProcessorConformity(readOnly=True)
        assert lockedFailedCheckProcessorConformity.unlock() == True
        assert lockedFailedCheckProcessorConformity.instanceVersion == 2
        assert lockedFailedCheckProcessorConformity.unlock() == False
        assert lockedFailedCheckProcessorConformity.instanceVersion == 2
