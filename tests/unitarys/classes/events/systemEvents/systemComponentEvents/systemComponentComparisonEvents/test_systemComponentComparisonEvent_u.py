"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentComparisonEvent import *

class Test_systemComponentComparisonEvent_u(unittest.TestCase):
    """
        testing class of the SystemComponentComparisonEvent

            attribute:
                systemComponentComparisonEvent: class to test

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

    def build_systemComponentComparisonEvent(self, readOnly: bool = False):
        return SystemComponentComparisonEvent(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentComparisonEvent",
            event="system component comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentComparisonEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentComparisonEvent",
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
            self.systemComponentComparisonEvent = self.build_systemComponentComparisonEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentComparisonEvent, SystemComponentComparisonEvent)
        assert isinstance(self.systemComponentComparisonEvent, SystemComponentEvent)
        assert isinstance(self.systemComponentComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.systemComponentComparisonEvent, ClassEvent)
        assert isinstance(self.systemComponentComparisonEvent, Event)
        assert isinstance(self.systemComponentComparisonEvent, MainClass)
        assert isinstance(self.systemComponentComparisonEvent, Exception)

        assert self.systemComponentComparisonEvent.id == 1
        assert self.systemComponentComparisonEvent.comparedId == 50
        assert self.systemComponentComparisonEvent.comparedClassUuid == "test-compared-uuid"
        assert self.systemComponentComparisonEvent.comparedClassName == "TestCompared"
        assert self.systemComponentComparisonEvent.comparedClassId == 14
        assert self.systemComponentComparisonEvent.comparedClassCode == 320
        assert self.systemComponentComparisonEvent.targetComponentName == "test component"
        assert self.systemComponentComparisonEvent.targetComponentType == "graphicCard"
        assert self.systemComponentComparisonEvent.targetSystemId == 7
        assert self.systemComponentComparisonEvent.targetId == 42
        assert self.systemComponentComparisonEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentComparisonEvent.targetClassName == "TestTarget"
        assert self.systemComponentComparisonEvent.targetClassId == 10
        assert self.systemComponentComparisonEvent.targetClassCode == 256
        assert self.systemComponentComparisonEvent.eventType == "systemComponentComparisonEvent"
        assert self.systemComponentComparisonEvent.event == "system component comparison event"
        assert self.systemComponentComparisonEvent.classType == "SystemComponentComparisonEvent"
        assert self.systemComponentComparisonEvent.className == "SystemComponentComparisonEvent"
        assert self.systemComponentComparisonEvent.isConform == True

    def test_creation(self):
        defaultSystemComponentComparisonEvent = SystemComponentComparisonEvent()
        assert defaultSystemComponentComparisonEvent.id == 0
        assert defaultSystemComponentComparisonEvent.readOnly == True
        assert defaultSystemComponentComparisonEvent.comparedId == 0
        assert defaultSystemComponentComparisonEvent.comparedClassUuid == ""
        assert defaultSystemComponentComparisonEvent.comparedClassName == ""
        assert defaultSystemComponentComparisonEvent.comparedClassId == 0
        assert defaultSystemComponentComparisonEvent.comparedClassCode == 0
        assert defaultSystemComponentComparisonEvent.targetComponentName == ""
        assert defaultSystemComponentComparisonEvent.targetComponentType == ""
        assert defaultSystemComponentComparisonEvent.targetSystemId == 0
        assert defaultSystemComponentComparisonEvent.targetId == 0
        assert defaultSystemComponentComparisonEvent.targetClassUuid == ""
        assert defaultSystemComponentComparisonEvent.targetClassName == ""
        assert defaultSystemComponentComparisonEvent.targetClassId == 0
        assert defaultSystemComponentComparisonEvent.targetClassCode == 0
        assert defaultSystemComponentComparisonEvent.eventType == "systemComponentComparisonEvent"
        assert defaultSystemComponentComparisonEvent.event == "system component comparison event"
        assert defaultSystemComponentComparisonEvent.eventCode == 0
        assert defaultSystemComponentComparisonEvent.eventLevel == 0
        assert defaultSystemComponentComparisonEvent.classType == "SystemComponentComparisonEvent"
        assert defaultSystemComponentComparisonEvent.className == "SystemComponentComparisonEvent"
        assert defaultSystemComponentComparisonEvent.isConform == True

        with self.assertRaises(SystemComponentComparisonEvent):
            raise defaultSystemComponentComparisonEvent
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentComparisonEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultSystemComponentComparisonEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentComparisonEvent
        with self.assertRaises(Event):
            raise defaultSystemComponentComparisonEvent

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
                SystemComponentComparisonEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentComparisonEvent.to_dict()
        createdSystemComponentComparisonEvent = SystemComponentComparisonEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentComparisonEvent, SystemComponentComparisonEvent)
        assert createdSystemComponentComparisonEvent == self.systemComponentComparisonEvent
        assert createdSystemComponentComparisonEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentComparisonEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentComparisonEvent = SystemComponentComparisonEvent.__init_from_json__(self.systemComponentComparisonEvent.to_json())
        assert isinstance(createdSystemComponentComparisonEvent, SystemComponentComparisonEvent)
        assert createdSystemComponentComparisonEvent == self.systemComponentComparisonEvent

        with self.assertRaises(TypeError):
            SystemComponentComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentComparisonEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentComparisonEvent = SystemComponentComparisonEvent.__init_from_bytes__(self.systemComponentComparisonEvent.to_bytes())
        assert isinstance(createdSystemComponentComparisonEvent, SystemComponentComparisonEvent)
        assert createdSystemComponentComparisonEvent == self.systemComponentComparisonEvent

        with self.assertRaises(TypeError):
            SystemComponentComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentComparisonEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentComparisonEvent, attributeName, newValue)
            assert getattr(self.systemComponentComparisonEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentComparisonEvent, attributeName, badValue)
            assert getattr(self.systemComponentComparisonEvent, attributeName) == newValue

            self.systemComponentComparisonEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentComparisonEvent, attributeName, newValue)
            self.systemComponentComparisonEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentComparisonEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentComparisonEvent, attributeName)
            setattr(self.systemComponentComparisonEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentComparisonEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentComparisonEvent.check_attributes_conformity() == False
            assert self.systemComponentComparisonEvent.isConform == False
            assert str(self.systemComponentComparisonEvent) == NOT_CONFORM_TEXT

            setattr(self.systemComponentComparisonEvent, f"_{attributeName}", value)
            assert getattr(self.systemComponentComparisonEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentComparisonEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentComparisonEvent.set_target_from_instance(source) == True
        assert self.systemComponentComparisonEvent.targetId == 55
        assert self.systemComponentComparisonEvent.targetClassUuid == source.uuid
        assert self.systemComponentComparisonEvent.targetClassName == source.className
        assert self.systemComponentComparisonEvent.targetClassId == 12
        assert self.systemComponentComparisonEvent.targetClassCode == 0x120
        assert self.systemComponentComparisonEvent.targetComponentName == source.componentName
        assert self.systemComponentComparisonEvent.targetComponentType == source.componentType
        assert self.systemComponentComparisonEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentComparisonEvent.set_target_from_instance(badSource) == False
        assert self.systemComponentComparisonEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentComparisonEvent.set_target_from_instance(source) == False

        self.systemComponentComparisonEvent.lock()
        assert self.systemComponentComparisonEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentComparisonEvent.set_target_from_component(source) == True
        assert self.systemComponentComparisonEvent.targetId == 55
        assert self.systemComponentComparisonEvent.targetClassUuid == source.uuid
        assert self.systemComponentComparisonEvent.targetClassName == source.className
        assert self.systemComponentComparisonEvent.targetClassId == 12
        assert self.systemComponentComparisonEvent.targetClassCode == 0x120
        assert self.systemComponentComparisonEvent.targetComponentName == source.componentName
        assert self.systemComponentComparisonEvent.targetComponentType == source.componentType
        assert self.systemComponentComparisonEvent.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentComparisonEvent.set_target_from_component(badSource) == False
        assert self.systemComponentComparisonEvent.targetId == 55

        source._componentName = 123
        assert self.systemComponentComparisonEvent.set_target_from_component(source) == False

        self.systemComponentComparisonEvent.lock()
        assert self.systemComponentComparisonEvent.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentComparisonEvent.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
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
        assert self.systemComponentComparisonEvent.comparedId == 51
        assert self.systemComponentComparisonEvent.comparedClassUuid == "new-compared-uuid"
        assert self.systemComponentComparisonEvent.comparedClassName == "NewCompared"
        assert self.systemComponentComparisonEvent.comparedClassId == 15
        assert self.systemComponentComparisonEvent.comparedClassCode == 321
        assert self.systemComponentComparisonEvent.targetComponentName == "new component"
        assert self.systemComponentComparisonEvent.targetComponentType == "soundCard"
        assert self.systemComponentComparisonEvent.targetSystemId == 8
        assert self.systemComponentComparisonEvent.targetId == 43
        assert self.systemComponentComparisonEvent.targetClassUuid == "new-target-uuid"
        assert self.systemComponentComparisonEvent.targetClassName == "NewTarget"
        assert self.systemComponentComparisonEvent.targetClassId == 11
        assert self.systemComponentComparisonEvent.targetClassCode == 257
        assert self.systemComponentComparisonEvent.description == "updated"

        assert self.systemComponentComparisonEvent.update({"unknownKey": 1}) == False
        assert self.systemComponentComparisonEvent.update("not_a_dict") == False
        assert self.systemComponentComparisonEvent.update({"readOnly": True}) == True
        assert self.systemComponentComparisonEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentComparisonEvent.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentComparisonEvent.checksum
        assert "checksum" not in self.systemComponentComparisonEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentComparisonEvent(readOnly=False)
        assert target.from_dict(self.systemComponentComparisonEvent.to_dict()) == True
        assert target == self.systemComponentComparisonEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentComparisonEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentComparisonEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentComparisonEvent)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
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
        assert self.systemComponentComparisonEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentComparisonEvent.uuid == "restored-uuid"
        assert self.systemComponentComparisonEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentComparisonEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentComparisonEvent.checksum
        assert self.systemComponentComparisonEvent.restore_identity({}) == False
        assert self.systemComponentComparisonEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentComparisonEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentComparisonEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentComparisonEvent.clone()
            assert clone.uuid != self.systemComponentComparisonEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentComparisonEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentComparisonEvent = self.build_systemComponentComparisonEvent(readOnly=True)
        assert lockedSystemComponentComparisonEvent.unlock() == True
        assert lockedSystemComponentComparisonEvent.instanceVersion == 2
        assert lockedSystemComponentComparisonEvent.unlock() == False
        assert lockedSystemComponentComparisonEvent.instanceVersion == 2
