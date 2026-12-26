"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComparisonEvents.systemComparisonEvent import *

class Test_systemComparisonEvent_u(unittest.TestCase):
    """
        testing class of the SystemComparisonEvent

            attribute:
                systemComparisonEvent: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_system
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemComparisonEvent(self, readOnly: bool = False):
        return SystemComparisonEvent(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComparisonEvent",
            event="system comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComparisonEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComparisonEvent",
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
            self.systemComparisonEvent = self.build_systemComparisonEvent()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComparisonEvent, SystemComparisonEvent)
        assert isinstance(self.systemComparisonEvent, SystemEvent)
        assert isinstance(self.systemComparisonEvent, ClassComparisonEvent)
        assert isinstance(self.systemComparisonEvent, ClassEvent)
        assert isinstance(self.systemComparisonEvent, Event)
        assert isinstance(self.systemComparisonEvent, MainClass)
        assert isinstance(self.systemComparisonEvent, Exception)

        assert self.systemComparisonEvent.id == 1
        assert self.systemComparisonEvent.comparedId == 50
        assert self.systemComparisonEvent.comparedClassUuid == "test-compared-uuid"
        assert self.systemComparisonEvent.comparedClassName == "TestCompared"
        assert self.systemComparisonEvent.comparedClassId == 14
        assert self.systemComparisonEvent.comparedClassCode == 320
        assert self.systemComparisonEvent.targetSystemName == "office-computer"
        assert self.systemComparisonEvent.targetSystemMachine == "AMD64"
        assert self.systemComparisonEvent.targetSystemComponentCount == 4
        assert self.systemComparisonEvent.targetId == 42
        assert self.systemComparisonEvent.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComparisonEvent.targetClassName == "TestTarget"
        assert self.systemComparisonEvent.targetClassId == 10
        assert self.systemComparisonEvent.targetClassCode == 256
        assert self.systemComparisonEvent.eventType == "systemComparisonEvent"
        assert self.systemComparisonEvent.event == "system comparison event"
        assert self.systemComparisonEvent.classType == "SystemComparisonEvent"
        assert self.systemComparisonEvent.className == "SystemComparisonEvent"
        assert self.systemComparisonEvent.isConform == True

    def test_creation(self):
        defaultSystemComparisonEvent = SystemComparisonEvent()
        assert defaultSystemComparisonEvent.id == 0
        assert defaultSystemComparisonEvent.readOnly == True
        assert defaultSystemComparisonEvent.comparedId == 0
        assert defaultSystemComparisonEvent.comparedClassUuid == ""
        assert defaultSystemComparisonEvent.comparedClassName == ""
        assert defaultSystemComparisonEvent.comparedClassId == 0
        assert defaultSystemComparisonEvent.comparedClassCode == 0
        assert defaultSystemComparisonEvent.targetSystemName == ""
        assert defaultSystemComparisonEvent.targetSystemMachine == ""
        assert defaultSystemComparisonEvent.targetSystemComponentCount == 0
        assert defaultSystemComparisonEvent.targetId == 0
        assert defaultSystemComparisonEvent.targetClassUuid == ""
        assert defaultSystemComparisonEvent.targetClassName == ""
        assert defaultSystemComparisonEvent.targetClassId == 0
        assert defaultSystemComparisonEvent.targetClassCode == 0
        assert defaultSystemComparisonEvent.eventType == "systemComparisonEvent"
        assert defaultSystemComparisonEvent.event == "system comparison event"
        assert defaultSystemComparisonEvent.eventCode == 0
        assert defaultSystemComparisonEvent.eventLevel == 0
        assert defaultSystemComparisonEvent.classType == "SystemComparisonEvent"
        assert defaultSystemComparisonEvent.className == "SystemComparisonEvent"
        assert defaultSystemComparisonEvent.isConform == True

        with self.assertRaises(SystemComparisonEvent):
            raise defaultSystemComparisonEvent
        with self.assertRaises(SystemEvent):
            raise defaultSystemComparisonEvent
        with self.assertRaises(ClassComparisonEvent):
            raise defaultSystemComparisonEvent
        with self.assertRaises(ClassEvent):
            raise defaultSystemComparisonEvent
        with self.assertRaises(Event):
            raise defaultSystemComparisonEvent

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                SystemComparisonEvent(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComparisonEvent.to_dict()
        createdSystemComparisonEvent = SystemComparisonEvent.__init_from_dict__(validDict)
        assert isinstance(createdSystemComparisonEvent, SystemComparisonEvent)
        assert createdSystemComparisonEvent == self.systemComparisonEvent
        assert createdSystemComparisonEvent.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComparisonEvent.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComparisonEvent.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComparisonEvent = SystemComparisonEvent.__init_from_json__(self.systemComparisonEvent.to_json())
        assert isinstance(createdSystemComparisonEvent, SystemComparisonEvent)
        assert createdSystemComparisonEvent == self.systemComparisonEvent

        with self.assertRaises(TypeError):
            SystemComparisonEvent.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComparisonEvent.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComparisonEvent = SystemComparisonEvent.__init_from_bytes__(self.systemComparisonEvent.to_bytes())
        assert isinstance(createdSystemComparisonEvent, SystemComparisonEvent)
        assert createdSystemComparisonEvent == self.systemComparisonEvent

        with self.assertRaises(TypeError):
            SystemComparisonEvent.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComparisonEvent.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComparisonEvent, attributeName, newValue)
            assert getattr(self.systemComparisonEvent, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComparisonEvent, attributeName, badValue)
            assert getattr(self.systemComparisonEvent, attributeName) == newValue

            self.systemComparisonEvent.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComparisonEvent, attributeName, newValue)
            self.systemComparisonEvent.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComparisonEvent.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComparisonEvent, attributeName)
            setattr(self.systemComparisonEvent, f"_{attributeName}", badValue)
            assert getattr(self.systemComparisonEvent, f"check_{attributeName}_conformity")() == False
            assert self.systemComparisonEvent.check_attributes_conformity() == False
            assert self.systemComparisonEvent.isConform == False
            assert str(self.systemComparisonEvent) == NOT_CONFORM_TEXT

            setattr(self.systemComparisonEvent, f"_{attributeName}", value)
            assert getattr(self.systemComparisonEvent, f"check_{attributeName}_conformity")() == True
            assert self.systemComparisonEvent.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComparisonEvent.set_target_from_instance(source) == True
        assert self.systemComparisonEvent.targetId == 55
        assert self.systemComparisonEvent.targetClassUuid == source.uuid
        assert self.systemComparisonEvent.targetClassName == source.className
        assert self.systemComparisonEvent.targetClassId == 12
        assert self.systemComparisonEvent.targetClassCode == 0x120
        assert self.systemComparisonEvent.targetSystemName == source.systemName
        assert self.systemComparisonEvent.targetSystemMachine == source.systemMachine
        assert self.systemComparisonEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemComparisonEvent.set_target_from_instance(badSource) == False
        assert self.systemComparisonEvent.targetId == 55

        source._systemName = 123
        assert self.systemComparisonEvent.set_target_from_instance(source) == False

        self.systemComparisonEvent.lock()
        assert self.systemComparisonEvent.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemComparisonEvent.set_target_from_system(source) == True
        assert self.systemComparisonEvent.targetId == 55
        assert self.systemComparisonEvent.targetClassUuid == source.uuid
        assert self.systemComparisonEvent.targetClassName == source.className
        assert self.systemComparisonEvent.targetClassId == 12
        assert self.systemComparisonEvent.targetClassCode == 0x120
        assert self.systemComparisonEvent.targetSystemName == source.systemName
        assert self.systemComparisonEvent.targetSystemMachine == source.systemMachine
        assert self.systemComparisonEvent.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemComparisonEvent.set_target_from_system(badSource) == False
        assert self.systemComparisonEvent.targetId == 55

        source._systemName = 123
        assert self.systemComparisonEvent.set_target_from_system(source) == False

        self.systemComparisonEvent.lock()
        assert self.systemComparisonEvent.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComparisonEvent.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
            "targetSystemName": "new-computer",
            "targetSystemMachine": "arm64",
            "targetSystemComponentCount": 5,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.systemComparisonEvent.comparedId == 51
        assert self.systemComparisonEvent.comparedClassUuid == "new-compared-uuid"
        assert self.systemComparisonEvent.comparedClassName == "NewCompared"
        assert self.systemComparisonEvent.comparedClassId == 15
        assert self.systemComparisonEvent.comparedClassCode == 321
        assert self.systemComparisonEvent.targetSystemName == "new-computer"
        assert self.systemComparisonEvent.targetSystemMachine == "arm64"
        assert self.systemComparisonEvent.targetSystemComponentCount == 5
        assert self.systemComparisonEvent.targetId == 43
        assert self.systemComparisonEvent.targetClassUuid == "new-target-uuid"
        assert self.systemComparisonEvent.targetClassName == "NewTarget"
        assert self.systemComparisonEvent.targetClassId == 11
        assert self.systemComparisonEvent.targetClassCode == 257
        assert self.systemComparisonEvent.description == "updated"

        assert self.systemComparisonEvent.update({"unknownKey": 1}) == False
        assert self.systemComparisonEvent.update("not_a_dict") == False
        assert self.systemComparisonEvent.update({"readOnly": True}) == True
        assert self.systemComparisonEvent.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComparisonEvent.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComparisonEvent.checksum
        assert "checksum" not in self.systemComparisonEvent.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComparisonEvent(readOnly=False)
        assert target.from_dict(self.systemComparisonEvent.to_dict()) == True
        assert target == self.systemComparisonEvent

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComparisonEvent.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComparisonEvent.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComparisonEvent)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
        assert "targetSystemName: office-computer" in text
        assert "targetSystemMachine: AMD64" in text
        assert "targetSystemComponentCount: 4" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.systemComparisonEvent.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComparisonEvent.uuid == "restored-uuid"
        assert self.systemComparisonEvent.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComparisonEvent.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComparisonEvent.checksum
        assert self.systemComparisonEvent.restore_identity({}) == False
        assert self.systemComparisonEvent.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComparisonEvent.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComparisonEvent.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComparisonEvent.clone()
            assert clone.uuid != self.systemComparisonEvent.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComparisonEvent.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComparisonEvent = self.build_systemComparisonEvent(readOnly=True)
        assert lockedSystemComparisonEvent.unlock() == True
        assert lockedSystemComparisonEvent.instanceVersion == 2
        assert lockedSystemComparisonEvent.unlock() == False
        assert lockedSystemComparisonEvent.instanceVersion == 2
