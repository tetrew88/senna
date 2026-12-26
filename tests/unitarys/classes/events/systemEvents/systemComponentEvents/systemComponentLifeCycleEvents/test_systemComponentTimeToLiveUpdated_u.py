"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentTimeToLiveUpdated import *

class Test_systemComponentTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the SystemComponentTimeToLiveUpdated

            attribute:
                systemComponentTimeToLiveUpdated: class to test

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

    def build_systemComponentTimeToLiveUpdated(self, readOnly: bool = False):
        return SystemComponentTimeToLiveUpdated(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentTimeToLiveUpdated",
            event="system component time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTimeToLiveUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTimeToLiveUpdated",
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
            self.systemComponentTimeToLiveUpdated = self.build_systemComponentTimeToLiveUpdated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentTimeToLiveUpdated, SystemComponentTimeToLiveUpdated)
        assert isinstance(self.systemComponentTimeToLiveUpdated, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemComponentTimeToLiveUpdated, SystemComponentEvent)
        assert isinstance(self.systemComponentTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.systemComponentTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.systemComponentTimeToLiveUpdated, Event)
        assert isinstance(self.systemComponentTimeToLiveUpdated, MainClass)
        assert isinstance(self.systemComponentTimeToLiveUpdated, Exception)

        assert self.systemComponentTimeToLiveUpdated.id == 1
        assert self.systemComponentTimeToLiveUpdated.oldTimeToLive == 10
        assert self.systemComponentTimeToLiveUpdated.newTimeToLive == 30
        assert self.systemComponentTimeToLiveUpdated.targetComponentName == "test component"
        assert self.systemComponentTimeToLiveUpdated.targetComponentType == "graphicCard"
        assert self.systemComponentTimeToLiveUpdated.targetSystemId == 7
        assert self.systemComponentTimeToLiveUpdated.targetId == 42
        assert self.systemComponentTimeToLiveUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentTimeToLiveUpdated.targetClassName == "TestTarget"
        assert self.systemComponentTimeToLiveUpdated.targetClassId == 10
        assert self.systemComponentTimeToLiveUpdated.targetClassCode == 256
        assert self.systemComponentTimeToLiveUpdated.eventType == "systemComponentTimeToLiveUpdated"
        assert self.systemComponentTimeToLiveUpdated.event == "system component time to live updated"
        assert self.systemComponentTimeToLiveUpdated.classType == "SystemComponentTimeToLiveUpdated"
        assert self.systemComponentTimeToLiveUpdated.className == "SystemComponentTimeToLiveUpdated"
        assert self.systemComponentTimeToLiveUpdated.isConform == True

    def test_creation(self):
        defaultSystemComponentTimeToLiveUpdated = SystemComponentTimeToLiveUpdated()
        assert defaultSystemComponentTimeToLiveUpdated.id == 0
        assert defaultSystemComponentTimeToLiveUpdated.readOnly == True
        assert defaultSystemComponentTimeToLiveUpdated.oldTimeToLive == 0
        assert defaultSystemComponentTimeToLiveUpdated.newTimeToLive == 0
        assert defaultSystemComponentTimeToLiveUpdated.targetComponentName == ""
        assert defaultSystemComponentTimeToLiveUpdated.targetComponentType == ""
        assert defaultSystemComponentTimeToLiveUpdated.targetSystemId == 0
        assert defaultSystemComponentTimeToLiveUpdated.targetId == 0
        assert defaultSystemComponentTimeToLiveUpdated.targetClassUuid == ""
        assert defaultSystemComponentTimeToLiveUpdated.targetClassName == ""
        assert defaultSystemComponentTimeToLiveUpdated.targetClassId == 0
        assert defaultSystemComponentTimeToLiveUpdated.targetClassCode == 0
        assert defaultSystemComponentTimeToLiveUpdated.eventType == "systemComponentLifeCycleEvent"
        assert defaultSystemComponentTimeToLiveUpdated.event == "system component time to live updated"
        assert defaultSystemComponentTimeToLiveUpdated.eventCode == 0
        assert defaultSystemComponentTimeToLiveUpdated.eventLevel == 0
        assert defaultSystemComponentTimeToLiveUpdated.classType == "SystemComponentTimeToLiveUpdated"
        assert defaultSystemComponentTimeToLiveUpdated.className == "SystemComponentTimeToLiveUpdated"
        assert defaultSystemComponentTimeToLiveUpdated.isConform == True

        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise defaultSystemComponentTimeToLiveUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemComponentTimeToLiveUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentTimeToLiveUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemComponentTimeToLiveUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentTimeToLiveUpdated
        with self.assertRaises(Event):
            raise defaultSystemComponentTimeToLiveUpdated

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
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
                SystemComponentTimeToLiveUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentTimeToLiveUpdated.to_dict()
        createdSystemComponentTimeToLiveUpdated = SystemComponentTimeToLiveUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentTimeToLiveUpdated, SystemComponentTimeToLiveUpdated)
        assert createdSystemComponentTimeToLiveUpdated == self.systemComponentTimeToLiveUpdated
        assert createdSystemComponentTimeToLiveUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentTimeToLiveUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentTimeToLiveUpdated = SystemComponentTimeToLiveUpdated.__init_from_json__(self.systemComponentTimeToLiveUpdated.to_json())
        assert isinstance(createdSystemComponentTimeToLiveUpdated, SystemComponentTimeToLiveUpdated)
        assert createdSystemComponentTimeToLiveUpdated == self.systemComponentTimeToLiveUpdated

        with self.assertRaises(TypeError):
            SystemComponentTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentTimeToLiveUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentTimeToLiveUpdated = SystemComponentTimeToLiveUpdated.__init_from_bytes__(self.systemComponentTimeToLiveUpdated.to_bytes())
        assert isinstance(createdSystemComponentTimeToLiveUpdated, SystemComponentTimeToLiveUpdated)
        assert createdSystemComponentTimeToLiveUpdated == self.systemComponentTimeToLiveUpdated

        with self.assertRaises(TypeError):
            SystemComponentTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentTimeToLiveUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("oldTimeToLive", 20, "bad_int"),
            ("newTimeToLive", 40, "bad_int"),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentTimeToLiveUpdated, attributeName, newValue)
            assert getattr(self.systemComponentTimeToLiveUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentTimeToLiveUpdated, attributeName, badValue)
            assert getattr(self.systemComponentTimeToLiveUpdated, attributeName) == newValue

            self.systemComponentTimeToLiveUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentTimeToLiveUpdated, attributeName, newValue)
            self.systemComponentTimeToLiveUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentTimeToLiveUpdated.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentTimeToLiveUpdated, attributeName)
            setattr(self.systemComponentTimeToLiveUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentTimeToLiveUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.systemComponentTimeToLiveUpdated.isConform == False
            assert str(self.systemComponentTimeToLiveUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemComponentTimeToLiveUpdated, f"_{attributeName}", value)
            assert getattr(self.systemComponentTimeToLiveUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentTimeToLiveUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentTimeToLiveUpdated.set_target_from_instance(source) == True
        assert self.systemComponentTimeToLiveUpdated.targetId == 55
        assert self.systemComponentTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.systemComponentTimeToLiveUpdated.targetClassName == source.className
        assert self.systemComponentTimeToLiveUpdated.targetClassId == 12
        assert self.systemComponentTimeToLiveUpdated.targetClassCode == 0x120
        assert self.systemComponentTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.systemComponentTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.systemComponentTimeToLiveUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTimeToLiveUpdated.set_target_from_instance(badSource) == False
        assert self.systemComponentTimeToLiveUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentTimeToLiveUpdated.set_target_from_instance(source) == False

        self.systemComponentTimeToLiveUpdated.lock()
        assert self.systemComponentTimeToLiveUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentTimeToLiveUpdated.set_target_from_component(source) == True
        assert self.systemComponentTimeToLiveUpdated.targetId == 55
        assert self.systemComponentTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.systemComponentTimeToLiveUpdated.targetClassName == source.className
        assert self.systemComponentTimeToLiveUpdated.targetClassId == 12
        assert self.systemComponentTimeToLiveUpdated.targetClassCode == 0x120
        assert self.systemComponentTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.systemComponentTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.systemComponentTimeToLiveUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTimeToLiveUpdated.set_target_from_component(badSource) == False
        assert self.systemComponentTimeToLiveUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentTimeToLiveUpdated.set_target_from_component(source) == False

        self.systemComponentTimeToLiveUpdated.lock()
        assert self.systemComponentTimeToLiveUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentTimeToLiveUpdated.update({
            "oldTimeToLive": 20,
            "newTimeToLive": 40,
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
        assert self.systemComponentTimeToLiveUpdated.oldTimeToLive == 20
        assert self.systemComponentTimeToLiveUpdated.newTimeToLive == 40
        assert self.systemComponentTimeToLiveUpdated.targetComponentName == "new component"
        assert self.systemComponentTimeToLiveUpdated.targetComponentType == "soundCard"
        assert self.systemComponentTimeToLiveUpdated.targetSystemId == 8
        assert self.systemComponentTimeToLiveUpdated.targetId == 43
        assert self.systemComponentTimeToLiveUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemComponentTimeToLiveUpdated.targetClassName == "NewTarget"
        assert self.systemComponentTimeToLiveUpdated.targetClassId == 11
        assert self.systemComponentTimeToLiveUpdated.targetClassCode == 257
        assert self.systemComponentTimeToLiveUpdated.description == "updated"

        assert self.systemComponentTimeToLiveUpdated.update({"unknownKey": 1}) == False
        assert self.systemComponentTimeToLiveUpdated.update("not_a_dict") == False
        assert self.systemComponentTimeToLiveUpdated.update({"readOnly": True}) == True
        assert self.systemComponentTimeToLiveUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentTimeToLiveUpdated.to_dict()
        assert data["oldTimeToLive"] == 10
        assert data["newTimeToLive"] == 30
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentTimeToLiveUpdated.checksum
        assert "checksum" not in self.systemComponentTimeToLiveUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentTimeToLiveUpdated(readOnly=False)
        assert target.from_dict(self.systemComponentTimeToLiveUpdated.to_dict()) == True
        assert target == self.systemComponentTimeToLiveUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentTimeToLiveUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentTimeToLiveUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentTimeToLiveUpdated)
        assert "oldTimeToLive: 10" in text
        assert "newTimeToLive: 30" in text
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
        assert self.systemComponentTimeToLiveUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentTimeToLiveUpdated.uuid == "restored-uuid"
        assert self.systemComponentTimeToLiveUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentTimeToLiveUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentTimeToLiveUpdated.checksum
        assert self.systemComponentTimeToLiveUpdated.restore_identity({}) == False
        assert self.systemComponentTimeToLiveUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentTimeToLiveUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentTimeToLiveUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentTimeToLiveUpdated.clone()
            assert clone.uuid != self.systemComponentTimeToLiveUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentTimeToLiveUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentTimeToLiveUpdated = self.build_systemComponentTimeToLiveUpdated(readOnly=True)
        assert lockedSystemComponentTimeToLiveUpdated.unlock() == True
        assert lockedSystemComponentTimeToLiveUpdated.instanceVersion == 2
        assert lockedSystemComponentTimeToLiveUpdated.unlock() == False
        assert lockedSystemComponentTimeToLiveUpdated.instanceVersion == 2
