"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemEvent import *

class Test_operatingSystemEvent_u(unittest.TestCase):
    """
        testing class of the OperatingSystemEvent

            attribute:
                operatingSystemEvent: class to test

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

    def build_operatingSystemEvent(self, readOnly: bool = False):
        return OperatingSystemEvent(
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
            eventType="operatingSystemEvent",
            event="operating system event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemEvent",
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
            self.operatingSystemEvent = self.build_operatingSystemEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemEvent, OperatingSystemEvent)
        assert isinstance(self.operatingSystemEvent, SystemComponentEvent)
        assert isinstance(self.operatingSystemEvent, ClassEvent)
        assert isinstance(self.operatingSystemEvent, Event)
        assert isinstance(self.operatingSystemEvent, MainClass)
        assert isinstance(self.operatingSystemEvent, Exception)

        assert self.operatingSystemEvent.id == 1
        assert self.operatingSystemEvent.targetOperatingSystemRelease == "11"
        assert self.operatingSystemEvent.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemEvent.targetComponentName == "test component"
        assert self.operatingSystemEvent.targetComponentType == "graphicCard"
        assert self.operatingSystemEvent.targetSystemId == 7
        assert self.operatingSystemEvent.targetId == 42
        assert self.operatingSystemEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemEvent.targetClassName == "TestTarget"
        assert self.operatingSystemEvent.targetClassId == 10
        assert self.operatingSystemEvent.targetClassCode == 256
        assert self.operatingSystemEvent.eventType == "operatingSystemEvent"
        assert self.operatingSystemEvent.event == "operating system event"
        assert self.operatingSystemEvent.classType == "OperatingSystemEvent"
        assert self.operatingSystemEvent.className == "OperatingSystemEvent"
        assert self.operatingSystemEvent.isConform == True

    def test_creation(self):
        defaultOperatingSystemEvent = OperatingSystemEvent()
        assert defaultOperatingSystemEvent.id == 0
        assert defaultOperatingSystemEvent.readOnly == True
        assert defaultOperatingSystemEvent.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemEvent.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemEvent.targetComponentName == ""
        assert defaultOperatingSystemEvent.targetComponentType == ""
        assert defaultOperatingSystemEvent.targetSystemId == 0
        assert defaultOperatingSystemEvent.targetId == 0
        assert defaultOperatingSystemEvent.targetClassUuid == ""
        assert defaultOperatingSystemEvent.targetClassName == ""
        assert defaultOperatingSystemEvent.targetClassId == 0
        assert defaultOperatingSystemEvent.targetClassCode == 0
        assert defaultOperatingSystemEvent.eventType == "operatingSystemEvent"
        assert defaultOperatingSystemEvent.event == "operating system event"
        assert defaultOperatingSystemEvent.eventCode == 0
        assert defaultOperatingSystemEvent.eventLevel == 0
        assert defaultOperatingSystemEvent.classType == "OperatingSystemEvent"
        assert defaultOperatingSystemEvent.className == "OperatingSystemEvent"
        assert defaultOperatingSystemEvent.isConform == True

        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemEvent
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemEvent
        with self.assertRaises(Event):
            raise defaultOperatingSystemEvent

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
                OperatingSystemEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemEvent.to_dict()
        createdOperatingSystemEvent = OperatingSystemEvent.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemEvent, OperatingSystemEvent)
        assert createdOperatingSystemEvent == self.operatingSystemEvent
        assert createdOperatingSystemEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemEvent = OperatingSystemEvent.__init_from_json__(self.operatingSystemEvent.to_json())
        assert isinstance(createdOperatingSystemEvent, OperatingSystemEvent)
        assert createdOperatingSystemEvent == self.operatingSystemEvent

        with self.assertRaises(TypeError):
            OperatingSystemEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemEvent = OperatingSystemEvent.__init_from_bytes__(self.operatingSystemEvent.to_bytes())
        assert isinstance(createdOperatingSystemEvent, OperatingSystemEvent)
        assert createdOperatingSystemEvent == self.operatingSystemEvent

        with self.assertRaises(TypeError):
            OperatingSystemEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemEvent, attributeName, newValue)
            assert getattr(self.operatingSystemEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemEvent, attributeName, badValue)
            assert getattr(self.operatingSystemEvent, attributeName) == newValue

            self.operatingSystemEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemEvent, attributeName, newValue)
            self.operatingSystemEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemEvent.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemEvent, attributeName)
            setattr(self.operatingSystemEvent, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemEvent, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemEvent.check_attributes_conformity() == False
            assert self.operatingSystemEvent.isConform == False
            assert str(self.operatingSystemEvent) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemEvent, f"_{attributeName}", value)
            assert getattr(self.operatingSystemEvent, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemEvent.set_target_from_instance(source) == True
        assert self.operatingSystemEvent.targetId == 55
        assert self.operatingSystemEvent.targetClassUuid == source.uuid
        assert self.operatingSystemEvent.targetClassName == source.className
        assert self.operatingSystemEvent.targetClassId == 12
        assert self.operatingSystemEvent.targetClassCode == 0x120
        assert self.operatingSystemEvent.targetComponentName == source.componentName
        assert self.operatingSystemEvent.targetComponentType == source.componentType
        assert self.operatingSystemEvent.targetSystemId == source.systemId
        assert self.operatingSystemEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemEvent.set_target_from_instance(badSource) == False
        assert self.operatingSystemEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemEvent.set_target_from_instance(source) == False

        self.operatingSystemEvent.lock()
        assert self.operatingSystemEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemEvent.set_target_from_component(source) == True
        assert self.operatingSystemEvent.targetId == 55
        assert self.operatingSystemEvent.targetClassUuid == source.uuid
        assert self.operatingSystemEvent.targetClassName == source.className
        assert self.operatingSystemEvent.targetClassId == 12
        assert self.operatingSystemEvent.targetClassCode == 0x120
        assert self.operatingSystemEvent.targetComponentName == source.componentName
        assert self.operatingSystemEvent.targetComponentType == source.componentType
        assert self.operatingSystemEvent.targetSystemId == source.systemId
        assert self.operatingSystemEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemEvent.set_target_from_component(badSource) == False
        assert self.operatingSystemEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemEvent.set_target_from_component(source) == False

        self.operatingSystemEvent.lock()
        assert self.operatingSystemEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemEvent.update({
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
        assert self.operatingSystemEvent.targetOperatingSystemRelease == "12"
        assert self.operatingSystemEvent.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemEvent.targetComponentName == "new component"
        assert self.operatingSystemEvent.targetComponentType == "soundCard"
        assert self.operatingSystemEvent.targetSystemId == 8
        assert self.operatingSystemEvent.targetId == 43
        assert self.operatingSystemEvent.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemEvent.targetClassName == "NewTarget"
        assert self.operatingSystemEvent.targetClassId == 11
        assert self.operatingSystemEvent.targetClassCode == 257
        assert self.operatingSystemEvent.description == "updated"

        assert self.operatingSystemEvent.update({"unknownKey": 1}) == False
        assert self.operatingSystemEvent.update("not_a_dict") == False
        assert self.operatingSystemEvent.update({"readOnly": True}) == True
        assert self.operatingSystemEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemEvent.to_dict()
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
        assert data["checksum"] == self.operatingSystemEvent.checksum
        assert "checksum" not in self.operatingSystemEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemEvent(readOnly=False)
        assert target.from_dict(self.operatingSystemEvent.to_dict()) == True
        assert target == self.operatingSystemEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemEvent)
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
        assert self.operatingSystemEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemEvent.uuid == "restored-uuid"
        assert self.operatingSystemEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemEvent.checksum
        assert self.operatingSystemEvent.restore_identity({}) == False
        assert self.operatingSystemEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemEvent.clone()
            assert clone.uuid != self.operatingSystemEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemEvent = self.build_operatingSystemEvent(readOnly=True)
        assert lockedOperatingSystemEvent.unlock() == True
        assert lockedOperatingSystemEvent.instanceVersion == 2
        assert lockedOperatingSystemEvent.unlock() == False
        assert lockedOperatingSystemEvent.instanceVersion == 2
