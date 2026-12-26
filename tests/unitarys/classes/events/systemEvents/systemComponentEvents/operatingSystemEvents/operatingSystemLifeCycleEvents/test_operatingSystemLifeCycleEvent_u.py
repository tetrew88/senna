"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemLifeCycleEvent import *

class Test_operatingSystemLifeCycleEvent_u(unittest.TestCase):
    """
        testing class of the OperatingSystemLifeCycleEvent

            attribute:
                operatingSystemLifeCycleEvent: class to test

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

    def build_operatingSystemLifeCycleEvent(self, readOnly: bool = False):
        return OperatingSystemLifeCycleEvent(
            id=1,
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
            eventType="operatingSystemLifeCycleEvent",
            event="operating system life cycle event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemLifeCycleEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemLifeCycleEvent",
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
            self.operatingSystemLifeCycleEvent = self.build_operatingSystemLifeCycleEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemLifeCycleEvent, OperatingSystemLifeCycleEvent)
        assert isinstance(self.operatingSystemLifeCycleEvent, OperatingSystemEvent)
        assert isinstance(self.operatingSystemLifeCycleEvent, SystemComponentLifeCycleEvent)
        assert isinstance(self.operatingSystemLifeCycleEvent, SystemComponentEvent)
        assert isinstance(self.operatingSystemLifeCycleEvent, ClassLifeCycleEvent)
        assert isinstance(self.operatingSystemLifeCycleEvent, ClassEvent)
        assert isinstance(self.operatingSystemLifeCycleEvent, Event)
        assert isinstance(self.operatingSystemLifeCycleEvent, MainClass)
        assert isinstance(self.operatingSystemLifeCycleEvent, Exception)

        assert self.operatingSystemLifeCycleEvent.id == 1
        assert self.operatingSystemLifeCycleEvent.targetOperatingSystemRelease == "11"
        assert self.operatingSystemLifeCycleEvent.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemLifeCycleEvent.targetComponentName == "test component"
        assert self.operatingSystemLifeCycleEvent.targetComponentType == "graphicCard"
        assert self.operatingSystemLifeCycleEvent.targetSystemId == 7
        assert self.operatingSystemLifeCycleEvent.targetId == 42
        assert self.operatingSystemLifeCycleEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemLifeCycleEvent.targetClassName == "TestTarget"
        assert self.operatingSystemLifeCycleEvent.targetClassId == 10
        assert self.operatingSystemLifeCycleEvent.targetClassCode == 256
        assert self.operatingSystemLifeCycleEvent.eventType == "operatingSystemLifeCycleEvent"
        assert self.operatingSystemLifeCycleEvent.event == "operating system life cycle event"
        assert self.operatingSystemLifeCycleEvent.classType == "OperatingSystemLifeCycleEvent"
        assert self.operatingSystemLifeCycleEvent.className == "OperatingSystemLifeCycleEvent"
        assert self.operatingSystemLifeCycleEvent.isConform == True

    def test_creation(self):
        defaultOperatingSystemLifeCycleEvent = OperatingSystemLifeCycleEvent()
        assert defaultOperatingSystemLifeCycleEvent.id == 0
        assert defaultOperatingSystemLifeCycleEvent.readOnly == True
        assert defaultOperatingSystemLifeCycleEvent.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemLifeCycleEvent.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemLifeCycleEvent.targetComponentName == ""
        assert defaultOperatingSystemLifeCycleEvent.targetComponentType == ""
        assert defaultOperatingSystemLifeCycleEvent.targetSystemId == 0
        assert defaultOperatingSystemLifeCycleEvent.targetId == 0
        assert defaultOperatingSystemLifeCycleEvent.targetClassUuid == ""
        assert defaultOperatingSystemLifeCycleEvent.targetClassName == ""
        assert defaultOperatingSystemLifeCycleEvent.targetClassId == 0
        assert defaultOperatingSystemLifeCycleEvent.targetClassCode == 0
        assert defaultOperatingSystemLifeCycleEvent.eventType == "operatingSystemLifeCycleEvent"
        assert defaultOperatingSystemLifeCycleEvent.event == "operating system life cycle event"
        assert defaultOperatingSystemLifeCycleEvent.eventCode == 0
        assert defaultOperatingSystemLifeCycleEvent.eventLevel == 0
        assert defaultOperatingSystemLifeCycleEvent.classType == "OperatingSystemLifeCycleEvent"
        assert defaultOperatingSystemLifeCycleEvent.className == "OperatingSystemLifeCycleEvent"
        assert defaultOperatingSystemLifeCycleEvent.isConform == True

        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise defaultOperatingSystemLifeCycleEvent
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemLifeCycleEvent
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultOperatingSystemLifeCycleEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemLifeCycleEvent
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultOperatingSystemLifeCycleEvent
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemLifeCycleEvent
        with self.assertRaises(Event):
            raise defaultOperatingSystemLifeCycleEvent

        for attributeName, badValue in [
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
                OperatingSystemLifeCycleEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemLifeCycleEvent.to_dict()
        createdOperatingSystemLifeCycleEvent = OperatingSystemLifeCycleEvent.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemLifeCycleEvent, OperatingSystemLifeCycleEvent)
        assert createdOperatingSystemLifeCycleEvent == self.operatingSystemLifeCycleEvent
        assert createdOperatingSystemLifeCycleEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemLifeCycleEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLifeCycleEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemLifeCycleEvent = OperatingSystemLifeCycleEvent.__init_from_json__(self.operatingSystemLifeCycleEvent.to_json())
        assert isinstance(createdOperatingSystemLifeCycleEvent, OperatingSystemLifeCycleEvent)
        assert createdOperatingSystemLifeCycleEvent == self.operatingSystemLifeCycleEvent

        with self.assertRaises(TypeError):
            OperatingSystemLifeCycleEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLifeCycleEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemLifeCycleEvent = OperatingSystemLifeCycleEvent.__init_from_bytes__(self.operatingSystemLifeCycleEvent.to_bytes())
        assert isinstance(createdOperatingSystemLifeCycleEvent, OperatingSystemLifeCycleEvent)
        assert createdOperatingSystemLifeCycleEvent == self.operatingSystemLifeCycleEvent

        with self.assertRaises(TypeError):
            OperatingSystemLifeCycleEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLifeCycleEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.operatingSystemLifeCycleEvent, attributeName, newValue)
            assert getattr(self.operatingSystemLifeCycleEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemLifeCycleEvent, attributeName, badValue)
            assert getattr(self.operatingSystemLifeCycleEvent, attributeName) == newValue

            self.operatingSystemLifeCycleEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemLifeCycleEvent, attributeName, newValue)
            self.operatingSystemLifeCycleEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemLifeCycleEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.operatingSystemLifeCycleEvent, attributeName)
            setattr(self.operatingSystemLifeCycleEvent, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemLifeCycleEvent, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemLifeCycleEvent.check_attributes_conformity() == False
            assert self.operatingSystemLifeCycleEvent.isConform == False
            assert str(self.operatingSystemLifeCycleEvent) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemLifeCycleEvent, f"_{attributeName}", value)
            assert getattr(self.operatingSystemLifeCycleEvent, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemLifeCycleEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemLifeCycleEvent.set_target_from_instance(source) == True
        assert self.operatingSystemLifeCycleEvent.targetId == 55
        assert self.operatingSystemLifeCycleEvent.targetClassUuid == source.uuid
        assert self.operatingSystemLifeCycleEvent.targetClassName == source.className
        assert self.operatingSystemLifeCycleEvent.targetClassId == 12
        assert self.operatingSystemLifeCycleEvent.targetClassCode == 0x120
        assert self.operatingSystemLifeCycleEvent.targetComponentName == source.componentName
        assert self.operatingSystemLifeCycleEvent.targetComponentType == source.componentType
        assert self.operatingSystemLifeCycleEvent.targetSystemId == source.systemId
        assert self.operatingSystemLifeCycleEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLifeCycleEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemLifeCycleEvent.set_target_from_instance(badSource) == False
        assert self.operatingSystemLifeCycleEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemLifeCycleEvent.set_target_from_instance(source) == False

        self.operatingSystemLifeCycleEvent.lock()
        assert self.operatingSystemLifeCycleEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemLifeCycleEvent.set_target_from_component(source) == True
        assert self.operatingSystemLifeCycleEvent.targetId == 55
        assert self.operatingSystemLifeCycleEvent.targetClassUuid == source.uuid
        assert self.operatingSystemLifeCycleEvent.targetClassName == source.className
        assert self.operatingSystemLifeCycleEvent.targetClassId == 12
        assert self.operatingSystemLifeCycleEvent.targetClassCode == 0x120
        assert self.operatingSystemLifeCycleEvent.targetComponentName == source.componentName
        assert self.operatingSystemLifeCycleEvent.targetComponentType == source.componentType
        assert self.operatingSystemLifeCycleEvent.targetSystemId == source.systemId
        assert self.operatingSystemLifeCycleEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLifeCycleEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemLifeCycleEvent.set_target_from_component(badSource) == False
        assert self.operatingSystemLifeCycleEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemLifeCycleEvent.set_target_from_component(source) == False

        self.operatingSystemLifeCycleEvent.lock()
        assert self.operatingSystemLifeCycleEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemLifeCycleEvent.update({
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
        assert self.operatingSystemLifeCycleEvent.targetOperatingSystemRelease == "12"
        assert self.operatingSystemLifeCycleEvent.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemLifeCycleEvent.targetComponentName == "new component"
        assert self.operatingSystemLifeCycleEvent.targetComponentType == "soundCard"
        assert self.operatingSystemLifeCycleEvent.targetSystemId == 8
        assert self.operatingSystemLifeCycleEvent.targetId == 43
        assert self.operatingSystemLifeCycleEvent.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemLifeCycleEvent.targetClassName == "NewTarget"
        assert self.operatingSystemLifeCycleEvent.targetClassId == 11
        assert self.operatingSystemLifeCycleEvent.targetClassCode == 257
        assert self.operatingSystemLifeCycleEvent.description == "updated"

        assert self.operatingSystemLifeCycleEvent.update({"unknownKey": 1}) == False
        assert self.operatingSystemLifeCycleEvent.update("not_a_dict") == False
        assert self.operatingSystemLifeCycleEvent.update({"readOnly": True}) == True
        assert self.operatingSystemLifeCycleEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemLifeCycleEvent.to_dict()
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
        assert data["checksum"] == self.operatingSystemLifeCycleEvent.checksum
        assert "checksum" not in self.operatingSystemLifeCycleEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemLifeCycleEvent(readOnly=False)
        assert target.from_dict(self.operatingSystemLifeCycleEvent.to_dict()) == True
        assert target == self.operatingSystemLifeCycleEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemLifeCycleEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemLifeCycleEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemLifeCycleEvent)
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
        assert self.operatingSystemLifeCycleEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemLifeCycleEvent.uuid == "restored-uuid"
        assert self.operatingSystemLifeCycleEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemLifeCycleEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemLifeCycleEvent.checksum
        assert self.operatingSystemLifeCycleEvent.restore_identity({}) == False
        assert self.operatingSystemLifeCycleEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemLifeCycleEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemLifeCycleEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemLifeCycleEvent.clone()
            assert clone.uuid != self.operatingSystemLifeCycleEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemLifeCycleEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemLifeCycleEvent = self.build_operatingSystemLifeCycleEvent(readOnly=True)
        assert lockedOperatingSystemLifeCycleEvent.unlock() == True
        assert lockedOperatingSystemLifeCycleEvent.instanceVersion == 2
        assert lockedOperatingSystemLifeCycleEvent.unlock() == False
        assert lockedOperatingSystemLifeCycleEvent.instanceVersion == 2
