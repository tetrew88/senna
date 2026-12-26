"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentTimeToLiveResetted import *

class Test_systemComponentTimeToLiveResetted_u(unittest.TestCase):
    """
        testing class of the SystemComponentTimeToLiveResetted

            attribute:
                systemComponentTimeToLiveResetted: class to test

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

    def build_systemComponentTimeToLiveResetted(self, readOnly: bool = False):
        return SystemComponentTimeToLiveResetted(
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
            eventType="systemComponentTimeToLiveResetted",
            event="system component time to live resetted",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentTimeToLiveResetted",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentTimeToLiveResetted",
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
            self.systemComponentTimeToLiveResetted = self.build_systemComponentTimeToLiveResetted()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComponentTimeToLiveResetted, SystemComponentTimeToLiveResetted)
        assert isinstance(self.systemComponentTimeToLiveResetted, SystemComponentTimeToLiveUpdated)
        assert isinstance(self.systemComponentTimeToLiveResetted, SystemComponentLifeCycleEvent)
        assert isinstance(self.systemComponentTimeToLiveResetted, SystemComponentEvent)
        assert isinstance(self.systemComponentTimeToLiveResetted, ClassLifeCycleEvent)
        assert isinstance(self.systemComponentTimeToLiveResetted, ClassEvent)
        assert isinstance(self.systemComponentTimeToLiveResetted, Event)
        assert isinstance(self.systemComponentTimeToLiveResetted, MainClass)
        assert isinstance(self.systemComponentTimeToLiveResetted, Exception)

        assert self.systemComponentTimeToLiveResetted.id == 1
        assert self.systemComponentTimeToLiveResetted.oldTimeToLive == 10
        assert self.systemComponentTimeToLiveResetted.newTimeToLive == 30
        assert self.systemComponentTimeToLiveResetted.targetComponentName == "test component"
        assert self.systemComponentTimeToLiveResetted.targetComponentType == "graphicCard"
        assert self.systemComponentTimeToLiveResetted.targetSystemId == 7
        assert self.systemComponentTimeToLiveResetted.targetId == 42
        assert self.systemComponentTimeToLiveResetted.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComponentTimeToLiveResetted.targetClassName == "TestTarget"
        assert self.systemComponentTimeToLiveResetted.targetClassId == 10
        assert self.systemComponentTimeToLiveResetted.targetClassCode == 256
        assert self.systemComponentTimeToLiveResetted.eventType == "systemComponentTimeToLiveResetted"
        assert self.systemComponentTimeToLiveResetted.event == "system component time to live resetted"
        assert self.systemComponentTimeToLiveResetted.classType == "SystemComponentTimeToLiveResetted"
        assert self.systemComponentTimeToLiveResetted.className == "SystemComponentTimeToLiveResetted"
        assert self.systemComponentTimeToLiveResetted.isConform == True

    def test_creation(self):
        defaultSystemComponentTimeToLiveResetted = SystemComponentTimeToLiveResetted()
        assert defaultSystemComponentTimeToLiveResetted.id == 0
        assert defaultSystemComponentTimeToLiveResetted.readOnly == True
        assert defaultSystemComponentTimeToLiveResetted.oldTimeToLive == 0
        assert defaultSystemComponentTimeToLiveResetted.newTimeToLive == 0
        assert defaultSystemComponentTimeToLiveResetted.targetComponentName == ""
        assert defaultSystemComponentTimeToLiveResetted.targetComponentType == ""
        assert defaultSystemComponentTimeToLiveResetted.targetSystemId == 0
        assert defaultSystemComponentTimeToLiveResetted.targetId == 0
        assert defaultSystemComponentTimeToLiveResetted.targetClassUuid == ""
        assert defaultSystemComponentTimeToLiveResetted.targetClassName == ""
        assert defaultSystemComponentTimeToLiveResetted.targetClassId == 0
        assert defaultSystemComponentTimeToLiveResetted.targetClassCode == 0
        assert defaultSystemComponentTimeToLiveResetted.eventType == "systemComponentLifeCycleEvent"
        assert defaultSystemComponentTimeToLiveResetted.event == "system component time to live resetted"
        assert defaultSystemComponentTimeToLiveResetted.eventCode == 0
        assert defaultSystemComponentTimeToLiveResetted.eventLevel == 0
        assert defaultSystemComponentTimeToLiveResetted.classType == "SystemComponentTimeToLiveResetted"
        assert defaultSystemComponentTimeToLiveResetted.className == "SystemComponentTimeToLiveResetted"
        assert defaultSystemComponentTimeToLiveResetted.isConform == True

        with self.assertRaises(SystemComponentTimeToLiveResetted):
            raise defaultSystemComponentTimeToLiveResetted
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise defaultSystemComponentTimeToLiveResetted
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultSystemComponentTimeToLiveResetted
        with self.assertRaises(SystemComponentEvent):
            raise defaultSystemComponentTimeToLiveResetted
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultSystemComponentTimeToLiveResetted
        with self.assertRaises(ClassEvent):
            raise defaultSystemComponentTimeToLiveResetted
        with self.assertRaises(Event):
            raise defaultSystemComponentTimeToLiveResetted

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
                SystemComponentTimeToLiveResetted(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComponentTimeToLiveResetted.to_dict()
        createdSystemComponentTimeToLiveResetted = SystemComponentTimeToLiveResetted.__init_from_dict__(validDict)
        assert isinstance(createdSystemComponentTimeToLiveResetted, SystemComponentTimeToLiveResetted)
        assert createdSystemComponentTimeToLiveResetted == self.systemComponentTimeToLiveResetted
        assert createdSystemComponentTimeToLiveResetted.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComponentTimeToLiveResetted.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComponentTimeToLiveResetted.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComponentTimeToLiveResetted = SystemComponentTimeToLiveResetted.__init_from_json__(self.systemComponentTimeToLiveResetted.to_json())
        assert isinstance(createdSystemComponentTimeToLiveResetted, SystemComponentTimeToLiveResetted)
        assert createdSystemComponentTimeToLiveResetted == self.systemComponentTimeToLiveResetted

        with self.assertRaises(TypeError):
            SystemComponentTimeToLiveResetted.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComponentTimeToLiveResetted.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComponentTimeToLiveResetted = SystemComponentTimeToLiveResetted.__init_from_bytes__(self.systemComponentTimeToLiveResetted.to_bytes())
        assert isinstance(createdSystemComponentTimeToLiveResetted, SystemComponentTimeToLiveResetted)
        assert createdSystemComponentTimeToLiveResetted == self.systemComponentTimeToLiveResetted

        with self.assertRaises(TypeError):
            SystemComponentTimeToLiveResetted.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComponentTimeToLiveResetted.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.systemComponentTimeToLiveResetted, attributeName, newValue)
            assert getattr(self.systemComponentTimeToLiveResetted, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComponentTimeToLiveResetted, attributeName, badValue)
            assert getattr(self.systemComponentTimeToLiveResetted, attributeName) == newValue

            self.systemComponentTimeToLiveResetted.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentTimeToLiveResetted, attributeName, newValue)
            self.systemComponentTimeToLiveResetted.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComponentTimeToLiveResetted.check_attributes_conformity() == True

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
            value = getattr(self.systemComponentTimeToLiveResetted, attributeName)
            setattr(self.systemComponentTimeToLiveResetted, f"_{attributeName}", badValue)
            assert getattr(self.systemComponentTimeToLiveResetted, f"check_{attributeName}_conformity")() == False
            assert self.systemComponentTimeToLiveResetted.check_attributes_conformity() == False
            assert self.systemComponentTimeToLiveResetted.isConform == False
            assert str(self.systemComponentTimeToLiveResetted) == NOT_CONFORM_TEXT

            setattr(self.systemComponentTimeToLiveResetted, f"_{attributeName}", value)
            assert getattr(self.systemComponentTimeToLiveResetted, f"check_{attributeName}_conformity")() == True
            assert self.systemComponentTimeToLiveResetted.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        source.timeToLive = 90
        assert self.systemComponentTimeToLiveResetted.set_target_from_instance(source) == True
        assert self.systemComponentTimeToLiveResetted.targetId == 55
        assert self.systemComponentTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.systemComponentTimeToLiveResetted.targetClassName == source.className
        assert self.systemComponentTimeToLiveResetted.targetClassId == 12
        assert self.systemComponentTimeToLiveResetted.targetClassCode == 0x120
        assert self.systemComponentTimeToLiveResetted.targetComponentName == source.componentName
        assert self.systemComponentTimeToLiveResetted.targetComponentType == source.componentType
        assert self.systemComponentTimeToLiveResetted.targetSystemId == source.systemId
        assert self.systemComponentTimeToLiveResetted.oldTimeToLive == 90
        assert self.systemComponentTimeToLiveResetted.newTimeToLive == 90

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTimeToLiveResetted.set_target_from_instance(badSource) == False
        assert self.systemComponentTimeToLiveResetted.targetId == 55

        source._componentName = 123
        assert self.systemComponentTimeToLiveResetted.set_target_from_instance(source) == False

        self.systemComponentTimeToLiveResetted.lock()
        assert self.systemComponentTimeToLiveResetted.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        source.timeToLive = 90
        assert self.systemComponentTimeToLiveResetted.set_target_from_component(source) == True
        assert self.systemComponentTimeToLiveResetted.targetId == 55
        assert self.systemComponentTimeToLiveResetted.targetClassUuid == source.uuid
        assert self.systemComponentTimeToLiveResetted.targetClassName == source.className
        assert self.systemComponentTimeToLiveResetted.targetClassId == 12
        assert self.systemComponentTimeToLiveResetted.targetClassCode == 0x120
        assert self.systemComponentTimeToLiveResetted.targetComponentName == source.componentName
        assert self.systemComponentTimeToLiveResetted.targetComponentType == source.componentType
        assert self.systemComponentTimeToLiveResetted.targetSystemId == source.systemId
        assert self.systemComponentTimeToLiveResetted.oldTimeToLive == 90
        assert self.systemComponentTimeToLiveResetted.newTimeToLive == 90

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.systemComponentTimeToLiveResetted.set_target_from_component(badSource) == False
        assert self.systemComponentTimeToLiveResetted.targetId == 55

        source._componentName = 123
        assert self.systemComponentTimeToLiveResetted.set_target_from_component(source) == False

        self.systemComponentTimeToLiveResetted.lock()
        assert self.systemComponentTimeToLiveResetted.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComponentTimeToLiveResetted.update({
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
        assert self.systemComponentTimeToLiveResetted.oldTimeToLive == 20
        assert self.systemComponentTimeToLiveResetted.newTimeToLive == 40
        assert self.systemComponentTimeToLiveResetted.targetComponentName == "new component"
        assert self.systemComponentTimeToLiveResetted.targetComponentType == "soundCard"
        assert self.systemComponentTimeToLiveResetted.targetSystemId == 8
        assert self.systemComponentTimeToLiveResetted.targetId == 43
        assert self.systemComponentTimeToLiveResetted.targetClassUuid == "new-target-uuid"
        assert self.systemComponentTimeToLiveResetted.targetClassName == "NewTarget"
        assert self.systemComponentTimeToLiveResetted.targetClassId == 11
        assert self.systemComponentTimeToLiveResetted.targetClassCode == 257
        assert self.systemComponentTimeToLiveResetted.description == "updated"

        assert self.systemComponentTimeToLiveResetted.update({"unknownKey": 1}) == False
        assert self.systemComponentTimeToLiveResetted.update("not_a_dict") == False
        assert self.systemComponentTimeToLiveResetted.update({"readOnly": True}) == True
        assert self.systemComponentTimeToLiveResetted.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComponentTimeToLiveResetted.to_dict()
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
        assert data["checksum"] == self.systemComponentTimeToLiveResetted.checksum
        assert "checksum" not in self.systemComponentTimeToLiveResetted.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComponentTimeToLiveResetted(readOnly=False)
        assert target.from_dict(self.systemComponentTimeToLiveResetted.to_dict()) == True
        assert target == self.systemComponentTimeToLiveResetted

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComponentTimeToLiveResetted.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComponentTimeToLiveResetted.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComponentTimeToLiveResetted)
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
        assert self.systemComponentTimeToLiveResetted.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComponentTimeToLiveResetted.uuid == "restored-uuid"
        assert self.systemComponentTimeToLiveResetted.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComponentTimeToLiveResetted.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComponentTimeToLiveResetted.checksum
        assert self.systemComponentTimeToLiveResetted.restore_identity({}) == False
        assert self.systemComponentTimeToLiveResetted.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComponentTimeToLiveResetted.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComponentTimeToLiveResetted.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComponentTimeToLiveResetted.clone()
            assert clone.uuid != self.systemComponentTimeToLiveResetted.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComponentTimeToLiveResetted.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComponentTimeToLiveResetted = self.build_systemComponentTimeToLiveResetted(readOnly=True)
        assert lockedSystemComponentTimeToLiveResetted.unlock() == True
        assert lockedSystemComponentTimeToLiveResetted.instanceVersion == 2
        assert lockedSystemComponentTimeToLiveResetted.unlock() == False
        assert lockedSystemComponentTimeToLiveResetted.instanceVersion == 2
