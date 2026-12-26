"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentExpired import *

class Test_systemComponentExpired_u(unittest.TestCase):
    """
        testing class of the SystemComponentExpired

            attribute:
                systemComponentExpired: class to test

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

    def build_systemComponentExpired(self, readOnly: bool = False):
        return SystemComponentExpired(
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
            eventType="systemComponentExpired",
            event="system component expired",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentExpired",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentExpired",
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
            self.systemComponentExpired = self.build_systemComponentExpired()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentExpired, SystemComponentExpired)
        assert isinstance(self.systemComponentExpired, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemComponentExpired, SystemComponentEvent)
        assert isinstance(self.systemComponentExpired, ClassLifeCycleEvent)
        assert isinstance(self.systemComponentExpired, ClassEvent)
        assert isinstance(self.systemComponentExpired, Event)
        assert isinstance(self.systemComponentExpired, MainClass)
        assert isinstance(self.systemComponentExpired, Exception)

        assert self.systemComponentExpired.id == 1
        assert self.systemComponentExpired.targetComponentName == "test component"
        assert self.systemComponentExpired.targetComponentType == "graphicCard"
        assert self.systemComponentExpired.targetSystemId == 7
        assert self.systemComponentExpired.targetId == 42
        assert self.systemComponentExpired.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentExpired.targetClassName == "TestTarget"
        assert self.systemComponentExpired.targetClassId == 10
        assert self.systemComponentExpired.targetClassCode == 256
        assert self.systemComponentExpired.eventType == "systemComponentExpired"
        assert self.systemComponentExpired.event == "system component expired"
        assert self.systemComponentExpired.classType == "SystemComponentExpired"
        assert self.systemComponentExpired.className == "SystemComponentExpired"
        assert self.systemComponentExpired.isConform == True

    def test_creation(self):
        defaultSystemComponentExpired = SystemComponentExpired()
        assert defaultSystemComponentExpired.id == 0
        assert defaultSystemComponentExpired.readOnly == True
        assert defaultSystemComponentExpired.targetComponentName == ""
        assert defaultSystemComponentExpired.targetComponentType == ""
        assert defaultSystemComponentExpired.targetSystemId == 0
        assert defaultSystemComponentExpired.targetId == 0
        assert defaultSystemComponentExpired.targetClassUuid == ""
        assert defaultSystemComponentExpired.targetClassName == ""
        assert defaultSystemComponentExpired.targetClassId == 0
        assert defaultSystemComponentExpired.targetClassCode == 0
        assert defaultSystemComponentExpired.eventType == "systemComponentLifeCycleEvent"
        assert defaultSystemComponentExpired.event == "system component expired"
        assert defaultSystemComponentExpired.eventCode == 0
        assert defaultSystemComponentExpired.eventLevel == 0
        assert defaultSystemComponentExpired.classType == "SystemComponentExpired"
        assert defaultSystemComponentExpired.className == "SystemComponentExpired"
        assert defaultSystemComponentExpired.isConform == True

        with self.assertRaises(SystemComponentExpired):
            raise defaultSystemComponentExpired
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemComponentExpired
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentExpired
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemComponentExpired
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentExpired
        with self.assertRaises(Event):
            raise defaultSystemComponentExpired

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
                SystemComponentExpired(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentExpired.to_dict()
        createdSystemComponentExpired = SystemComponentExpired.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentExpired, SystemComponentExpired)
        assert createdSystemComponentExpired == self.systemComponentExpired
        assert createdSystemComponentExpired.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentExpired.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentExpired.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentExpired = SystemComponentExpired.__init_from_json__(self.systemComponentExpired.to_json())
        assert isinstance(createdSystemComponentExpired, SystemComponentExpired)
        assert createdSystemComponentExpired == self.systemComponentExpired

        with self.assertRaises(TypeError):
            SystemComponentExpired.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentExpired.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentExpired = SystemComponentExpired.__init_from_bytes__(self.systemComponentExpired.to_bytes())
        assert isinstance(createdSystemComponentExpired, SystemComponentExpired)
        assert createdSystemComponentExpired == self.systemComponentExpired

        with self.assertRaises(TypeError):
            SystemComponentExpired.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentExpired.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentExpired, attributeName, newValue)
            assert getattr(self.systemComponentExpired, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentExpired, attributeName, badValue)
            assert getattr(self.systemComponentExpired, attributeName) == newValue

            self.systemComponentExpired.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentExpired, attributeName, newValue)
            self.systemComponentExpired.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentExpired.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentExpired, attributeName)
            setattr(self.systemComponentExpired, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentExpired, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentExpired.check_attributes_conformity() == False
            assert self.systemComponentExpired.isConform == False
            assert str(self.systemComponentExpired) == NOT_CONFORM_TEXT

            setattr(self.systemComponentExpired, f"_{attributeName}", value)
            assert getattr(self.systemComponentExpired, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentExpired.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentExpired.set_target_from_instance(source) == True
        assert self.systemComponentExpired.targetId == 55
        assert self.systemComponentExpired.targetClassUuid == source.uuid
        assert self.systemComponentExpired.targetClassName == source.className
        assert self.systemComponentExpired.targetClassId == 12
        assert self.systemComponentExpired.targetClassCode == 0x120
        assert self.systemComponentExpired.targetComponentName == source.componentName
        assert self.systemComponentExpired.targetComponentType == source.componentType
        assert self.systemComponentExpired.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentExpired.set_target_from_instance(badSource) == False
        assert self.systemComponentExpired.targetId == 55

        source._componentName = 123
        assert self.systemComponentExpired.set_target_from_instance(source) == False

        self.systemComponentExpired.lock()
        assert self.systemComponentExpired.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentExpired.set_target_from_component(source) == True
        assert self.systemComponentExpired.targetId == 55
        assert self.systemComponentExpired.targetClassUuid == source.uuid
        assert self.systemComponentExpired.targetClassName == source.className
        assert self.systemComponentExpired.targetClassId == 12
        assert self.systemComponentExpired.targetClassCode == 0x120
        assert self.systemComponentExpired.targetComponentName == source.componentName
        assert self.systemComponentExpired.targetComponentType == source.componentType
        assert self.systemComponentExpired.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentExpired.set_target_from_component(badSource) == False
        assert self.systemComponentExpired.targetId == 55

        source._componentName = 123
        assert self.systemComponentExpired.set_target_from_component(source) == False

        self.systemComponentExpired.lock()
        assert self.systemComponentExpired.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentExpired.update({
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
        assert self.systemComponentExpired.targetComponentName == "new component"
        assert self.systemComponentExpired.targetComponentType == "soundCard"
        assert self.systemComponentExpired.targetSystemId == 8
        assert self.systemComponentExpired.targetId == 43
        assert self.systemComponentExpired.targetClassUuid == "new-target-uuid"
        assert self.systemComponentExpired.targetClassName == "NewTarget"
        assert self.systemComponentExpired.targetClassId == 11
        assert self.systemComponentExpired.targetClassCode == 257
        assert self.systemComponentExpired.description == "updated"

        assert self.systemComponentExpired.update({"unknownKey": 1}) == False
        assert self.systemComponentExpired.update("not_a_dict") == False
        assert self.systemComponentExpired.update({"readOnly": True}) == True
        assert self.systemComponentExpired.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentExpired.to_dict()
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentExpired.checksum
        assert "checksum" not in self.systemComponentExpired.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentExpired(readOnly=False)
        assert target.from_dict(self.systemComponentExpired.to_dict()) == True
        assert target == self.systemComponentExpired

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentExpired.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentExpired.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentExpired)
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
        assert self.systemComponentExpired.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentExpired.uuid == "restored-uuid"
        assert self.systemComponentExpired.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentExpired.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentExpired.checksum
        assert self.systemComponentExpired.restore_identity({}) == False
        assert self.systemComponentExpired.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentExpired.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentExpired.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentExpired.clone()
            assert clone.uuid != self.systemComponentExpired.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentExpired.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentExpired = self.build_systemComponentExpired(readOnly=True)
        assert lockedSystemComponentExpired.unlock() == True
        assert lockedSystemComponentExpired.instanceVersion == 2
        assert lockedSystemComponentExpired.unlock() == False
        assert lockedSystemComponentExpired.instanceVersion == 2
