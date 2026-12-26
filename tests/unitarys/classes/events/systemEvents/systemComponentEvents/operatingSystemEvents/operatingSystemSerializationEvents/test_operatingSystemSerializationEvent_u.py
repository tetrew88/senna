"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemSerializationEvents.operatingSystemSerializationEvent import *

class Test_operatingSystemSerializationEvent_u(unittest.TestCase):
    """
        testing class of the OperatingSystemSerializationEvent

            attribute:
                operatingSystemSerializationEvent: class to test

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

    def build_operatingSystemSerializationEvent(self, readOnly: bool = False):
        return OperatingSystemSerializationEvent(
            id=1,
            serializationFormat="json",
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
            eventType="operatingSystemSerializationEvent",
            event="operating system serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemSerializationEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemSerializationEvent",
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
            self.operatingSystemSerializationEvent = self.build_operatingSystemSerializationEvent()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemSerializationEvent, OperatingSystemSerializationEvent)
        assert isinstance(self.operatingSystemSerializationEvent, OperatingSystemEvent)
        assert isinstance(self.operatingSystemSerializationEvent, SystemComponentSerializationEvent)
        assert isinstance(self.operatingSystemSerializationEvent, SystemComponentEvent)
        assert isinstance(self.operatingSystemSerializationEvent, ClassSerializationEvent)
        assert isinstance(self.operatingSystemSerializationEvent, ClassEvent)
        assert isinstance(self.operatingSystemSerializationEvent, Event)
        assert isinstance(self.operatingSystemSerializationEvent, MainClass)
        assert isinstance(self.operatingSystemSerializationEvent, Exception)

        assert self.operatingSystemSerializationEvent.id == 1
        assert self.operatingSystemSerializationEvent.serializationFormat == "json"
        assert self.operatingSystemSerializationEvent.targetOperatingSystemRelease == "11"
        assert self.operatingSystemSerializationEvent.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemSerializationEvent.targetComponentName == "test component"
        assert self.operatingSystemSerializationEvent.targetComponentType == "graphicCard"
        assert self.operatingSystemSerializationEvent.targetSystemId == 7
        assert self.operatingSystemSerializationEvent.targetId == 42
        assert self.operatingSystemSerializationEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemSerializationEvent.targetClassName == "TestTarget"
        assert self.operatingSystemSerializationEvent.targetClassId == 10
        assert self.operatingSystemSerializationEvent.targetClassCode == 256
        assert self.operatingSystemSerializationEvent.eventType == "operatingSystemSerializationEvent"
        assert self.operatingSystemSerializationEvent.event == "operating system serialization event"
        assert self.operatingSystemSerializationEvent.classType == "OperatingSystemSerializationEvent"
        assert self.operatingSystemSerializationEvent.className == "OperatingSystemSerializationEvent"
        assert self.operatingSystemSerializationEvent.isConform == True

    def test_creation(self):
        defaultOperatingSystemSerializationEvent = OperatingSystemSerializationEvent()
        assert defaultOperatingSystemSerializationEvent.id == 0
        assert defaultOperatingSystemSerializationEvent.readOnly == True
        assert defaultOperatingSystemSerializationEvent.serializationFormat == "json"
        assert defaultOperatingSystemSerializationEvent.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemSerializationEvent.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemSerializationEvent.targetComponentName == ""
        assert defaultOperatingSystemSerializationEvent.targetComponentType == ""
        assert defaultOperatingSystemSerializationEvent.targetSystemId == 0
        assert defaultOperatingSystemSerializationEvent.targetId == 0
        assert defaultOperatingSystemSerializationEvent.targetClassUuid == ""
        assert defaultOperatingSystemSerializationEvent.targetClassName == ""
        assert defaultOperatingSystemSerializationEvent.targetClassId == 0
        assert defaultOperatingSystemSerializationEvent.targetClassCode == 0
        assert defaultOperatingSystemSerializationEvent.eventType == "operatingSystemSerializationEvent"
        assert defaultOperatingSystemSerializationEvent.event == "operating system serialization event"
        assert defaultOperatingSystemSerializationEvent.eventCode == 0
        assert defaultOperatingSystemSerializationEvent.eventLevel == 0
        assert defaultOperatingSystemSerializationEvent.classType == "OperatingSystemSerializationEvent"
        assert defaultOperatingSystemSerializationEvent.className == "OperatingSystemSerializationEvent"
        assert defaultOperatingSystemSerializationEvent.isConform == True

        with self.assertRaises(OperatingSystemSerializationEvent):
            raise defaultOperatingSystemSerializationEvent
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemSerializationEvent
        with self.assertRaises(SystemComponentSerializationEvent):
            raise defaultOperatingSystemSerializationEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemSerializationEvent
        with self.assertRaises(ClassSerializationEvent):
            raise defaultOperatingSystemSerializationEvent
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemSerializationEvent
        with self.assertRaises(Event):
            raise defaultOperatingSystemSerializationEvent

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                OperatingSystemSerializationEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemSerializationEvent.to_dict()
        createdOperatingSystemSerializationEvent = OperatingSystemSerializationEvent.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemSerializationEvent, OperatingSystemSerializationEvent)
        assert createdOperatingSystemSerializationEvent == self.operatingSystemSerializationEvent
        assert createdOperatingSystemSerializationEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemSerializationEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSerializationEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemSerializationEvent = OperatingSystemSerializationEvent.__init_from_json__(self.operatingSystemSerializationEvent.to_json())
        assert isinstance(createdOperatingSystemSerializationEvent, OperatingSystemSerializationEvent)
        assert createdOperatingSystemSerializationEvent == self.operatingSystemSerializationEvent

        with self.assertRaises(TypeError):
            OperatingSystemSerializationEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSerializationEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemSerializationEvent = OperatingSystemSerializationEvent.__init_from_bytes__(self.operatingSystemSerializationEvent.to_bytes())
        assert isinstance(createdOperatingSystemSerializationEvent, OperatingSystemSerializationEvent)
        assert createdOperatingSystemSerializationEvent == self.operatingSystemSerializationEvent

        with self.assertRaises(TypeError):
            OperatingSystemSerializationEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSerializationEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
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
            setattr(self.operatingSystemSerializationEvent, attributeName, newValue)
            assert getattr(self.operatingSystemSerializationEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemSerializationEvent, attributeName, badValue)
            assert getattr(self.operatingSystemSerializationEvent, attributeName) == newValue

            self.operatingSystemSerializationEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemSerializationEvent, attributeName, newValue)
            self.operatingSystemSerializationEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemSerializationEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
            value = getattr(self.operatingSystemSerializationEvent, attributeName)
            setattr(self.operatingSystemSerializationEvent, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemSerializationEvent, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemSerializationEvent.check_attributes_conformity() == False
            assert self.operatingSystemSerializationEvent.isConform == False
            assert str(self.operatingSystemSerializationEvent) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemSerializationEvent, f"_{attributeName}", value)
            assert getattr(self.operatingSystemSerializationEvent, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemSerializationEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemSerializationEvent.set_target_from_instance(source) == True
        assert self.operatingSystemSerializationEvent.targetId == 55
        assert self.operatingSystemSerializationEvent.targetClassUuid == source.uuid
        assert self.operatingSystemSerializationEvent.targetClassName == source.className
        assert self.operatingSystemSerializationEvent.targetClassId == 12
        assert self.operatingSystemSerializationEvent.targetClassCode == 0x120
        assert self.operatingSystemSerializationEvent.targetComponentName == source.componentName
        assert self.operatingSystemSerializationEvent.targetComponentType == source.componentType
        assert self.operatingSystemSerializationEvent.targetSystemId == source.systemId
        assert self.operatingSystemSerializationEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSerializationEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemSerializationEvent.set_target_from_instance(badSource) == False
        assert self.operatingSystemSerializationEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemSerializationEvent.set_target_from_instance(source) == False

        self.operatingSystemSerializationEvent.lock()
        assert self.operatingSystemSerializationEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemSerializationEvent.set_target_from_component(source) == True
        assert self.operatingSystemSerializationEvent.targetId == 55
        assert self.operatingSystemSerializationEvent.targetClassUuid == source.uuid
        assert self.operatingSystemSerializationEvent.targetClassName == source.className
        assert self.operatingSystemSerializationEvent.targetClassId == 12
        assert self.operatingSystemSerializationEvent.targetClassCode == 0x120
        assert self.operatingSystemSerializationEvent.targetComponentName == source.componentName
        assert self.operatingSystemSerializationEvent.targetComponentType == source.componentType
        assert self.operatingSystemSerializationEvent.targetSystemId == source.systemId
        assert self.operatingSystemSerializationEvent.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSerializationEvent.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemSerializationEvent.set_target_from_component(badSource) == False
        assert self.operatingSystemSerializationEvent.targetId == 55

        source._componentName = 123
        assert self.operatingSystemSerializationEvent.set_target_from_component(source) == False

        self.operatingSystemSerializationEvent.lock()
        assert self.operatingSystemSerializationEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemSerializationEvent.update({
            "serializationFormat": "bytes",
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
        assert self.operatingSystemSerializationEvent.serializationFormat == "bytes"
        assert self.operatingSystemSerializationEvent.targetOperatingSystemRelease == "12"
        assert self.operatingSystemSerializationEvent.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemSerializationEvent.targetComponentName == "new component"
        assert self.operatingSystemSerializationEvent.targetComponentType == "soundCard"
        assert self.operatingSystemSerializationEvent.targetSystemId == 8
        assert self.operatingSystemSerializationEvent.targetId == 43
        assert self.operatingSystemSerializationEvent.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemSerializationEvent.targetClassName == "NewTarget"
        assert self.operatingSystemSerializationEvent.targetClassId == 11
        assert self.operatingSystemSerializationEvent.targetClassCode == 257
        assert self.operatingSystemSerializationEvent.description == "updated"

        assert self.operatingSystemSerializationEvent.update({"unknownKey": 1}) == False
        assert self.operatingSystemSerializationEvent.update("not_a_dict") == False
        assert self.operatingSystemSerializationEvent.update({"readOnly": True}) == True
        assert self.operatingSystemSerializationEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemSerializationEvent.to_dict()
        assert data["serializationFormat"] == "json"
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
        assert data["checksum"] == self.operatingSystemSerializationEvent.checksum
        assert "checksum" not in self.operatingSystemSerializationEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemSerializationEvent(readOnly=False)
        assert target.from_dict(self.operatingSystemSerializationEvent.to_dict()) == True
        assert target == self.operatingSystemSerializationEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemSerializationEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemSerializationEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemSerializationEvent)
        assert "serializationFormat: json" in text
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
        assert self.operatingSystemSerializationEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemSerializationEvent.uuid == "restored-uuid"
        assert self.operatingSystemSerializationEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemSerializationEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemSerializationEvent.checksum
        assert self.operatingSystemSerializationEvent.restore_identity({}) == False
        assert self.operatingSystemSerializationEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemSerializationEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemSerializationEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemSerializationEvent.clone()
            assert clone.uuid != self.operatingSystemSerializationEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemSerializationEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemSerializationEvent = self.build_operatingSystemSerializationEvent(readOnly=True)
        assert lockedOperatingSystemSerializationEvent.unlock() == True
        assert lockedOperatingSystemSerializationEvent.instanceVersion == 2
        assert lockedOperatingSystemSerializationEvent.unlock() == False
        assert lockedOperatingSystemSerializationEvent.instanceVersion == 2
