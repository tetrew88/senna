"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentUpdated import *

class Test_systemComponentUpdated_u(unittest.TestCase):
    """
        testing class of the SystemComponentUpdated

            attribute:
                systemComponentUpdated: class to test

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

    def build_systemComponentUpdated(self, readOnly: bool = False):
        return SystemComponentUpdated(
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
            eventType="systemComponentUpdated",
            event="system component updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentUpdated",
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
            self.systemComponentUpdated = self.build_systemComponentUpdated()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentUpdated, SystemComponentUpdated)
        assert isinstance(self.systemComponentUpdated, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemComponentUpdated, SystemComponentEvent)
        assert isinstance(self.systemComponentUpdated, ClassLifeCycleEvent)
        assert isinstance(self.systemComponentUpdated, ClassEvent)
        assert isinstance(self.systemComponentUpdated, Event)
        assert isinstance(self.systemComponentUpdated, MainClass)
        assert isinstance(self.systemComponentUpdated, Exception)

        assert self.systemComponentUpdated.id == 1
        assert self.systemComponentUpdated.targetComponentName == "test component"
        assert self.systemComponentUpdated.targetComponentType == "graphicCard"
        assert self.systemComponentUpdated.targetSystemId == 7
        assert self.systemComponentUpdated.targetId == 42
        assert self.systemComponentUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentUpdated.targetClassName == "TestTarget"
        assert self.systemComponentUpdated.targetClassId == 10
        assert self.systemComponentUpdated.targetClassCode == 256
        assert self.systemComponentUpdated.eventType == "systemComponentUpdated"
        assert self.systemComponentUpdated.event == "system component updated"
        assert self.systemComponentUpdated.classType == "SystemComponentUpdated"
        assert self.systemComponentUpdated.className == "SystemComponentUpdated"
        assert self.systemComponentUpdated.isConform == True

    def test_creation(self):
        defaultSystemComponentUpdated = SystemComponentUpdated()
        assert defaultSystemComponentUpdated.id == 0
        assert defaultSystemComponentUpdated.readOnly == True
        assert defaultSystemComponentUpdated.targetComponentName == ""
        assert defaultSystemComponentUpdated.targetComponentType == ""
        assert defaultSystemComponentUpdated.targetSystemId == 0
        assert defaultSystemComponentUpdated.targetId == 0
        assert defaultSystemComponentUpdated.targetClassUuid == ""
        assert defaultSystemComponentUpdated.targetClassName == ""
        assert defaultSystemComponentUpdated.targetClassId == 0
        assert defaultSystemComponentUpdated.targetClassCode == 0
        assert defaultSystemComponentUpdated.eventType == "systemComponentLifeCycleEvent"
        assert defaultSystemComponentUpdated.event == "system component updated"
        assert defaultSystemComponentUpdated.eventCode == 0
        assert defaultSystemComponentUpdated.eventLevel == 0
        assert defaultSystemComponentUpdated.classType == "SystemComponentUpdated"
        assert defaultSystemComponentUpdated.className == "SystemComponentUpdated"
        assert defaultSystemComponentUpdated.isConform == True

        with self.assertRaises(SystemComponentUpdated):
            raise defaultSystemComponentUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemComponentUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemComponentUpdated
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentUpdated
        with self.assertRaises(Event):
            raise defaultSystemComponentUpdated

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
                SystemComponentUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentUpdated.to_dict()
        createdSystemComponentUpdated = SystemComponentUpdated.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentUpdated, SystemComponentUpdated)
        assert createdSystemComponentUpdated == self.systemComponentUpdated
        assert createdSystemComponentUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentUpdated = SystemComponentUpdated.__init_from_json__(self.systemComponentUpdated.to_json())
        assert isinstance(createdSystemComponentUpdated, SystemComponentUpdated)
        assert createdSystemComponentUpdated == self.systemComponentUpdated

        with self.assertRaises(TypeError):
            SystemComponentUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentUpdated = SystemComponentUpdated.__init_from_bytes__(self.systemComponentUpdated.to_bytes())
        assert isinstance(createdSystemComponentUpdated, SystemComponentUpdated)
        assert createdSystemComponentUpdated == self.systemComponentUpdated

        with self.assertRaises(TypeError):
            SystemComponentUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentUpdated, attributeName, newValue)
            assert getattr(self.systemComponentUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentUpdated, attributeName, badValue)
            assert getattr(self.systemComponentUpdated, attributeName) == newValue

            self.systemComponentUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentUpdated, attributeName, newValue)
            self.systemComponentUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentUpdated.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentUpdated, attributeName)
            setattr(self.systemComponentUpdated, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentUpdated, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentUpdated.check_attributes_conformity() == False
            assert self.systemComponentUpdated.isConform == False
            assert str(self.systemComponentUpdated) == NOT_CONFORM_TEXT

            setattr(self.systemComponentUpdated, f"_{attributeName}", value)
            assert getattr(self.systemComponentUpdated, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentUpdated.set_target_from_instance(source) == True
        assert self.systemComponentUpdated.targetId == 55
        assert self.systemComponentUpdated.targetClassUuid == source.uuid
        assert self.systemComponentUpdated.targetClassName == source.className
        assert self.systemComponentUpdated.targetClassId == 12
        assert self.systemComponentUpdated.targetClassCode == 0x120
        assert self.systemComponentUpdated.targetComponentName == source.componentName
        assert self.systemComponentUpdated.targetComponentType == source.componentType
        assert self.systemComponentUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentUpdated.set_target_from_instance(badSource) == False
        assert self.systemComponentUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentUpdated.set_target_from_instance(source) == False

        self.systemComponentUpdated.lock()
        assert self.systemComponentUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentUpdated.set_target_from_component(source) == True
        assert self.systemComponentUpdated.targetId == 55
        assert self.systemComponentUpdated.targetClassUuid == source.uuid
        assert self.systemComponentUpdated.targetClassName == source.className
        assert self.systemComponentUpdated.targetClassId == 12
        assert self.systemComponentUpdated.targetClassCode == 0x120
        assert self.systemComponentUpdated.targetComponentName == source.componentName
        assert self.systemComponentUpdated.targetComponentType == source.componentType
        assert self.systemComponentUpdated.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentUpdated.set_target_from_component(badSource) == False
        assert self.systemComponentUpdated.targetId == 55

        source._componentName = 123
        assert self.systemComponentUpdated.set_target_from_component(source) == False

        self.systemComponentUpdated.lock()
        assert self.systemComponentUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentUpdated.update({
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
        assert self.systemComponentUpdated.targetComponentName == "new component"
        assert self.systemComponentUpdated.targetComponentType == "soundCard"
        assert self.systemComponentUpdated.targetSystemId == 8
        assert self.systemComponentUpdated.targetId == 43
        assert self.systemComponentUpdated.targetClassUuid == "new-target-uuid"
        assert self.systemComponentUpdated.targetClassName == "NewTarget"
        assert self.systemComponentUpdated.targetClassId == 11
        assert self.systemComponentUpdated.targetClassCode == 257
        assert self.systemComponentUpdated.description == "updated"

        assert self.systemComponentUpdated.update({"unknownKey": 1}) == False
        assert self.systemComponentUpdated.update("not_a_dict") == False
        assert self.systemComponentUpdated.update({"readOnly": True}) == True
        assert self.systemComponentUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentUpdated.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentUpdated.checksum
        assert "checksum" not in self.systemComponentUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentUpdated(readOnly=False)
        assert target.from_dict(self.systemComponentUpdated.to_dict()) == True
        assert target == self.systemComponentUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentUpdated)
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
        assert self.systemComponentUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentUpdated.uuid == "restored-uuid"
        assert self.systemComponentUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentUpdated.checksum
        assert self.systemComponentUpdated.restore_identity({}) == False
        assert self.systemComponentUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentUpdated.clone()
            assert clone.uuid != self.systemComponentUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentUpdated = self.build_systemComponentUpdated(readOnly=True)
        assert lockedSystemComponentUpdated.unlock() == True
        assert lockedSystemComponentUpdated.instanceVersion == 2
        assert lockedSystemComponentUpdated.unlock() == False
        assert lockedSystemComponentUpdated.instanceVersion == 2
