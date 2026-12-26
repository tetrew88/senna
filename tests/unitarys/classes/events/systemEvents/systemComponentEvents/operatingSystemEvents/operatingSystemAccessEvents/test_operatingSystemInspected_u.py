"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemInspected import *

class Test_operatingSystemInspected_u(unittest.TestCase):
    """
        testing class of the OperatingSystemInspected

            attribute:
                operatingSystemInspected: class to test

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

    def build_operatingSystemInspected(self, readOnly: bool = False):
        return OperatingSystemInspected(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="operatingSystemInspected",
            event="operating system inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemInspected",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemInspected",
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
            self.operatingSystemInspected = self.build_operatingSystemInspected()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemInspected, OperatingSystemInspected)
        assert isinstance(self.operatingSystemInspected, OperatingSystemAccessEvent)
        assert isinstance(self.operatingSystemInspected, OperatingSystemEvent)
        assert isinstance(self.operatingSystemInspected, SystemComponentInspected)
        assert isinstance(self.operatingSystemInspected, SystemComponentAccessEvent)
        assert isinstance(self.operatingSystemInspected, SystemComponentEvent)
        assert isinstance(self.operatingSystemInspected, ClassAccessEvent)
        assert isinstance(self.operatingSystemInspected, ClassEvent)
        assert isinstance(self.operatingSystemInspected, Event)
        assert isinstance(self.operatingSystemInspected, MainClass)
        assert isinstance(self.operatingSystemInspected, Exception)

        assert self.operatingSystemInspected.id == 1
        assert self.operatingSystemInspected.accessorName == "test user"
        assert self.operatingSystemInspected.accessType == "read"
        assert self.operatingSystemInspected.targetOperatingSystemRelease == "11"
        assert self.operatingSystemInspected.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemInspected.targetComponentName == "test component"
        assert self.operatingSystemInspected.targetComponentType == "graphicCard"
        assert self.operatingSystemInspected.targetSystemId == 7
        assert self.operatingSystemInspected.targetId == 42
        assert self.operatingSystemInspected.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemInspected.targetClassName == "TestTarget"
        assert self.operatingSystemInspected.targetClassId == 10
        assert self.operatingSystemInspected.targetClassCode == 256
        assert self.operatingSystemInspected.eventType == "operatingSystemInspected"
        assert self.operatingSystemInspected.event == "operating system inspected"
        assert self.operatingSystemInspected.classType == "OperatingSystemInspected"
        assert self.operatingSystemInspected.className == "OperatingSystemInspected"
        assert self.operatingSystemInspected.isConform == True

    def test_creation(self):
        defaultOperatingSystemInspected = OperatingSystemInspected()
        assert defaultOperatingSystemInspected.id == 0
        assert defaultOperatingSystemInspected.readOnly == True
        assert defaultOperatingSystemInspected.accessorName == ""
        assert defaultOperatingSystemInspected.accessType == "inspect"
        assert defaultOperatingSystemInspected.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemInspected.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemInspected.targetComponentName == ""
        assert defaultOperatingSystemInspected.targetComponentType == ""
        assert defaultOperatingSystemInspected.targetSystemId == 0
        assert defaultOperatingSystemInspected.targetId == 0
        assert defaultOperatingSystemInspected.targetClassUuid == ""
        assert defaultOperatingSystemInspected.targetClassName == ""
        assert defaultOperatingSystemInspected.targetClassId == 0
        assert defaultOperatingSystemInspected.targetClassCode == 0
        assert defaultOperatingSystemInspected.eventType == "operatingSystemAccessEvent"
        assert defaultOperatingSystemInspected.event == "operating system inspected"
        assert defaultOperatingSystemInspected.eventCode == 0
        assert defaultOperatingSystemInspected.eventLevel == 0
        assert defaultOperatingSystemInspected.classType == "OperatingSystemInspected"
        assert defaultOperatingSystemInspected.className == "OperatingSystemInspected"
        assert defaultOperatingSystemInspected.isConform == True

        with self.assertRaises(OperatingSystemInspected):
            raise defaultOperatingSystemInspected
        with self.assertRaises(OperatingSystemAccessEvent):
            raise defaultOperatingSystemInspected
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemInspected
        with self.assertRaises(SystemComponentInspected):
            raise defaultOperatingSystemInspected
        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultOperatingSystemInspected
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemInspected
        with self.assertRaises(ClassAccessEvent):
            raise defaultOperatingSystemInspected
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemInspected
        with self.assertRaises(Event):
            raise defaultOperatingSystemInspected

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                OperatingSystemInspected(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemInspected.to_dict()
        createdOperatingSystemInspected = OperatingSystemInspected.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemInspected, OperatingSystemInspected)
        assert createdOperatingSystemInspected == self.operatingSystemInspected
        assert createdOperatingSystemInspected.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemInspected.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemInspected.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemInspected = OperatingSystemInspected.__init_from_json__(self.operatingSystemInspected.to_json())
        assert isinstance(createdOperatingSystemInspected, OperatingSystemInspected)
        assert createdOperatingSystemInspected == self.operatingSystemInspected

        with self.assertRaises(TypeError):
            OperatingSystemInspected.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemInspected.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemInspected = OperatingSystemInspected.__init_from_bytes__(self.operatingSystemInspected.to_bytes())
        assert isinstance(createdOperatingSystemInspected, OperatingSystemInspected)
        assert createdOperatingSystemInspected == self.operatingSystemInspected

        with self.assertRaises(TypeError):
            OperatingSystemInspected.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemInspected.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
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
            setattr(self.operatingSystemInspected, attributeName, newValue)
            assert getattr(self.operatingSystemInspected, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemInspected, attributeName, badValue)
            assert getattr(self.operatingSystemInspected, attributeName) == newValue

            self.operatingSystemInspected.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemInspected, attributeName, newValue)
            self.operatingSystemInspected.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemInspected.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
            value = getattr(self.operatingSystemInspected, attributeName)
            setattr(self.operatingSystemInspected, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemInspected, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemInspected.check_attributes_conformity() == False
            assert self.operatingSystemInspected.isConform == False
            assert str(self.operatingSystemInspected) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemInspected, f"_{attributeName}", value)
            assert getattr(self.operatingSystemInspected, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemInspected.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemInspected.set_target_from_instance(source) == True
        assert self.operatingSystemInspected.targetId == 55
        assert self.operatingSystemInspected.targetClassUuid == source.uuid
        assert self.operatingSystemInspected.targetClassName == source.className
        assert self.operatingSystemInspected.targetClassId == 12
        assert self.operatingSystemInspected.targetClassCode == 0x120
        assert self.operatingSystemInspected.targetComponentName == source.componentName
        assert self.operatingSystemInspected.targetComponentType == source.componentType
        assert self.operatingSystemInspected.targetSystemId == source.systemId
        assert self.operatingSystemInspected.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemInspected.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemInspected.set_target_from_instance(badSource) == False
        assert self.operatingSystemInspected.targetId == 55

        source._componentName = 123
        assert self.operatingSystemInspected.set_target_from_instance(source) == False

        self.operatingSystemInspected.lock()
        assert self.operatingSystemInspected.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemInspected.set_target_from_component(source) == True
        assert self.operatingSystemInspected.targetId == 55
        assert self.operatingSystemInspected.targetClassUuid == source.uuid
        assert self.operatingSystemInspected.targetClassName == source.className
        assert self.operatingSystemInspected.targetClassId == 12
        assert self.operatingSystemInspected.targetClassCode == 0x120
        assert self.operatingSystemInspected.targetComponentName == source.componentName
        assert self.operatingSystemInspected.targetComponentType == source.componentType
        assert self.operatingSystemInspected.targetSystemId == source.systemId
        assert self.operatingSystemInspected.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemInspected.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemInspected.set_target_from_component(badSource) == False
        assert self.operatingSystemInspected.targetId == 55

        source._componentName = 123
        assert self.operatingSystemInspected.set_target_from_component(source) == False

        self.operatingSystemInspected.lock()
        assert self.operatingSystemInspected.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemInspected.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.operatingSystemInspected.accessorName == "new user"
        assert self.operatingSystemInspected.accessType == "write"
        assert self.operatingSystemInspected.targetOperatingSystemRelease == "12"
        assert self.operatingSystemInspected.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemInspected.targetComponentName == "new component"
        assert self.operatingSystemInspected.targetComponentType == "soundCard"
        assert self.operatingSystemInspected.targetSystemId == 8
        assert self.operatingSystemInspected.targetId == 43
        assert self.operatingSystemInspected.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemInspected.targetClassName == "NewTarget"
        assert self.operatingSystemInspected.targetClassId == 11
        assert self.operatingSystemInspected.targetClassCode == 257
        assert self.operatingSystemInspected.description == "updated"

        assert self.operatingSystemInspected.update({"unknownKey": 1}) == False
        assert self.operatingSystemInspected.update("not_a_dict") == False
        assert self.operatingSystemInspected.update({"readOnly": True}) == True
        assert self.operatingSystemInspected.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemInspected.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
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
        assert data["checksum"] == self.operatingSystemInspected.checksum
        assert "checksum" not in self.operatingSystemInspected.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemInspected(readOnly=False)
        assert target.from_dict(self.operatingSystemInspected.to_dict()) == True
        assert target == self.operatingSystemInspected

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemInspected.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemInspected.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemInspected)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.operatingSystemInspected.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemInspected.uuid == "restored-uuid"
        assert self.operatingSystemInspected.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemInspected.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemInspected.checksum
        assert self.operatingSystemInspected.restore_identity({}) == False
        assert self.operatingSystemInspected.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemInspected.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemInspected.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemInspected.clone()
            assert clone.uuid != self.operatingSystemInspected.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemInspected.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemInspected = self.build_operatingSystemInspected(readOnly=True)
        assert lockedOperatingSystemInspected.unlock() == True
        assert lockedOperatingSystemInspected.instanceVersion == 2
        assert lockedOperatingSystemInspected.unlock() == False
        assert lockedOperatingSystemInspected.instanceVersion == 2
