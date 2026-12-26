"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemTimeToLiveUpdated import *

class Test_operatingSystemTimeToLiveUpdated_u(unittest.TestCase):
    """
        testing class of the OperatingSystemTimeToLiveUpdated

            attribute:
                operatingSystemTimeToLiveUpdated: class to test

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

    def build_operatingSystemTimeToLiveUpdated(self, readOnly: bool = False):
        return OperatingSystemTimeToLiveUpdated(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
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
            eventType="operatingSystemTimeToLiveUpdated",
            event="operating system time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemTimeToLiveUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemTimeToLiveUpdated",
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
            self.operatingSystemTimeToLiveUpdated = self.build_operatingSystemTimeToLiveUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemTimeToLiveUpdated, OperatingSystemTimeToLiveUpdated)
        assert isinstance(self.operatingSystemTimeToLiveUpdated, OperatingSystemLifeCycleEvent)
        assert isinstance(self.operatingSystemTimeToLiveUpdated, OperatingSystemEvent)
        assert isinstance(self.operatingSystemTimeToLiveUpdated, SystemComponentTimeToLiveUpdated)
        assert isinstance(self.operatingSystemTimeToLiveUpdated, SystemComponentLifeCycleEvent)
        assert isinstance(self.operatingSystemTimeToLiveUpdated, SystemComponentEvent)
        assert isinstance(self.operatingSystemTimeToLiveUpdated, ClassLifeCycleEvent)
        assert isinstance(self.operatingSystemTimeToLiveUpdated, ClassEvent)
        assert isinstance(self.operatingSystemTimeToLiveUpdated, Event)
        assert isinstance(self.operatingSystemTimeToLiveUpdated, MainClass)
        assert isinstance(self.operatingSystemTimeToLiveUpdated, Exception)

        assert self.operatingSystemTimeToLiveUpdated.id == 1
        assert self.operatingSystemTimeToLiveUpdated.oldTimeToLive == 10
        assert self.operatingSystemTimeToLiveUpdated.newTimeToLive == 30
        assert self.operatingSystemTimeToLiveUpdated.targetOperatingSystemRelease == "11"
        assert self.operatingSystemTimeToLiveUpdated.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemTimeToLiveUpdated.targetComponentName == "test component"
        assert self.operatingSystemTimeToLiveUpdated.targetComponentType == "graphicCard"
        assert self.operatingSystemTimeToLiveUpdated.targetSystemId == 7
        assert self.operatingSystemTimeToLiveUpdated.targetId == 42
        assert self.operatingSystemTimeToLiveUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemTimeToLiveUpdated.targetClassName == "TestTarget"
        assert self.operatingSystemTimeToLiveUpdated.targetClassId == 10
        assert self.operatingSystemTimeToLiveUpdated.targetClassCode == 256
        assert self.operatingSystemTimeToLiveUpdated.eventType == "operatingSystemTimeToLiveUpdated"
        assert self.operatingSystemTimeToLiveUpdated.event == "operating system time to live updated"
        assert self.operatingSystemTimeToLiveUpdated.classType == "OperatingSystemTimeToLiveUpdated"
        assert self.operatingSystemTimeToLiveUpdated.className == "OperatingSystemTimeToLiveUpdated"
        assert self.operatingSystemTimeToLiveUpdated.isConform == True

    def test_creation(self):
        defaultOperatingSystemTimeToLiveUpdated = OperatingSystemTimeToLiveUpdated()
        assert defaultOperatingSystemTimeToLiveUpdated.id == 0
        assert defaultOperatingSystemTimeToLiveUpdated.readOnly == True
        assert defaultOperatingSystemTimeToLiveUpdated.oldTimeToLive == 0
        assert defaultOperatingSystemTimeToLiveUpdated.newTimeToLive == 0
        assert defaultOperatingSystemTimeToLiveUpdated.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemTimeToLiveUpdated.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemTimeToLiveUpdated.targetComponentName == ""
        assert defaultOperatingSystemTimeToLiveUpdated.targetComponentType == ""
        assert defaultOperatingSystemTimeToLiveUpdated.targetSystemId == 0
        assert defaultOperatingSystemTimeToLiveUpdated.targetId == 0
        assert defaultOperatingSystemTimeToLiveUpdated.targetClassUuid == ""
        assert defaultOperatingSystemTimeToLiveUpdated.targetClassName == ""
        assert defaultOperatingSystemTimeToLiveUpdated.targetClassId == 0
        assert defaultOperatingSystemTimeToLiveUpdated.targetClassCode == 0
        assert defaultOperatingSystemTimeToLiveUpdated.eventType == "operatingSystemLifeCycleEvent"
        assert defaultOperatingSystemTimeToLiveUpdated.event == "operating system time to live updated"
        assert defaultOperatingSystemTimeToLiveUpdated.eventCode == 0
        assert defaultOperatingSystemTimeToLiveUpdated.eventLevel == 0
        assert defaultOperatingSystemTimeToLiveUpdated.classType == "OperatingSystemTimeToLiveUpdated"
        assert defaultOperatingSystemTimeToLiveUpdated.className == "OperatingSystemTimeToLiveUpdated"
        assert defaultOperatingSystemTimeToLiveUpdated.isConform == True

        with self.assertRaises(OperatingSystemTimeToLiveUpdated):
            raise defaultOperatingSystemTimeToLiveUpdated
        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise defaultOperatingSystemTimeToLiveUpdated
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemTimeToLiveUpdated
        with self.assertRaises(SystemComponentTimeToLiveUpdated):
            raise defaultOperatingSystemTimeToLiveUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultOperatingSystemTimeToLiveUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemTimeToLiveUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultOperatingSystemTimeToLiveUpdated
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemTimeToLiveUpdated
        with self.assertRaises(Event):
            raise defaultOperatingSystemTimeToLiveUpdated

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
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
                OperatingSystemTimeToLiveUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemTimeToLiveUpdated.to_dict()
        createdOperatingSystemTimeToLiveUpdated = OperatingSystemTimeToLiveUpdated.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemTimeToLiveUpdated, OperatingSystemTimeToLiveUpdated)
        assert createdOperatingSystemTimeToLiveUpdated == self.operatingSystemTimeToLiveUpdated
        assert createdOperatingSystemTimeToLiveUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemTimeToLiveUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTimeToLiveUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemTimeToLiveUpdated = OperatingSystemTimeToLiveUpdated.__init_from_json__(self.operatingSystemTimeToLiveUpdated.to_json())
        assert isinstance(createdOperatingSystemTimeToLiveUpdated, OperatingSystemTimeToLiveUpdated)
        assert createdOperatingSystemTimeToLiveUpdated == self.operatingSystemTimeToLiveUpdated

        with self.assertRaises(TypeError):
            OperatingSystemTimeToLiveUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTimeToLiveUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemTimeToLiveUpdated = OperatingSystemTimeToLiveUpdated.__init_from_bytes__(self.operatingSystemTimeToLiveUpdated.to_bytes())
        assert isinstance(createdOperatingSystemTimeToLiveUpdated, OperatingSystemTimeToLiveUpdated)
        assert createdOperatingSystemTimeToLiveUpdated == self.operatingSystemTimeToLiveUpdated

        with self.assertRaises(TypeError):
            OperatingSystemTimeToLiveUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemTimeToLiveUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("oldTimeToLive", 20, "bad_int"),
            ("newTimeToLive", 40, "bad_int"),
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
            setattr(self.operatingSystemTimeToLiveUpdated, attributeName, newValue)
            assert getattr(self.operatingSystemTimeToLiveUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemTimeToLiveUpdated, attributeName, badValue)
            assert getattr(self.operatingSystemTimeToLiveUpdated, attributeName) == newValue

            self.operatingSystemTimeToLiveUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemTimeToLiveUpdated, attributeName, newValue)
            self.operatingSystemTimeToLiveUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemTimeToLiveUpdated.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("oldTimeToLive", "bad_int"),
            ("newTimeToLive", "bad_int"),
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
            value = getattr(self.operatingSystemTimeToLiveUpdated, attributeName)
            setattr(self.operatingSystemTimeToLiveUpdated, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemTimeToLiveUpdated, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemTimeToLiveUpdated.check_attributes_conformity() == False
            assert self.operatingSystemTimeToLiveUpdated.isConform == False
            assert str(self.operatingSystemTimeToLiveUpdated) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemTimeToLiveUpdated, f"_{attributeName}", value)
            assert getattr(self.operatingSystemTimeToLiveUpdated, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemTimeToLiveUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemTimeToLiveUpdated.set_target_from_instance(source) == True
        assert self.operatingSystemTimeToLiveUpdated.targetId == 55
        assert self.operatingSystemTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemTimeToLiveUpdated.targetClassName == source.className
        assert self.operatingSystemTimeToLiveUpdated.targetClassId == 12
        assert self.operatingSystemTimeToLiveUpdated.targetClassCode == 0x120
        assert self.operatingSystemTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.operatingSystemTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.operatingSystemTimeToLiveUpdated.targetSystemId == source.systemId
        assert self.operatingSystemTimeToLiveUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTimeToLiveUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTimeToLiveUpdated.set_target_from_instance(badSource) == False
        assert self.operatingSystemTimeToLiveUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTimeToLiveUpdated.set_target_from_instance(source) == False

        self.operatingSystemTimeToLiveUpdated.lock()
        assert self.operatingSystemTimeToLiveUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemTimeToLiveUpdated.set_target_from_component(source) == True
        assert self.operatingSystemTimeToLiveUpdated.targetId == 55
        assert self.operatingSystemTimeToLiveUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemTimeToLiveUpdated.targetClassName == source.className
        assert self.operatingSystemTimeToLiveUpdated.targetClassId == 12
        assert self.operatingSystemTimeToLiveUpdated.targetClassCode == 0x120
        assert self.operatingSystemTimeToLiveUpdated.targetComponentName == source.componentName
        assert self.operatingSystemTimeToLiveUpdated.targetComponentType == source.componentType
        assert self.operatingSystemTimeToLiveUpdated.targetSystemId == source.systemId
        assert self.operatingSystemTimeToLiveUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemTimeToLiveUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemTimeToLiveUpdated.set_target_from_component(badSource) == False
        assert self.operatingSystemTimeToLiveUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemTimeToLiveUpdated.set_target_from_component(source) == False

        self.operatingSystemTimeToLiveUpdated.lock()
        assert self.operatingSystemTimeToLiveUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemTimeToLiveUpdated.update({
            "oldTimeToLive": 20,
            "newTimeToLive": 40,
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
        assert self.operatingSystemTimeToLiveUpdated.oldTimeToLive == 20
        assert self.operatingSystemTimeToLiveUpdated.newTimeToLive == 40
        assert self.operatingSystemTimeToLiveUpdated.targetOperatingSystemRelease == "12"
        assert self.operatingSystemTimeToLiveUpdated.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemTimeToLiveUpdated.targetComponentName == "new component"
        assert self.operatingSystemTimeToLiveUpdated.targetComponentType == "soundCard"
        assert self.operatingSystemTimeToLiveUpdated.targetSystemId == 8
        assert self.operatingSystemTimeToLiveUpdated.targetId == 43
        assert self.operatingSystemTimeToLiveUpdated.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemTimeToLiveUpdated.targetClassName == "NewTarget"
        assert self.operatingSystemTimeToLiveUpdated.targetClassId == 11
        assert self.operatingSystemTimeToLiveUpdated.targetClassCode == 257
        assert self.operatingSystemTimeToLiveUpdated.description == "updated"

        assert self.operatingSystemTimeToLiveUpdated.update({"unknownKey": 1}) == False
        assert self.operatingSystemTimeToLiveUpdated.update("not_a_dict") == False
        assert self.operatingSystemTimeToLiveUpdated.update({"readOnly": True}) == True
        assert self.operatingSystemTimeToLiveUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemTimeToLiveUpdated.to_dict()
        assert data["oldTimeToLive"] == 10
        assert data["newTimeToLive"] == 30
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
        assert data["checksum"] == self.operatingSystemTimeToLiveUpdated.checksum
        assert "checksum" not in self.operatingSystemTimeToLiveUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemTimeToLiveUpdated(readOnly=False)
        assert target.from_dict(self.operatingSystemTimeToLiveUpdated.to_dict()) == True
        assert target == self.operatingSystemTimeToLiveUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemTimeToLiveUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemTimeToLiveUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemTimeToLiveUpdated)
        assert "oldTimeToLive: 10" in text
        assert "newTimeToLive: 30" in text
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
        assert self.operatingSystemTimeToLiveUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemTimeToLiveUpdated.uuid == "restored-uuid"
        assert self.operatingSystemTimeToLiveUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemTimeToLiveUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemTimeToLiveUpdated.checksum
        assert self.operatingSystemTimeToLiveUpdated.restore_identity({}) == False
        assert self.operatingSystemTimeToLiveUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemTimeToLiveUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemTimeToLiveUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemTimeToLiveUpdated.clone()
            assert clone.uuid != self.operatingSystemTimeToLiveUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemTimeToLiveUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemTimeToLiveUpdated = self.build_operatingSystemTimeToLiveUpdated(readOnly=True)
        assert lockedOperatingSystemTimeToLiveUpdated.unlock() == True
        assert lockedOperatingSystemTimeToLiveUpdated.instanceVersion == 2
        assert lockedOperatingSystemTimeToLiveUpdated.unlock() == False
        assert lockedOperatingSystemTimeToLiveUpdated.instanceVersion == 2
