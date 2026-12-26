"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentCloned import *

class Test_systemComponentCloned_u(unittest.TestCase):
    """
        testing class of the SystemComponentCloned

            attribute:
                systemComponentCloned: class to test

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
                set_clone_from_instance
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemComponentCloned(self, readOnly: bool = False):
        return SystemComponentCloned(
            id=1,
            cloneId=60,
            cloneUuid="test-clone-uuid",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentCloned",
            event="system component cloned",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentCloned",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentCloned",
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
            self.systemComponentCloned = self.build_systemComponentCloned()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentCloned, SystemComponentCloned)
        assert isinstance(self.systemComponentCloned, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemComponentCloned, SystemComponentEvent)
        assert isinstance(self.systemComponentCloned, ClassLifeCycleEvent)
        assert isinstance(self.systemComponentCloned, ClassEvent)
        assert isinstance(self.systemComponentCloned, Event)
        assert isinstance(self.systemComponentCloned, MainClass)
        assert isinstance(self.systemComponentCloned, Exception)

        assert self.systemComponentCloned.id == 1
        assert self.systemComponentCloned.cloneId == 60
        assert self.systemComponentCloned.cloneUuid == "test-clone-uuid"
        assert self.systemComponentCloned.targetComponentName == "test component"
        assert self.systemComponentCloned.targetComponentType == "graphicCard"
        assert self.systemComponentCloned.targetSystemId == 7
        assert self.systemComponentCloned.targetId == 42
        assert self.systemComponentCloned.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentCloned.targetClassName == "TestTarget"
        assert self.systemComponentCloned.targetClassId == 10
        assert self.systemComponentCloned.targetClassCode == 256
        assert self.systemComponentCloned.eventType == "systemComponentCloned"
        assert self.systemComponentCloned.event == "system component cloned"
        assert self.systemComponentCloned.classType == "SystemComponentCloned"
        assert self.systemComponentCloned.className == "SystemComponentCloned"
        assert self.systemComponentCloned.isConform == True

    def test_creation(self):
        defaultSystemComponentCloned = SystemComponentCloned()
        assert defaultSystemComponentCloned.id == 0
        assert defaultSystemComponentCloned.readOnly == True
        assert defaultSystemComponentCloned.cloneId == 0
        assert defaultSystemComponentCloned.cloneUuid == ""
        assert defaultSystemComponentCloned.targetComponentName == ""
        assert defaultSystemComponentCloned.targetComponentType == ""
        assert defaultSystemComponentCloned.targetSystemId == 0
        assert defaultSystemComponentCloned.targetId == 0
        assert defaultSystemComponentCloned.targetClassUuid == ""
        assert defaultSystemComponentCloned.targetClassName == ""
        assert defaultSystemComponentCloned.targetClassId == 0
        assert defaultSystemComponentCloned.targetClassCode == 0
        assert defaultSystemComponentCloned.eventType == "systemComponentLifeCycleEvent"
        assert defaultSystemComponentCloned.event == "system component cloned"
        assert defaultSystemComponentCloned.eventCode == 0
        assert defaultSystemComponentCloned.eventLevel == 0
        assert defaultSystemComponentCloned.classType == "SystemComponentCloned"
        assert defaultSystemComponentCloned.className == "SystemComponentCloned"
        assert defaultSystemComponentCloned.isConform == True

        with self.assertRaises(SystemComponentCloned):
            raise defaultSystemComponentCloned
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemComponentCloned
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentCloned
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemComponentCloned
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentCloned
        with self.assertRaises(Event):
            raise defaultSystemComponentCloned

        for attributeName, badValue in [
            ("cloneId", "bad_int"),
            ("cloneUuid", 123),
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
                SystemComponentCloned(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentCloned.to_dict()
        createdSystemComponentCloned = SystemComponentCloned.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentCloned, SystemComponentCloned)
        assert createdSystemComponentCloned == self.systemComponentCloned
        assert createdSystemComponentCloned.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentCloned.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentCloned.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentCloned = SystemComponentCloned.__init_from_json__(self.systemComponentCloned.to_json())
        assert isinstance(createdSystemComponentCloned, SystemComponentCloned)
        assert createdSystemComponentCloned == self.systemComponentCloned

        with self.assertRaises(TypeError):
            SystemComponentCloned.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentCloned.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentCloned = SystemComponentCloned.__init_from_bytes__(self.systemComponentCloned.to_bytes())
        assert isinstance(createdSystemComponentCloned, SystemComponentCloned)
        assert createdSystemComponentCloned == self.systemComponentCloned

        with self.assertRaises(TypeError):
            SystemComponentCloned.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentCloned.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("cloneId", 61, "bad_int"),
            ("cloneUuid", "new-clone-uuid", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComponentCloned, attributeName, newValue)
            assert getattr(self.systemComponentCloned, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentCloned, attributeName, badValue)
            assert getattr(self.systemComponentCloned, attributeName) == newValue

            self.systemComponentCloned.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentCloned, attributeName, newValue)
            self.systemComponentCloned.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentCloned.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("cloneId", "bad_int"),
            ("cloneUuid", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComponentCloned, attributeName)
            setattr(self.systemComponentCloned, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentCloned, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentCloned.check_attributes_conformity() == False
            assert self.systemComponentCloned.isConform == False
            assert str(self.systemComponentCloned) == NOT_CONFORM_TEXT

            setattr(self.systemComponentCloned, f"_{attributeName}", value)
            assert getattr(self.systemComponentCloned, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentCloned.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComponentCloned.set_target_from_instance(source) == True
        assert self.systemComponentCloned.targetId == 55
        assert self.systemComponentCloned.targetClassUuid == source.uuid
        assert self.systemComponentCloned.targetClassName == source.className
        assert self.systemComponentCloned.targetClassId == 12
        assert self.systemComponentCloned.targetClassCode == 0x120
        assert self.systemComponentCloned.targetComponentName == source.componentName
        assert self.systemComponentCloned.targetComponentType == source.componentType
        assert self.systemComponentCloned.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentCloned.set_target_from_instance(badSource) == False
        assert self.systemComponentCloned.targetId == 55

        source._componentName = 123
        assert self.systemComponentCloned.set_target_from_instance(source) == False

        self.systemComponentCloned.lock()
        assert self.systemComponentCloned.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.systemComponentCloned.set_target_from_component(source) == True
        assert self.systemComponentCloned.targetId == 55
        assert self.systemComponentCloned.targetClassUuid == source.uuid
        assert self.systemComponentCloned.targetClassName == source.className
        assert self.systemComponentCloned.targetClassId == 12
        assert self.systemComponentCloned.targetClassCode == 0x120
        assert self.systemComponentCloned.targetComponentName == source.componentName
        assert self.systemComponentCloned.targetComponentType == source.componentType
        assert self.systemComponentCloned.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentCloned.set_target_from_component(badSource) == False
        assert self.systemComponentCloned.targetId == 55

        source._componentName = 123
        assert self.systemComponentCloned.set_target_from_component(source) == False

        self.systemComponentCloned.lock()
        assert self.systemComponentCloned.set_target_from_component(self.build_source()) == False

    def test_set_clone_from_instance(self):
        source = self.build_source()
        assert self.systemComponentCloned.set_clone_from_instance(source) == True
        assert self.systemComponentCloned.cloneId == 55
        assert self.systemComponentCloned.cloneUuid == source.uuid
        assert self.systemComponentCloned.set_clone_from_instance(MainClass()) == False

        source._componentName = 123
        assert self.systemComponentCloned.set_clone_from_instance(source) == False

        self.systemComponentCloned.lock()
        assert self.systemComponentCloned.set_clone_from_instance(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentCloned.update({
            "cloneId": 61,
            "cloneUuid": "new-clone-uuid",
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
        assert self.systemComponentCloned.cloneId == 61
        assert self.systemComponentCloned.cloneUuid == "new-clone-uuid"
        assert self.systemComponentCloned.targetComponentName == "new component"
        assert self.systemComponentCloned.targetComponentType == "soundCard"
        assert self.systemComponentCloned.targetSystemId == 8
        assert self.systemComponentCloned.targetId == 43
        assert self.systemComponentCloned.targetClassUuid == "new-target-uuid"
        assert self.systemComponentCloned.targetClassName == "NewTarget"
        assert self.systemComponentCloned.targetClassId == 11
        assert self.systemComponentCloned.targetClassCode == 257
        assert self.systemComponentCloned.description == "updated"

        assert self.systemComponentCloned.update({"unknownKey": 1}) == False
        assert self.systemComponentCloned.update("not_a_dict") == False
        assert self.systemComponentCloned.update({"readOnly": True}) == True
        assert self.systemComponentCloned.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentCloned.to_dict()
        assert data["cloneId"] == 60
        assert data["cloneUuid"] == "test-clone-uuid"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComponentCloned.checksum
        assert "checksum" not in self.systemComponentCloned.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentCloned(readOnly=False)
        assert target.from_dict(self.systemComponentCloned.to_dict()) == True
        assert target == self.systemComponentCloned

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentCloned.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentCloned.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentCloned)
        assert "cloneId: 60" in text
        assert "cloneUuid: test-clone-uuid" in text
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
        assert self.systemComponentCloned.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentCloned.uuid == "restored-uuid"
        assert self.systemComponentCloned.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentCloned.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentCloned.checksum
        assert self.systemComponentCloned.restore_identity({}) == False
        assert self.systemComponentCloned.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentCloned.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentCloned.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentCloned.clone()
            assert clone.uuid != self.systemComponentCloned.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentCloned.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentCloned = self.build_systemComponentCloned(readOnly=True)
        assert lockedSystemComponentCloned.unlock() == True
        assert lockedSystemComponentCloned.instanceVersion == 2
        assert lockedSystemComponentCloned.unlock() == False
        assert lockedSystemComponentCloned.instanceVersion == 2
