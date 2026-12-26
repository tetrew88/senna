"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemAccessEvent import *

class Test_operatingSystemAccessEvent_u(unittest.TestCase):
    """
        testing class of the OperatingSystemAccessEvent

            attribute:
                operatingSystemAccessEvent: class to test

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

    def build_operatingSystemAccessEvent(self, readOnly: bool = False):
        return OperatingSystemAccessEvent(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="operatingSystemAccessEvent",
            event="operating system access event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemAccessEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemAccessEvent",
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
            self.operatingSystemAccessEvent = self.build_operatingSystemAccessEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemAccessEvent, OperatingSystemAccessEvent)
        assert isinstance(self.operatingSystemAccessEvent, OperatingSystemEvent)
        assert isinstance(self.operatingSystemAccessEvent, SystemComponentAccessEvent)
        assert isinstance(self.operatingSystemAccessEvent, SystemComponentEvent)
        assert isinstance(self.operatingSystemAccessEvent, ClassAccessEvent)
        assert isinstance(self.operatingSystemAccessEvent, ClassEvent)
        assert isinstance(self.operatingSystemAccessEvent, Event)
        assert isinstance(self.operatingSystemAccessEvent, MainClass)
        assert isinstance(self.operatingSystemAccessEvent, Exception)

        assert self.operatingSystemAccessEvent.id == 1
        assert self.operatingSystemAccessEvent.accessorName == "test user"
        assert self.operatingSystemAccessEvent.accessType == "read"
        assert self.operatingSystemAccessEvent.targetOperatingSystemRelease == "11"
        assert self.operatingSystemAccessEvent.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemAccessEvent.targetComponentName == "test component"
        assert self.operatingSystemAccessEvent.targetComponentType == "graphicCard"
        assert self.operatingSystemAccessEvent.targetSystemId == 7
        assert self.operatingSystemAccessEvent.targetId == 42
        assert self.operatingSystemAccessEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemAccessEvent.targetClassName == "TestTarget"
        assert self.operatingSystemAccessEvent.targetClassId == 10
        assert self.operatingSystemAccessEvent.targetClassCode == 256
        assert self.operatingSystemAccessEvent.eventType == "operatingSystemAccessEvent"
        assert self.operatingSystemAccessEvent.event == "operating system access event"
        assert self.operatingSystemAccessEvent.classType == "OperatingSystemAccessEvent"
        assert self.operatingSystemAccessEvent.className == "OperatingSystemAccessEvent"
        assert self.operatingSystemAccessEvent.isConform == True

    def test_creation(self):
        defaultOperatingSystemAccessEvent = OperatingSystemAccessEvent()
        assert defaultOperatingSystemAccessEvent.id == 0
        assert defaultOperatingSystemAccessEvent.readOnly == True
        assert defaultOperatingSystemAccessEvent.accessorName == ""
        assert defaultOperatingSystemAccessEvent.accessType == "read"
        assert defaultOperatingSystemAccessEvent.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemAccessEvent.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemAccessEvent.targetComponentName == ""
        assert defaultOperatingSystemAccessEvent.targetComponentType == ""
        assert defaultOperatingSystemAccessEvent.targetSystemId == 0
        assert defaultOperatingSystemAccessEvent.targetId == 0
        assert defaultOperatingSystemAccessEvent.targetClassUuid == ""
        assert defaultOperatingSystemAccessEvent.targetClassName == ""
        assert defaultOperatingSystemAccessEvent.targetClassId == 0
        assert defaultOperatingSystemAccessEvent.targetClassCode == 0
        assert defaultOperatingSystemAccessEvent.eventType == "operatingSystemAccessEvent"
        assert defaultOperatingSystemAccessEvent.event == "operating system access event"
        assert defaultOperatingSystemAccessEvent.eventCode == 0
        assert defaultOperatingSystemAccessEvent.eventLevel == 0
        assert defaultOperatingSystemAccessEvent.classType == "OperatingSystemAccessEvent"
        assert defaultOperatingSystemAccessEvent.className == "OperatingSystemAccessEvent"
        assert defaultOperatingSystemAccessEvent.isConform == True

        with self.assertRaises(OperatingSystemAccessEvent):
            raise defaultOperatingSystemAccessEvent
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemAccessEvent
        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultOperatingSystemAccessEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemAccessEvent
        with self.assertRaises(ClassAccessEvent):
            raise defaultOperatingSystemAccessEvent
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemAccessEvent
        with self.assertRaises(Event):
            raise defaultOperatingSystemAccessEvent

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                OperatingSystemAccessEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemAccessEvent.to_dict()
        createdOperatingSystemAccessEvent = OperatingSystemAccessEvent.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemAccessEvent, OperatingSystemAccessEvent)
        assert createdOperatingSystemAccessEvent == self.operatingSystemAccessEvent
        assert createdOperatingSystemAccessEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemAccessEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemAccessEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemAccessEvent = OperatingSystemAccessEvent.__init_from_json__(self.operatingSystemAccessEvent.to_json())
        assert isinstance(createdOperatingSystemAccessEvent, OperatingSystemAccessEvent)
        assert createdOperatingSystemAccessEvent == self.operatingSystemAccessEvent

        with self.assertRaises(TypeError):
            OperatingSystemAccessEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemAccessEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemAccessEvent = OperatingSystemAccessEvent.__init_from_bytes__(self.operatingSystemAccessEvent.to_bytes())
        assert isinstance(createdOperatingSystemAccessEvent, OperatingSystemAccessEvent)
        assert createdOperatingSystemAccessEvent == self.operatingSystemAccessEvent

        with self.assertRaises(TypeError):
            OperatingSystemAccessEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemAccessEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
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
            setattr(self.operatingSystemAccessEvent, attributeName, newValue)
            assert getattr(self.operatingSystemAccessEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemAccessEvent, attributeName, badValue)
            assert getattr(self.operatingSystemAccessEvent, attributeName) == newValue

            self.operatingSystemAccessEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemAccessEvent, attributeName, newValue)
            self.operatingSystemAccessEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemAccessEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
            value = getattr(self.operatingSystemAccessEvent, attributeName)
            setattr(self.operatingSystemAccessEvent, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemAccessEvent, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemAccessEvent.check_attributes_conformity() == False
            assert self.operatingSystemAccessEvent.isConform == False
            assert str(self.operatingSystemAccessEvent) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemAccessEvent, f"_{attributeName}", value)
            assert getattr(self.operatingSystemAccessEvent, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemAccessEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemAccessEvent.set_target_from_instance(source) == True
        assert self.operatingSystemAccessEvent.targetId == 55
        assert self.operatingSystemAccessEvent.targetClassUuid == source.uuid
        assert self.operatingSystemAccessEvent.targetClassName == source.className
        assert self.operatingSystemAccessEvent.targetClassId == 12
        assert self.operatingSystemAccessEvent.targetClassCode == 0x120
        assert self.operatingSystemAccessEvent.targetComponentName == source.componentName
        assert self.operatingSystemAccessEvent.targetComponentType == source.componentType
        assert self.operatingSystemAccessEvent.targetSystemId == source.systemId
        assert self.operatingSystemAccessEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemAccessEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemAccessEvent.set_target_from_instance(badSource) == False
        assert self.operatingSystemAccessEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemAccessEvent.set_target_from_instance(source) == False

        self.operatingSystemAccessEvent.lock()
        assert self.operatingSystemAccessEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemAccessEvent.set_target_from_component(source) == True
        assert self.operatingSystemAccessEvent.targetId == 55
        assert self.operatingSystemAccessEvent.targetClassUuid == source.uuid
        assert self.operatingSystemAccessEvent.targetClassName == source.className
        assert self.operatingSystemAccessEvent.targetClassId == 12
        assert self.operatingSystemAccessEvent.targetClassCode == 0x120
        assert self.operatingSystemAccessEvent.targetComponentName == source.componentName
        assert self.operatingSystemAccessEvent.targetComponentType == source.componentType
        assert self.operatingSystemAccessEvent.targetSystemId == source.systemId
        assert self.operatingSystemAccessEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemAccessEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemAccessEvent.set_target_from_component(badSource) == False
        assert self.operatingSystemAccessEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemAccessEvent.set_target_from_component(source) == False

        self.operatingSystemAccessEvent.lock()
        assert self.operatingSystemAccessEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemAccessEvent.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.operatingSystemAccessEvent.accessorName == "new user"
        assert self.operatingSystemAccessEvent.accessType == "write"
        assert self.operatingSystemAccessEvent.targetOperatingSystemRelease == "12"
        assert self.operatingSystemAccessEvent.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemAccessEvent.targetComponentName == "new component"
        assert self.operatingSystemAccessEvent.targetComponentType == "soundCard"
        assert self.operatingSystemAccessEvent.targetSystemId == 8
        assert self.operatingSystemAccessEvent.targetId == 43
        assert self.operatingSystemAccessEvent.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemAccessEvent.targetClassName == "NewTarget"
        assert self.operatingSystemAccessEvent.targetClassId == 11
        assert self.operatingSystemAccessEvent.targetClassCode == 257
        assert self.operatingSystemAccessEvent.description == "updated"

        assert self.operatingSystemAccessEvent.update({"unknownKey": 1}) == False
        assert self.operatingSystemAccessEvent.update("not_a_dict") == False
        assert self.operatingSystemAccessEvent.update({"readOnly": True}) == True
        assert self.operatingSystemAccessEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemAccessEvent.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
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
        assert data["checksum"] == self.operatingSystemAccessEvent.checksum
        assert "checksum" not in self.operatingSystemAccessEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemAccessEvent(readOnly=False)
        assert target.from_dict(self.operatingSystemAccessEvent.to_dict()) == True
        assert target == self.operatingSystemAccessEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemAccessEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemAccessEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemAccessEvent)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.operatingSystemAccessEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemAccessEvent.uuid == "restored-uuid"
        assert self.operatingSystemAccessEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemAccessEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemAccessEvent.checksum
        assert self.operatingSystemAccessEvent.restore_identity({}) == False
        assert self.operatingSystemAccessEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemAccessEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemAccessEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemAccessEvent.clone()
            assert clone.uuid != self.operatingSystemAccessEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemAccessEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemAccessEvent = self.build_operatingSystemAccessEvent(readOnly=True)
        assert lockedOperatingSystemAccessEvent.unlock() == True
        assert lockedOperatingSystemAccessEvent.instanceVersion == 2
        assert lockedOperatingSystemAccessEvent.unlock() == False
        assert lockedOperatingSystemAccessEvent.instanceVersion == 2
