"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemUpdated import *

class Test_operatingSystemUpdated_u(unittest.TestCase):
    """
        testing class of the OperatingSystemUpdated

            attribute:
                operatingSystemUpdated: class to test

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

    def build_operatingSystemUpdated(self, readOnly: bool = False):
        return OperatingSystemUpdated(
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
            eventType="operatingSystemUpdated",
            event="operating system updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemUpdated",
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
            self.operatingSystemUpdated = self.build_operatingSystemUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemUpdated, OperatingSystemUpdated)
        assert isinstance(self.operatingSystemUpdated, OperatingSystemLifeCycleEvent)
        assert isinstance(self.operatingSystemUpdated, OperatingSystemEvent)
        assert isinstance(self.operatingSystemUpdated, SystemComponentUpdated)
        assert isinstance(self.operatingSystemUpdated, SystemComponentLifeCycleEvent)
        assert isinstance(self.operatingSystemUpdated, SystemComponentEvent)
        assert isinstance(self.operatingSystemUpdated, ClassLifeCycleEvent)
        assert isinstance(self.operatingSystemUpdated, ClassEvent)
        assert isinstance(self.operatingSystemUpdated, Event)
        assert isinstance(self.operatingSystemUpdated, MainClass)
        assert isinstance(self.operatingSystemUpdated, Exception)

        assert self.operatingSystemUpdated.id == 1
        assert self.operatingSystemUpdated.targetOperatingSystemRelease == "11"
        assert self.operatingSystemUpdated.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemUpdated.targetComponentName == "test component"
        assert self.operatingSystemUpdated.targetComponentType == "graphicCard"
        assert self.operatingSystemUpdated.targetSystemId == 7
        assert self.operatingSystemUpdated.targetId == 42
        assert self.operatingSystemUpdated.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemUpdated.targetClassName == "TestTarget"
        assert self.operatingSystemUpdated.targetClassId == 10
        assert self.operatingSystemUpdated.targetClassCode == 256
        assert self.operatingSystemUpdated.eventType == "operatingSystemUpdated"
        assert self.operatingSystemUpdated.event == "operating system updated"
        assert self.operatingSystemUpdated.classType == "OperatingSystemUpdated"
        assert self.operatingSystemUpdated.className == "OperatingSystemUpdated"
        assert self.operatingSystemUpdated.isConform == True

    def test_creation(self):
        defaultOperatingSystemUpdated = OperatingSystemUpdated()
        assert defaultOperatingSystemUpdated.id == 0
        assert defaultOperatingSystemUpdated.readOnly == True
        assert defaultOperatingSystemUpdated.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemUpdated.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemUpdated.targetComponentName == ""
        assert defaultOperatingSystemUpdated.targetComponentType == ""
        assert defaultOperatingSystemUpdated.targetSystemId == 0
        assert defaultOperatingSystemUpdated.targetId == 0
        assert defaultOperatingSystemUpdated.targetClassUuid == ""
        assert defaultOperatingSystemUpdated.targetClassName == ""
        assert defaultOperatingSystemUpdated.targetClassId == 0
        assert defaultOperatingSystemUpdated.targetClassCode == 0
        assert defaultOperatingSystemUpdated.eventType == "operatingSystemLifeCycleEvent"
        assert defaultOperatingSystemUpdated.event == "operating system updated"
        assert defaultOperatingSystemUpdated.eventCode == 0
        assert defaultOperatingSystemUpdated.eventLevel == 0
        assert defaultOperatingSystemUpdated.classType == "OperatingSystemUpdated"
        assert defaultOperatingSystemUpdated.className == "OperatingSystemUpdated"
        assert defaultOperatingSystemUpdated.isConform == True

        with self.assertRaises(OperatingSystemUpdated):
            raise defaultOperatingSystemUpdated
        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise defaultOperatingSystemUpdated
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemUpdated
        with self.assertRaises(SystemComponentUpdated):
            raise defaultOperatingSystemUpdated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultOperatingSystemUpdated
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemUpdated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultOperatingSystemUpdated
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemUpdated
        with self.assertRaises(Event):
            raise defaultOperatingSystemUpdated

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
                OperatingSystemUpdated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemUpdated.to_dict()
        createdOperatingSystemUpdated = OperatingSystemUpdated.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemUpdated, OperatingSystemUpdated)
        assert createdOperatingSystemUpdated == self.operatingSystemUpdated
        assert createdOperatingSystemUpdated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemUpdated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemUpdated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemUpdated = OperatingSystemUpdated.__init_from_json__(self.operatingSystemUpdated.to_json())
        assert isinstance(createdOperatingSystemUpdated, OperatingSystemUpdated)
        assert createdOperatingSystemUpdated == self.operatingSystemUpdated

        with self.assertRaises(TypeError):
            OperatingSystemUpdated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemUpdated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemUpdated = OperatingSystemUpdated.__init_from_bytes__(self.operatingSystemUpdated.to_bytes())
        assert isinstance(createdOperatingSystemUpdated, OperatingSystemUpdated)
        assert createdOperatingSystemUpdated == self.operatingSystemUpdated

        with self.assertRaises(TypeError):
            OperatingSystemUpdated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemUpdated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemUpdated, attributeName, newValue)
            assert getattr(self.operatingSystemUpdated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemUpdated, attributeName, badValue)
            assert getattr(self.operatingSystemUpdated, attributeName) == newValue

            self.operatingSystemUpdated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemUpdated, attributeName, newValue)
            self.operatingSystemUpdated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemUpdated.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemUpdated, attributeName)
            setattr(self.operatingSystemUpdated, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemUpdated, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemUpdated.check_attributes_conformity() == False
            assert self.operatingSystemUpdated.isConform == False
            assert str(self.operatingSystemUpdated) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemUpdated, f"_{attributeName}", value)
            assert getattr(self.operatingSystemUpdated, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemUpdated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemUpdated.set_target_from_instance(source) == True
        assert self.operatingSystemUpdated.targetId == 55
        assert self.operatingSystemUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemUpdated.targetClassName == source.className
        assert self.operatingSystemUpdated.targetClassId == 12
        assert self.operatingSystemUpdated.targetClassCode == 0x120
        assert self.operatingSystemUpdated.targetComponentName == source.componentName
        assert self.operatingSystemUpdated.targetComponentType == source.componentType
        assert self.operatingSystemUpdated.targetSystemId == source.systemId
        assert self.operatingSystemUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemUpdated.set_target_from_instance(badSource) == False
        assert self.operatingSystemUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemUpdated.set_target_from_instance(source) == False

        self.operatingSystemUpdated.lock()
        assert self.operatingSystemUpdated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemUpdated.set_target_from_component(source) == True
        assert self.operatingSystemUpdated.targetId == 55
        assert self.operatingSystemUpdated.targetClassUuid == source.uuid
        assert self.operatingSystemUpdated.targetClassName == source.className
        assert self.operatingSystemUpdated.targetClassId == 12
        assert self.operatingSystemUpdated.targetClassCode == 0x120
        assert self.operatingSystemUpdated.targetComponentName == source.componentName
        assert self.operatingSystemUpdated.targetComponentType == source.componentType
        assert self.operatingSystemUpdated.targetSystemId == source.systemId
        assert self.operatingSystemUpdated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemUpdated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemUpdated.set_target_from_component(badSource) == False
        assert self.operatingSystemUpdated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemUpdated.set_target_from_component(source) == False

        self.operatingSystemUpdated.lock()
        assert self.operatingSystemUpdated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemUpdated.update({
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
        assert self.operatingSystemUpdated.targetOperatingSystemRelease == "12"
        assert self.operatingSystemUpdated.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemUpdated.targetComponentName == "new component"
        assert self.operatingSystemUpdated.targetComponentType == "soundCard"
        assert self.operatingSystemUpdated.targetSystemId == 8
        assert self.operatingSystemUpdated.targetId == 43
        assert self.operatingSystemUpdated.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemUpdated.targetClassName == "NewTarget"
        assert self.operatingSystemUpdated.targetClassId == 11
        assert self.operatingSystemUpdated.targetClassCode == 257
        assert self.operatingSystemUpdated.description == "updated"

        assert self.operatingSystemUpdated.update({"unknownKey": 1}) == False
        assert self.operatingSystemUpdated.update("not_a_dict") == False
        assert self.operatingSystemUpdated.update({"readOnly": True}) == True
        assert self.operatingSystemUpdated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemUpdated.to_dict()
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
        assert data["checksum"] == self.operatingSystemUpdated.checksum
        assert "checksum" not in self.operatingSystemUpdated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemUpdated(readOnly=False)
        assert target.from_dict(self.operatingSystemUpdated.to_dict()) == True
        assert target == self.operatingSystemUpdated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemUpdated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemUpdated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemUpdated)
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
        assert self.operatingSystemUpdated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemUpdated.uuid == "restored-uuid"
        assert self.operatingSystemUpdated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemUpdated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemUpdated.checksum
        assert self.operatingSystemUpdated.restore_identity({}) == False
        assert self.operatingSystemUpdated.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemUpdated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemUpdated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemUpdated.clone()
            assert clone.uuid != self.operatingSystemUpdated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemUpdated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemUpdated = self.build_operatingSystemUpdated(readOnly=True)
        assert lockedOperatingSystemUpdated.unlock() == True
        assert lockedOperatingSystemUpdated.instanceVersion == 2
        assert lockedOperatingSystemUpdated.unlock() == False
        assert lockedOperatingSystemUpdated.instanceVersion == 2
