"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemCreated import *

class Test_operatingSystemCreated_u(unittest.TestCase):
    """
        testing class of the OperatingSystemCreated

            attribute:
                operatingSystemCreated: class to test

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

    def build_operatingSystemCreated(self, readOnly: bool = False):
        return OperatingSystemCreated(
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
            eventType="operatingSystemCreated",
            event="operating system created",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemCreated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemCreated",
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
            self.operatingSystemCreated = self.build_operatingSystemCreated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemCreated, OperatingSystemCreated)
        assert isinstance(self.operatingSystemCreated, OperatingSystemLifeCycleEvent)
        assert isinstance(self.operatingSystemCreated, OperatingSystemEvent)
        assert isinstance(self.operatingSystemCreated, SystemComponentCreated)
        assert isinstance(self.operatingSystemCreated, SystemComponentLifeCycleEvent)
        assert isinstance(self.operatingSystemCreated, SystemComponentEvent)
        assert isinstance(self.operatingSystemCreated, ClassLifeCycleEvent)
        assert isinstance(self.operatingSystemCreated, ClassEvent)
        assert isinstance(self.operatingSystemCreated, Event)
        assert isinstance(self.operatingSystemCreated, MainClass)
        assert isinstance(self.operatingSystemCreated, Exception)

        assert self.operatingSystemCreated.id == 1
        assert self.operatingSystemCreated.targetOperatingSystemRelease == "11"
        assert self.operatingSystemCreated.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemCreated.targetComponentName == "test component"
        assert self.operatingSystemCreated.targetComponentType == "graphicCard"
        assert self.operatingSystemCreated.targetSystemId == 7
        assert self.operatingSystemCreated.targetId == 42
        assert self.operatingSystemCreated.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemCreated.targetClassName == "TestTarget"
        assert self.operatingSystemCreated.targetClassId == 10
        assert self.operatingSystemCreated.targetClassCode == 256
        assert self.operatingSystemCreated.eventType == "operatingSystemCreated"
        assert self.operatingSystemCreated.event == "operating system created"
        assert self.operatingSystemCreated.classType == "OperatingSystemCreated"
        assert self.operatingSystemCreated.className == "OperatingSystemCreated"
        assert self.operatingSystemCreated.isConform == True

    def test_creation(self):
        defaultOperatingSystemCreated = OperatingSystemCreated()
        assert defaultOperatingSystemCreated.id == 0
        assert defaultOperatingSystemCreated.readOnly == True
        assert defaultOperatingSystemCreated.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemCreated.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemCreated.targetComponentName == ""
        assert defaultOperatingSystemCreated.targetComponentType == ""
        assert defaultOperatingSystemCreated.targetSystemId == 0
        assert defaultOperatingSystemCreated.targetId == 0
        assert defaultOperatingSystemCreated.targetClassUuid == ""
        assert defaultOperatingSystemCreated.targetClassName == ""
        assert defaultOperatingSystemCreated.targetClassId == 0
        assert defaultOperatingSystemCreated.targetClassCode == 0
        assert defaultOperatingSystemCreated.eventType == "operatingSystemLifeCycleEvent"
        assert defaultOperatingSystemCreated.event == "operating system created"
        assert defaultOperatingSystemCreated.eventCode == 0
        assert defaultOperatingSystemCreated.eventLevel == 0
        assert defaultOperatingSystemCreated.classType == "OperatingSystemCreated"
        assert defaultOperatingSystemCreated.className == "OperatingSystemCreated"
        assert defaultOperatingSystemCreated.isConform == True

        with self.assertRaises(OperatingSystemCreated):
            raise defaultOperatingSystemCreated
        with self.assertRaises(OperatingSystemLifeCycleEvent):
            raise defaultOperatingSystemCreated
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemCreated
        with self.assertRaises(SystemComponentCreated):
            raise defaultOperatingSystemCreated
        with self.assertRaises(SystemComponentLifeCycleEvent):
            raise defaultOperatingSystemCreated
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemCreated
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultOperatingSystemCreated
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemCreated
        with self.assertRaises(Event):
            raise defaultOperatingSystemCreated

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
                OperatingSystemCreated(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemCreated.to_dict()
        createdOperatingSystemCreated = OperatingSystemCreated.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemCreated, OperatingSystemCreated)
        assert createdOperatingSystemCreated == self.operatingSystemCreated
        assert createdOperatingSystemCreated.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemCreated.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemCreated.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemCreated = OperatingSystemCreated.__init_from_json__(self.operatingSystemCreated.to_json())
        assert isinstance(createdOperatingSystemCreated, OperatingSystemCreated)
        assert createdOperatingSystemCreated == self.operatingSystemCreated

        with self.assertRaises(TypeError):
            OperatingSystemCreated.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemCreated.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemCreated = OperatingSystemCreated.__init_from_bytes__(self.operatingSystemCreated.to_bytes())
        assert isinstance(createdOperatingSystemCreated, OperatingSystemCreated)
        assert createdOperatingSystemCreated == self.operatingSystemCreated

        with self.assertRaises(TypeError):
            OperatingSystemCreated.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemCreated.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemCreated, attributeName, newValue)
            assert getattr(self.operatingSystemCreated, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemCreated, attributeName, badValue)
            assert getattr(self.operatingSystemCreated, attributeName) == newValue

            self.operatingSystemCreated.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemCreated, attributeName, newValue)
            self.operatingSystemCreated.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemCreated.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemCreated, attributeName)
            setattr(self.operatingSystemCreated, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemCreated, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemCreated.check_attributes_conformity() == False
            assert self.operatingSystemCreated.isConform == False
            assert str(self.operatingSystemCreated) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemCreated, f"_{attributeName}", value)
            assert getattr(self.operatingSystemCreated, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemCreated.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemCreated.set_target_from_instance(source) == True
        assert self.operatingSystemCreated.targetId == 55
        assert self.operatingSystemCreated.targetClassUuid == source.uuid
        assert self.operatingSystemCreated.targetClassName == source.className
        assert self.operatingSystemCreated.targetClassId == 12
        assert self.operatingSystemCreated.targetClassCode == 0x120
        assert self.operatingSystemCreated.targetComponentName == source.componentName
        assert self.operatingSystemCreated.targetComponentType == source.componentType
        assert self.operatingSystemCreated.targetSystemId == source.systemId
        assert self.operatingSystemCreated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemCreated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemCreated.set_target_from_instance(badSource) == False
        assert self.operatingSystemCreated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemCreated.set_target_from_instance(source) == False

        self.operatingSystemCreated.lock()
        assert self.operatingSystemCreated.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemCreated.set_target_from_component(source) == True
        assert self.operatingSystemCreated.targetId == 55
        assert self.operatingSystemCreated.targetClassUuid == source.uuid
        assert self.operatingSystemCreated.targetClassName == source.className
        assert self.operatingSystemCreated.targetClassId == 12
        assert self.operatingSystemCreated.targetClassCode == 0x120
        assert self.operatingSystemCreated.targetComponentName == source.componentName
        assert self.operatingSystemCreated.targetComponentType == source.componentType
        assert self.operatingSystemCreated.targetSystemId == source.systemId
        assert self.operatingSystemCreated.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemCreated.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemCreated.set_target_from_component(badSource) == False
        assert self.operatingSystemCreated.targetId == 55

        source._componentName = 123
        assert self.operatingSystemCreated.set_target_from_component(source) == False

        self.operatingSystemCreated.lock()
        assert self.operatingSystemCreated.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemCreated.update({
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
        assert self.operatingSystemCreated.targetOperatingSystemRelease == "12"
        assert self.operatingSystemCreated.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemCreated.targetComponentName == "new component"
        assert self.operatingSystemCreated.targetComponentType == "soundCard"
        assert self.operatingSystemCreated.targetSystemId == 8
        assert self.operatingSystemCreated.targetId == 43
        assert self.operatingSystemCreated.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemCreated.targetClassName == "NewTarget"
        assert self.operatingSystemCreated.targetClassId == 11
        assert self.operatingSystemCreated.targetClassCode == 257
        assert self.operatingSystemCreated.description == "updated"

        assert self.operatingSystemCreated.update({"unknownKey": 1}) == False
        assert self.operatingSystemCreated.update("not_a_dict") == False
        assert self.operatingSystemCreated.update({"readOnly": True}) == True
        assert self.operatingSystemCreated.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemCreated.to_dict()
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
        assert data["checksum"] == self.operatingSystemCreated.checksum
        assert "checksum" not in self.operatingSystemCreated.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemCreated(readOnly=False)
        assert target.from_dict(self.operatingSystemCreated.to_dict()) == True
        assert target == self.operatingSystemCreated

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemCreated.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemCreated.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemCreated)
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
        assert self.operatingSystemCreated.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemCreated.uuid == "restored-uuid"
        assert self.operatingSystemCreated.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemCreated.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemCreated.checksum
        assert self.operatingSystemCreated.restore_identity({}) == False
        assert self.operatingSystemCreated.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemCreated.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemCreated.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemCreated.clone()
            assert clone.uuid != self.operatingSystemCreated.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemCreated.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemCreated = self.build_operatingSystemCreated(readOnly=True)
        assert lockedOperatingSystemCreated.unlock() == True
        assert lockedOperatingSystemCreated.instanceVersion == 2
        assert lockedOperatingSystemCreated.unlock() == False
        assert lockedOperatingSystemCreated.instanceVersion == 2
