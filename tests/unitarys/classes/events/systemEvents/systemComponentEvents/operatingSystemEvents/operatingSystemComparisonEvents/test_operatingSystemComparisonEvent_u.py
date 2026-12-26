"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemComparisonEvents.operatingSystemComparisonEvent import *

class Test_operatingSystemComparisonEvent_u(unittest.TestCase):
    """
        testing class of the OperatingSystemComparisonEvent

            attribute:
                operatingSystemComparisonEvent: class to test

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

    def build_operatingSystemComparisonEvent(self, readOnly: bool = False):
        return OperatingSystemComparisonEvent(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="operatingSystemComparisonEvent",
            event="operating system comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemComparisonEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemComparisonEvent",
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
            self.operatingSystemComparisonEvent = self.build_operatingSystemComparisonEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemComparisonEvent, OperatingSystemComparisonEvent)
        assert isinstance(self.operatingSystemComparisonEvent, OperatingSystemEvent)
        assert isinstance(self.operatingSystemComparisonEvent, SystemComponentComparisonEvent)
        assert isinstance(self.operatingSystemComparisonEvent, SystemComponentEvent)
        assert isinstance(self.operatingSystemComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.operatingSystemComparisonEvent, ClassEvent)
        assert isinstance(self.operatingSystemComparisonEvent, Event)
        assert isinstance(self.operatingSystemComparisonEvent, MainClass)
        assert isinstance(self.operatingSystemComparisonEvent, Exception)

        assert self.operatingSystemComparisonEvent.id == 1
        assert self.operatingSystemComparisonEvent.comparedId == 50
        assert self.operatingSystemComparisonEvent.comparedClassUuid == "test-compared-uuid"
        assert self.operatingSystemComparisonEvent.comparedClassName == "TestCompared"
        assert self.operatingSystemComparisonEvent.comparedClassId == 14
        assert self.operatingSystemComparisonEvent.comparedClassCode == 320
        assert self.operatingSystemComparisonEvent.targetOperatingSystemRelease == "11"
        assert self.operatingSystemComparisonEvent.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemComparisonEvent.targetComponentName == "test component"
        assert self.operatingSystemComparisonEvent.targetComponentType == "graphicCard"
        assert self.operatingSystemComparisonEvent.targetSystemId == 7
        assert self.operatingSystemComparisonEvent.targetId == 42
        assert self.operatingSystemComparisonEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemComparisonEvent.targetClassName == "TestTarget"
        assert self.operatingSystemComparisonEvent.targetClassId == 10
        assert self.operatingSystemComparisonEvent.targetClassCode == 256
        assert self.operatingSystemComparisonEvent.eventType == "operatingSystemComparisonEvent"
        assert self.operatingSystemComparisonEvent.event == "operating system comparison event"
        assert self.operatingSystemComparisonEvent.classType == "OperatingSystemComparisonEvent"
        assert self.operatingSystemComparisonEvent.className == "OperatingSystemComparisonEvent"
        assert self.operatingSystemComparisonEvent.isConform == True

    def test_creation(self):
        defaultOperatingSystemComparisonEvent = OperatingSystemComparisonEvent()
        assert defaultOperatingSystemComparisonEvent.id == 0
        assert defaultOperatingSystemComparisonEvent.readOnly == True
        assert defaultOperatingSystemComparisonEvent.comparedId == 0
        assert defaultOperatingSystemComparisonEvent.comparedClassUuid == ""
        assert defaultOperatingSystemComparisonEvent.comparedClassName == ""
        assert defaultOperatingSystemComparisonEvent.comparedClassId == 0
        assert defaultOperatingSystemComparisonEvent.comparedClassCode == 0
        assert defaultOperatingSystemComparisonEvent.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemComparisonEvent.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemComparisonEvent.targetComponentName == ""
        assert defaultOperatingSystemComparisonEvent.targetComponentType == ""
        assert defaultOperatingSystemComparisonEvent.targetSystemId == 0
        assert defaultOperatingSystemComparisonEvent.targetId == 0
        assert defaultOperatingSystemComparisonEvent.targetClassUuid == ""
        assert defaultOperatingSystemComparisonEvent.targetClassName == ""
        assert defaultOperatingSystemComparisonEvent.targetClassId == 0
        assert defaultOperatingSystemComparisonEvent.targetClassCode == 0
        assert defaultOperatingSystemComparisonEvent.eventType == "operatingSystemComparisonEvent"
        assert defaultOperatingSystemComparisonEvent.event == "operating system comparison event"
        assert defaultOperatingSystemComparisonEvent.eventCode == 0
        assert defaultOperatingSystemComparisonEvent.eventLevel == 0
        assert defaultOperatingSystemComparisonEvent.classType == "OperatingSystemComparisonEvent"
        assert defaultOperatingSystemComparisonEvent.className == "OperatingSystemComparisonEvent"
        assert defaultOperatingSystemComparisonEvent.isConform == True

        with self.assertRaises(OperatingSystemComparisonEvent):
            raise defaultOperatingSystemComparisonEvent
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemComparisonEvent
        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultOperatingSystemComparisonEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemComparisonEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultOperatingSystemComparisonEvent
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemComparisonEvent
        with self.assertRaises(Event):
            raise defaultOperatingSystemComparisonEvent

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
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
                OperatingSystemComparisonEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemComparisonEvent.to_dict()
        createdOperatingSystemComparisonEvent = OperatingSystemComparisonEvent.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemComparisonEvent, OperatingSystemComparisonEvent)
        assert createdOperatingSystemComparisonEvent == self.operatingSystemComparisonEvent
        assert createdOperatingSystemComparisonEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemComparisonEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemComparisonEvent = OperatingSystemComparisonEvent.__init_from_json__(self.operatingSystemComparisonEvent.to_json())
        assert isinstance(createdOperatingSystemComparisonEvent, OperatingSystemComparisonEvent)
        assert createdOperatingSystemComparisonEvent == self.operatingSystemComparisonEvent

        with self.assertRaises(TypeError):
            OperatingSystemComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemComparisonEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemComparisonEvent = OperatingSystemComparisonEvent.__init_from_bytes__(self.operatingSystemComparisonEvent.to_bytes())
        assert isinstance(createdOperatingSystemComparisonEvent, OperatingSystemComparisonEvent)
        assert createdOperatingSystemComparisonEvent == self.operatingSystemComparisonEvent

        with self.assertRaises(TypeError):
            OperatingSystemComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemComparisonEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
            ("targetOperatingSystemRelease", "12", 123),
            ("targetOperatingSystemVersion", "12.0.1", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.operatingSystemComparisonEvent, attributeName, newValue)
            assert getattr(self.operatingSystemComparisonEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemComparisonEvent, attributeName, badValue)
            assert getattr(self.operatingSystemComparisonEvent, attributeName) == newValue

            self.operatingSystemComparisonEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemComparisonEvent, attributeName, newValue)
            self.operatingSystemComparisonEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemComparisonEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetOperatingSystemRelease", 123),
            ("targetOperatingSystemVersion", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.operatingSystemComparisonEvent, attributeName)
            setattr(self.operatingSystemComparisonEvent, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemComparisonEvent, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemComparisonEvent.check_attributes_conformity() == False
            assert self.operatingSystemComparisonEvent.isConform == False
            assert str(self.operatingSystemComparisonEvent) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemComparisonEvent, f"_{attributeName}", value)
            assert getattr(self.operatingSystemComparisonEvent, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemComparisonEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemComparisonEvent.set_target_from_instance(source) == True
        assert self.operatingSystemComparisonEvent.targetId == 55
        assert self.operatingSystemComparisonEvent.targetClassUuid == source.uuid
        assert self.operatingSystemComparisonEvent.targetClassName == source.className
        assert self.operatingSystemComparisonEvent.targetClassId == 12
        assert self.operatingSystemComparisonEvent.targetClassCode == 0x120
        assert self.operatingSystemComparisonEvent.targetComponentName == source.componentName
        assert self.operatingSystemComparisonEvent.targetComponentType == source.componentType
        assert self.operatingSystemComparisonEvent.targetSystemId == source.systemId
        assert self.operatingSystemComparisonEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemComparisonEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemComparisonEvent.set_target_from_instance(badSource) == False
        assert self.operatingSystemComparisonEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemComparisonEvent.set_target_from_instance(source) == False

        self.operatingSystemComparisonEvent.lock()
        assert self.operatingSystemComparisonEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemComparisonEvent.set_target_from_component(source) == True
        assert self.operatingSystemComparisonEvent.targetId == 55
        assert self.operatingSystemComparisonEvent.targetClassUuid == source.uuid
        assert self.operatingSystemComparisonEvent.targetClassName == source.className
        assert self.operatingSystemComparisonEvent.targetClassId == 12
        assert self.operatingSystemComparisonEvent.targetClassCode == 0x120
        assert self.operatingSystemComparisonEvent.targetComponentName == source.componentName
        assert self.operatingSystemComparisonEvent.targetComponentType == source.componentType
        assert self.operatingSystemComparisonEvent.targetSystemId == source.systemId
        assert self.operatingSystemComparisonEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemComparisonEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemComparisonEvent.set_target_from_component(badSource) == False
        assert self.operatingSystemComparisonEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemComparisonEvent.set_target_from_component(source) == False

        self.operatingSystemComparisonEvent.lock()
        assert self.operatingSystemComparisonEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemComparisonEvent.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
            "targetOperatingSystemRelease": "12",
            "targetOperatingSystemVersion": "12.0.1",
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
        assert self.operatingSystemComparisonEvent.comparedId == 51
        assert self.operatingSystemComparisonEvent.comparedClassUuid == "new-compared-uuid"
        assert self.operatingSystemComparisonEvent.comparedClassName == "NewCompared"
        assert self.operatingSystemComparisonEvent.comparedClassId == 15
        assert self.operatingSystemComparisonEvent.comparedClassCode == 321
        assert self.operatingSystemComparisonEvent.targetOperatingSystemRelease == "12"
        assert self.operatingSystemComparisonEvent.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemComparisonEvent.targetComponentName == "new component"
        assert self.operatingSystemComparisonEvent.targetComponentType == "soundCard"
        assert self.operatingSystemComparisonEvent.targetSystemId == 8
        assert self.operatingSystemComparisonEvent.targetId == 43
        assert self.operatingSystemComparisonEvent.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemComparisonEvent.targetClassName == "NewTarget"
        assert self.operatingSystemComparisonEvent.targetClassId == 11
        assert self.operatingSystemComparisonEvent.targetClassCode == 257
        assert self.operatingSystemComparisonEvent.description == "updated"

        assert self.operatingSystemComparisonEvent.update({"unknownKey": 1}) == False
        assert self.operatingSystemComparisonEvent.update("not_a_dict") == False
        assert self.operatingSystemComparisonEvent.update({"readOnly": True}) == True
        assert self.operatingSystemComparisonEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemComparisonEvent.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
        assert data["targetOperatingSystemRelease"] == "11"
        assert data["targetOperatingSystemVersion"] == "10.0.26100"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.operatingSystemComparisonEvent.checksum
        assert "checksum" not in self.operatingSystemComparisonEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemComparisonEvent(readOnly=False)
        assert target.from_dict(self.operatingSystemComparisonEvent.to_dict()) == True
        assert target == self.operatingSystemComparisonEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemComparisonEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemComparisonEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemComparisonEvent)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
        assert "targetOperatingSystemRelease: 11" in text
        assert "targetOperatingSystemVersion: 10.0.26100" in text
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
        assert self.operatingSystemComparisonEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemComparisonEvent.uuid == "restored-uuid"
        assert self.operatingSystemComparisonEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemComparisonEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemComparisonEvent.checksum
        assert self.operatingSystemComparisonEvent.restore_identity({}) == False
        assert self.operatingSystemComparisonEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemComparisonEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemComparisonEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemComparisonEvent.clone()
            assert clone.uuid != self.operatingSystemComparisonEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemComparisonEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemComparisonEvent = self.build_operatingSystemComparisonEvent(readOnly=True)
        assert lockedOperatingSystemComparisonEvent.unlock() == True
        assert lockedOperatingSystemComparisonEvent.instanceVersion == 2
        assert lockedOperatingSystemComparisonEvent.unlock() == False
        assert lockedOperatingSystemComparisonEvent.instanceVersion == 2
