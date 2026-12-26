"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemRefreshed import *

class Test_operatingSystemRefreshed_u(unittest.TestCase):
    """
        testing class of the OperatingSystemRefreshed

            attribute:
                operatingSystemRefreshed: class to test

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

    def build_operatingSystemRefreshed(self, readOnly: bool = False):
        return OperatingSystemRefreshed(
            id=1,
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
            eventType="operatingSystemRefreshed",
            event="operating system refreshed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemRefreshed",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemRefreshed",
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
            self.operatingSystemRefreshed = self.build_operatingSystemRefreshed()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemRefreshed, OperatingSystemRefreshed)
        assert isinstance(self.operatingSystemRefreshed, OperatingSystemLifeCycleEvent)
        assert isinstance(self.operatingSystemRefreshed, OperatingSystemEvent)
        assert isinstance(self.operatingSystemRefreshed, SystemComponentRefreshed)
        assert isinstance(self.operatingSystemRefreshed, SystemComponentLifeCycleEvent)
        assert isinstance(self.operatingSystemRefreshed, SystemComponentEvent)
        assert isinstance(self.operatingSystemRefreshed, ClassLifeCycleEvent)
        assert isinstance(self.operatingSystemRefreshed, ClassEvent)
        assert isinstance(self.operatingSystemRefreshed, Event)
        assert isinstance(self.operatingSystemRefreshed, MainClass)
        assert isinstance(self.operatingSystemRefreshed, Exception)

        assert self.operatingSystemRefreshed.id == 1
        assert self.operatingSystemRefreshed.targetOperatingSystemRelease == "11"
        assert self.operatingSystemRefreshed.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemRefreshed.targetComponentName == "test component"
        assert self.operatingSystemRefreshed.targetComponentType == "graphicCard"
        assert self.operatingSystemRefreshed.targetSystemId == 7
        assert self.operatingSystemRefreshed.targetId == 42
        assert self.operatingSystemRefreshed.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemRefreshed.targetClassName == "TestTarget"
        assert self.operatingSystemRefreshed.targetClassId == 10
        assert self.operatingSystemRefreshed.targetClassCode == 256
        assert self.operatingSystemRefreshed.eventType == "operatingSystemRefreshed"
        assert self.operatingSystemRefreshed.event == "operating system refreshed"
        assert self.operatingSystemRefreshed.classType == "OperatingSystemRefreshed"
        assert self.operatingSystemRefreshed.className == "OperatingSystemRefreshed"
        assert self.operatingSystemRefreshed.isConform == True

    def test_creation(self):
        defaultOperatingSystemRefreshed = OperatingSystemRefreshed()
        assert defaultOperatingSystemRefreshed.id == 0
        assert defaultOperatingSystemRefreshed.readOnly == True
        assert defaultOperatingSystemRefreshed.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemRefreshed.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemRefreshed.targetComponentName == ""
        assert defaultOperatingSystemRefreshed.targetComponentType == ""
        assert defaultOperatingSystemRefreshed.targetSystemId == 0
        assert defaultOperatingSystemRefreshed.targetId == 0
        assert defaultOperatingSystemRefreshed.targetClassUuid == ""
        assert defaultOperatingSystemRefreshed.targetClassName == ""
        assert defaultOperatingSystemRefreshed.targetClassId == 0
        assert defaultOperatingSystemRefreshed.targetClassCode == 0
        assert defaultOperatingSystemRefreshed.eventType == "operatingSystemLifeCycleEvent"
        assert defaultOperatingSystemRefreshed.event == "operating system refreshed"
        assert defaultOperatingSystemRefreshed.eventCode == 0
        assert defaultOperatingSystemRefreshed.eventLevel == 0
        assert defaultOperatingSystemRefreshed.classType == "OperatingSystemRefreshed"
        assert defaultOperatingSystemRefreshed.className == "OperatingSystemRefreshed"
        assert defaultOperatingSystemRefreshed.isConform == True

        with self.assertRaises(OperatingSystemRefreshed):
            raise defaultOperatingSystemRefreshed
        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise defaultOperatingSystemRefreshed
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemRefreshed
        with self.assertRaises(SystemComponentRefreshed):
            raise defaultOperatingSystemRefreshed
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultOperatingSystemRefreshed
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemRefreshed
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultOperatingSystemRefreshed
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemRefreshed
        with self.assertRaises(Event):
            raise defaultOperatingSystemRefreshed

        for attributeName, badValue in [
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
                OperatingSystemRefreshed(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemRefreshed.to_dict()
        createdOperatingSystemRefreshed = OperatingSystemRefreshed.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemRefreshed, OperatingSystemRefreshed)
        assert createdOperatingSystemRefreshed == self.operatingSystemRefreshed
        assert createdOperatingSystemRefreshed.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemRefreshed.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemRefreshed.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemRefreshed = OperatingSystemRefreshed.__init_from_json__(self.operatingSystemRefreshed.to_json())
        assert isinstance(createdOperatingSystemRefreshed, OperatingSystemRefreshed)
        assert createdOperatingSystemRefreshed == self.operatingSystemRefreshed

        with self.assertRaises(TypeError):
            OperatingSystemRefreshed.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemRefreshed.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemRefreshed = OperatingSystemRefreshed.__init_from_bytes__(self.operatingSystemRefreshed.to_bytes())
        assert isinstance(createdOperatingSystemRefreshed, OperatingSystemRefreshed)
        assert createdOperatingSystemRefreshed == self.operatingSystemRefreshed

        with self.assertRaises(TypeError):
            OperatingSystemRefreshed.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemRefreshed.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.operatingSystemRefreshed, attributeName, newValue)
            assert getattr(self.operatingSystemRefreshed, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemRefreshed, attributeName, badValue)
            assert getattr(self.operatingSystemRefreshed, attributeName) == newValue

            self.operatingSystemRefreshed.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemRefreshed, attributeName, newValue)
            self.operatingSystemRefreshed.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemRefreshed.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.operatingSystemRefreshed, attributeName)
            setattr(self.operatingSystemRefreshed, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemRefreshed, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemRefreshed.check_attributes_conformity() == False
            assert self.operatingSystemRefreshed.isConform == False
            assert str(self.operatingSystemRefreshed) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemRefreshed, f"_{attributeName}", value)
            assert getattr(self.operatingSystemRefreshed, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemRefreshed.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemRefreshed.set_target_from_instance(source) == True
        assert self.operatingSystemRefreshed.targetId == 55
        assert self.operatingSystemRefreshed.targetClassUuid == source.uuid
        assert self.operatingSystemRefreshed.targetClassName == source.className
        assert self.operatingSystemRefreshed.targetClassId == 12
        assert self.operatingSystemRefreshed.targetClassCode == 0x120
        assert self.operatingSystemRefreshed.targetComponentName == source.componentName
        assert self.operatingSystemRefreshed.targetComponentType == source.componentType
        assert self.operatingSystemRefreshed.targetSystemId == source.systemId
        assert self.operatingSystemRefreshed.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemRefreshed.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemRefreshed.set_target_from_instance(badSource) == False
        assert self.operatingSystemRefreshed.targetId == 55

        source._componentName = 123
        assert self.operatingSystemRefreshed.set_target_from_instance(source) == False

        self.operatingSystemRefreshed.lock()
        assert self.operatingSystemRefreshed.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemRefreshed.set_target_from_component(source) == True
        assert self.operatingSystemRefreshed.targetId == 55
        assert self.operatingSystemRefreshed.targetClassUuid == source.uuid
        assert self.operatingSystemRefreshed.targetClassName == source.className
        assert self.operatingSystemRefreshed.targetClassId == 12
        assert self.operatingSystemRefreshed.targetClassCode == 0x120
        assert self.operatingSystemRefreshed.targetComponentName == source.componentName
        assert self.operatingSystemRefreshed.targetComponentType == source.componentType
        assert self.operatingSystemRefreshed.targetSystemId == source.systemId
        assert self.operatingSystemRefreshed.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemRefreshed.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemRefreshed.set_target_from_component(badSource) == False
        assert self.operatingSystemRefreshed.targetId == 55

        source._componentName = 123
        assert self.operatingSystemRefreshed.set_target_from_component(source) == False

        self.operatingSystemRefreshed.lock()
        assert self.operatingSystemRefreshed.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemRefreshed.update({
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
        assert self.operatingSystemRefreshed.targetOperatingSystemRelease == "12"
        assert self.operatingSystemRefreshed.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemRefreshed.targetComponentName == "new component"
        assert self.operatingSystemRefreshed.targetComponentType == "soundCard"
        assert self.operatingSystemRefreshed.targetSystemId == 8
        assert self.operatingSystemRefreshed.targetId == 43
        assert self.operatingSystemRefreshed.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemRefreshed.targetClassName == "NewTarget"
        assert self.operatingSystemRefreshed.targetClassId == 11
        assert self.operatingSystemRefreshed.targetClassCode == 257
        assert self.operatingSystemRefreshed.description == "updated"

        assert self.operatingSystemRefreshed.update({"unknownKey": 1}) == False
        assert self.operatingSystemRefreshed.update("not_a_dict") == False
        assert self.operatingSystemRefreshed.update({"readOnly": True}) == True
        assert self.operatingSystemRefreshed.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemRefreshed.to_dict()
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
        assert data["checksum"] == self.operatingSystemRefreshed.checksum
        assert "checksum" not in self.operatingSystemRefreshed.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemRefreshed(readOnly=False)
        assert target.from_dict(self.operatingSystemRefreshed.to_dict()) == True
        assert target == self.operatingSystemRefreshed

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemRefreshed.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemRefreshed.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemRefreshed)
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
        assert self.operatingSystemRefreshed.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemRefreshed.uuid == "restored-uuid"
        assert self.operatingSystemRefreshed.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemRefreshed.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemRefreshed.checksum
        assert self.operatingSystemRefreshed.restore_identity({}) == False
        assert self.operatingSystemRefreshed.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemRefreshed.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemRefreshed.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemRefreshed.clone()
            assert clone.uuid != self.operatingSystemRefreshed.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemRefreshed.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemRefreshed = self.build_operatingSystemRefreshed(readOnly=True)
        assert lockedOperatingSystemRefreshed.unlock() == True
        assert lockedOperatingSystemRefreshed.instanceVersion == 2
        assert lockedOperatingSystemRefreshed.unlock() == False
        assert lockedOperatingSystemRefreshed.instanceVersion == 2
