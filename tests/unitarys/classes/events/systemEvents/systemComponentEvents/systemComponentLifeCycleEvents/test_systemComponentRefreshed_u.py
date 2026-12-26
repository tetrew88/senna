"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentRefreshed import *

class Test_systemComponentRefreshed_u(unittest.TestCase):
    """
        testing class of the SystemComponentRefreshed

            attribute:
                systemComponentRefreshed: class to test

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

    def build_systemComponentRefreshed(self, readOnly: bool = False):
        return SystemComponentRefreshed(
            id=1,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentRefreshed",
            event="system component refreshed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentRefreshed",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentRefreshed",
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
            self.systemComponentRefreshed = self.build_systemComponentRefreshed()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentRefreshed, SystemComponentRefreshed)
        assert isinstance(self.systemComponentRefreshed, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemComponentRefreshed, SystemComponentEvent)
        assert isinstance(self.systemComponentRefreshed, ClassLifeCycleEvent)
        assert isinstance(self.systemComponentRefreshed, ClassEvent)
        assert isinstance(self.systemComponentRefreshed, Event)
        assert isinstance(self.systemComponentRefreshed, MainClass)
        assert isinstance(self.systemComponentRefreshed, Exception)

        assert self.systemComponentRefreshed.id == 1
        assert self.systemComponentRefreshed.targetComponentName == "test component"
        assert self.systemComponentRefreshed.targetComponentType == "graphicCard"
        assert self.systemComponentRefreshed.targetSystemId == 7
        assert self.systemComponentRefreshed.targetId == 42
        assert self.systemComponentRefreshed.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentRefreshed.targetClassName == "TestTarget"
        assert self.systemComponentRefreshed.targetClassId == 10
        assert self.systemComponentRefreshed.targetClassCode == 256
        assert self.systemComponentRefreshed.eventType == "systemComponentRefreshed"
        assert self.systemComponentRefreshed.event == "system component refreshed"
        assert self.systemComponentRefreshed.classType == "SystemComponentRefreshed"
        assert self.systemComponentRefreshed.className == "SystemComponentRefreshed"
        assert self.systemComponentRefreshed.isConform == True

    def test_creation(self):
        defaultSystemComponentRefreshed = SystemComponentRefreshed()
        assert defaultSystemComponentRefreshed.id == 0
        assert defaultSystemComponentRefreshed.readOnly == True
        assert defaultSystemComponentRefreshed.targetComponentName == ""
        assert defaultSystemComponentRefreshed.targetComponentType == ""
        assert defaultSystemComponentRefreshed.targetSystemId == 0
        assert defaultSystemComponentRefreshed.targetId == 0
        assert defaultSystemComponentRefreshed.targetClassUuid == ""
        assert defaultSystemComponentRefreshed.targetClassName == ""
        assert defaultSystemComponentRefreshed.targetClassId == 0
        assert defaultSystemComponentRefreshed.targetClassCode == 0
        assert defaultSystemComponentRefreshed.eventType == "systemComponentLifeCycleEvent"
        assert defaultSystemComponentRefreshed.event == "system component refreshed"
        assert defaultSystemComponentRefreshed.eventCode == 0
        assert defaultSystemComponentRefreshed.eventLevel == 0
        assert defaultSystemComponentRefreshed.classType == "SystemComponentRefreshed"
        assert defaultSystemComponentRefreshed.className == "SystemComponentRefreshed"
        assert defaultSystemComponentRefreshed.isConform == True

        with self.assertRaises(SystemComponentRefreshed):
            raise defaultSystemComponentRefreshed
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemComponentRefreshed
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentRefreshed
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemComponentRefreshed
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentRefreshed
        with self.assertRaises(Event):
            raise defaultSystemComponentRefreshed

        for attributeName, badValue in [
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
                SystemComponentRefreshed(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentRefreshed.to_dict()
        createdSystemComponentRefreshed = SystemComponentRefreshed.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentRefreshed, SystemComponentRefreshed)
        assert createdSystemComponentRefreshed == self.systemComponentRefreshed
        assert createdSystemComponentRefreshed.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentRefreshed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentRefreshed.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentRefreshed = SystemComponentRefreshed.__init_from_json__(self.systemComponentRefreshed.to_json())
        assert isinstance(createdSystemComponentRefreshed, SystemComponentRefreshed)
        assert createdSystemComponentRefreshed == self.systemComponentRefreshed

        with self.assertRaises(TypeError):
            SystemComponentRefreshed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentRefreshed.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentRefreshed = SystemComponentRefreshed.__init_from_bytes__(self.systemComponentRefreshed.to_bytes())
        assert isinstance(createdSystemComponentRefreshed, SystemComponentRefreshed)
        assert createdSystemComponentRefreshed == self.systemComponentRefreshed

        with self.assertRaises(TypeError):
            SystemComponentRefreshed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentRefreshed.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentRefreshed, attributeName, newValue)
            assert getattr(self.systemComponentRefreshed, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentRefreshed, attributeName, badValue)
            assert getattr(self.systemComponentRefreshed, attributeName) == newValue

            self.systemComponentRefreshed.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentRefreshed, attributeName, newValue)
            self.systemComponentRefreshed.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentRefreshed.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentRefreshed, attributeName)
            setattr(self.systemComponentRefreshed, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentRefreshed, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentRefreshed.check_attributes_conformity() == False
            assert self.systemComponentRefreshed.isConform == False
            assert str(self.systemComponentRefreshed) == NOT_CONFORM_TEXT

            setattr(self.systemComponentRefreshed, f"_{attributeName}", value)
            assert getattr(self.systemComponentRefreshed, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentRefreshed.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentRefreshed.set_target_from_instance(source) == True
        assert self.systemComponentRefreshed.targetId == 55
        assert self.systemComponentRefreshed.targetClassUuid == source.uuid
        assert self.systemComponentRefreshed.targetClassName == source.className
        assert self.systemComponentRefreshed.targetClassId == 12
        assert self.systemComponentRefreshed.targetClassCode == 0x120
        assert self.systemComponentRefreshed.targetComponentName == source.componentName
        assert self.systemComponentRefreshed.targetComponentType == source.componentType
        assert self.systemComponentRefreshed.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentRefreshed.set_target_from_instance(badSource) == False
        assert self.systemComponentRefreshed.targetId == 55

        source._componentName = 123
        assert self.systemComponentRefreshed.set_target_from_instance(source) == False

        self.systemComponentRefreshed.lock()
        assert self.systemComponentRefreshed.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentRefreshed.set_target_from_component(source) == True
        assert self.systemComponentRefreshed.targetId == 55
        assert self.systemComponentRefreshed.targetClassUuid == source.uuid
        assert self.systemComponentRefreshed.targetClassName == source.className
        assert self.systemComponentRefreshed.targetClassId == 12
        assert self.systemComponentRefreshed.targetClassCode == 0x120
        assert self.systemComponentRefreshed.targetComponentName == source.componentName
        assert self.systemComponentRefreshed.targetComponentType == source.componentType
        assert self.systemComponentRefreshed.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentRefreshed.set_target_from_component(badSource) == False
        assert self.systemComponentRefreshed.targetId == 55

        source._componentName = 123
        assert self.systemComponentRefreshed.set_target_from_component(source) == False

        self.systemComponentRefreshed.lock()
        assert self.systemComponentRefreshed.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentRefreshed.update({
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
        assert self.systemComponentRefreshed.targetComponentName == "new component"
        assert self.systemComponentRefreshed.targetComponentType == "soundCard"
        assert self.systemComponentRefreshed.targetSystemId == 8
        assert self.systemComponentRefreshed.targetId == 43
        assert self.systemComponentRefreshed.targetClassUuid == "new-target-uuid"
        assert self.systemComponentRefreshed.targetClassName == "NewTarget"
        assert self.systemComponentRefreshed.targetClassId == 11
        assert self.systemComponentRefreshed.targetClassCode == 257
        assert self.systemComponentRefreshed.description == "updated"

        assert self.systemComponentRefreshed.update({"unknownKey": 1}) == False
        assert self.systemComponentRefreshed.update("not_a_dict") == False
        assert self.systemComponentRefreshed.update({"readOnly": True}) == True
        assert self.systemComponentRefreshed.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentRefreshed.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentRefreshed.checksum
        assert "checksum" not in self.systemComponentRefreshed.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentRefreshed(readOnly=False)
        assert target.from_dict(self.systemComponentRefreshed.to_dict()) == True
        assert target == self.systemComponentRefreshed

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentRefreshed.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentRefreshed.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentRefreshed)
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
        assert self.systemComponentRefreshed.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentRefreshed.uuid == "restored-uuid"
        assert self.systemComponentRefreshed.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentRefreshed.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentRefreshed.checksum
        assert self.systemComponentRefreshed.restore_identity({}) == False
        assert self.systemComponentRefreshed.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentRefreshed.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentRefreshed.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentRefreshed.clone()
            assert clone.uuid != self.systemComponentRefreshed.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentRefreshed.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentRefreshed = self.build_systemComponentRefreshed(readOnly=True)
        assert lockedSystemComponentRefreshed.unlock() == True
        assert lockedSystemComponentRefreshed.instanceVersion == 2
        assert lockedSystemComponentRefreshed.unlock() == False
        assert lockedSystemComponentRefreshed.instanceVersion == 2
