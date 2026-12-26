"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedInspectOperatingSystem import *

class Test_failedInspectOperatingSystem_u(unittest.TestCase):
    """
        testing class of the FailedInspectOperatingSystem

            attribute:
                failedInspectOperatingSystem: class to test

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

    def build_failedInspectOperatingSystem(self, readOnly: bool = False):
        return FailedInspectOperatingSystem(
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
            eventType="failedInspectOperatingSystem",
            event="failed inspect operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedInspectOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedInspectOperatingSystem",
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
            self.failedInspectOperatingSystem = self.build_failedInspectOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedInspectOperatingSystem, FailedInspectOperatingSystem)
        assert isinstance(self.failedInspectOperatingSystem, OperatingSystemAccessError)
        assert isinstance(self.failedInspectOperatingSystem, OperatingSystemError)
        assert isinstance(self.failedInspectOperatingSystem, OperatingSystemEvent)
        assert isinstance(self.failedInspectOperatingSystem, FailedInspectSystemComponent)
        assert isinstance(self.failedInspectOperatingSystem, SystemComponentAccessError)
        assert isinstance(self.failedInspectOperatingSystem, SystemComponentError)
        assert isinstance(self.failedInspectOperatingSystem, SystemComponentEvent)
        assert isinstance(self.failedInspectOperatingSystem, ClassAccessError)
        assert isinstance(self.failedInspectOperatingSystem, ClassAccessEvent)
        assert isinstance(self.failedInspectOperatingSystem, ClassError)
        assert isinstance(self.failedInspectOperatingSystem, ClassEvent)
        assert isinstance(self.failedInspectOperatingSystem, Error)
        assert isinstance(self.failedInspectOperatingSystem, Event)
        assert isinstance(self.failedInspectOperatingSystem, MainClass)
        assert isinstance(self.failedInspectOperatingSystem, Exception)

        assert self.failedInspectOperatingSystem.id == 1
        assert self.failedInspectOperatingSystem.accessorName == "test user"
        assert self.failedInspectOperatingSystem.accessType == "read"
        assert self.failedInspectOperatingSystem.targetOperatingSystemRelease == "11"
        assert self.failedInspectOperatingSystem.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedInspectOperatingSystem.targetComponentName == "test component"
        assert self.failedInspectOperatingSystem.targetComponentType == "graphicCard"
        assert self.failedInspectOperatingSystem.targetSystemId == 7
        assert self.failedInspectOperatingSystem.targetId == 42
        assert self.failedInspectOperatingSystem.targetClassUuid == "test-target-uuid-1234"
        assert self.failedInspectOperatingSystem.targetClassName == "TestTarget"
        assert self.failedInspectOperatingSystem.targetClassId == 10
        assert self.failedInspectOperatingSystem.targetClassCode == 256
        assert self.failedInspectOperatingSystem.eventType == "failedInspectOperatingSystem"
        assert self.failedInspectOperatingSystem.event == "failed inspect operating system"
        assert self.failedInspectOperatingSystem.classType == "FailedInspectOperatingSystem"
        assert self.failedInspectOperatingSystem.className == "FailedInspectOperatingSystem"
        assert self.failedInspectOperatingSystem.isConform == True

    def test_creation(self):
        defaultFailedInspectOperatingSystem = FailedInspectOperatingSystem()
        assert defaultFailedInspectOperatingSystem.id == 0
        assert defaultFailedInspectOperatingSystem.readOnly == True
        assert defaultFailedInspectOperatingSystem.accessorName == ""
        assert defaultFailedInspectOperatingSystem.accessType == "inspect"
        assert defaultFailedInspectOperatingSystem.targetOperatingSystemRelease == ""
        assert defaultFailedInspectOperatingSystem.targetOperatingSystemVersion == ""
        assert defaultFailedInspectOperatingSystem.targetComponentName == ""
        assert defaultFailedInspectOperatingSystem.targetComponentType == ""
        assert defaultFailedInspectOperatingSystem.targetSystemId == 0
        assert defaultFailedInspectOperatingSystem.targetId == 0
        assert defaultFailedInspectOperatingSystem.targetClassUuid == ""
        assert defaultFailedInspectOperatingSystem.targetClassName == ""
        assert defaultFailedInspectOperatingSystem.targetClassId == 0
        assert defaultFailedInspectOperatingSystem.targetClassCode == 0
        assert defaultFailedInspectOperatingSystem.eventType == "operatingSystemAccessError"
        assert defaultFailedInspectOperatingSystem.event == "failed inspect operating system"
        assert defaultFailedInspectOperatingSystem.eventCode == 500
        assert defaultFailedInspectOperatingSystem.eventLevel == 2
        assert defaultFailedInspectOperatingSystem.classType == "FailedInspectOperatingSystem"
        assert defaultFailedInspectOperatingSystem.className == "FailedInspectOperatingSystem"
        assert defaultFailedInspectOperatingSystem.isConform == True

        with self.assertRaises(FailedInspectOperatingSystem):
            raise defaultFailedInspectOperatingSystem
        with self.assertRaises(OperatingSystemAccessError):
            raise defaultFailedInspectOperatingSystem
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedInspectOperatingSystem
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedInspectOperatingSystem
        with self.assertRaises(FailedInspectSystemComponent):
            raise defaultFailedInspectOperatingSystem
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedInspectOperatingSystem
        with self.assertRaises(SystemComponentError):
            raise defaultFailedInspectOperatingSystem
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedInspectOperatingSystem
        with self.assertRaises(ClassAccessError):
            raise defaultFailedInspectOperatingSystem
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedInspectOperatingSystem
        with self.assertRaises(ClassError):
            raise defaultFailedInspectOperatingSystem
        with self.assertRaises(ClassEvent):
            raise defaultFailedInspectOperatingSystem
        with self.assertRaises(Error):
            raise defaultFailedInspectOperatingSystem
        with self.assertRaises(Event):
            raise defaultFailedInspectOperatingSystem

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
                FailedInspectOperatingSystem(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedInspectOperatingSystem.to_dict()
        createdFailedInspectOperatingSystem = FailedInspectOperatingSystem.__init_from_dict__(validDict)
        assert isinstance(createdFailedInspectOperatingSystem, FailedInspectOperatingSystem)
        assert createdFailedInspectOperatingSystem == self.failedInspectOperatingSystem
        assert createdFailedInspectOperatingSystem.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedInspectOperatingSystem.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedInspectOperatingSystem.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedInspectOperatingSystem = FailedInspectOperatingSystem.__init_from_json__(self.failedInspectOperatingSystem.to_json())
        assert isinstance(createdFailedInspectOperatingSystem, FailedInspectOperatingSystem)
        assert createdFailedInspectOperatingSystem == self.failedInspectOperatingSystem

        with self.assertRaises(TypeError):
            FailedInspectOperatingSystem.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedInspectOperatingSystem.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedInspectOperatingSystem = FailedInspectOperatingSystem.__init_from_bytes__(self.failedInspectOperatingSystem.to_bytes())
        assert isinstance(createdFailedInspectOperatingSystem, FailedInspectOperatingSystem)
        assert createdFailedInspectOperatingSystem == self.failedInspectOperatingSystem

        with self.assertRaises(TypeError):
            FailedInspectOperatingSystem.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedInspectOperatingSystem.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedInspectOperatingSystem, attributeName, newValue)
            assert getattr(self.failedInspectOperatingSystem, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedInspectOperatingSystem, attributeName, badValue)
            assert getattr(self.failedInspectOperatingSystem, attributeName) == newValue

            self.failedInspectOperatingSystem.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedInspectOperatingSystem, attributeName, newValue)
            self.failedInspectOperatingSystem.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedInspectOperatingSystem.check_attributes_conformity() == True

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
            value = getattr(self.failedInspectOperatingSystem, attributeName)
            setattr(self.failedInspectOperatingSystem, f"_{attributeName}", badValue)
            assert getattr(self.failedInspectOperatingSystem, f"check_{attributeName}_conformity")() == False
            assert self.failedInspectOperatingSystem.check_attributes_conformity() == False
            assert self.failedInspectOperatingSystem.isConform == False
            assert str(self.failedInspectOperatingSystem) == NOT_CONFORM_TEXT

            setattr(self.failedInspectOperatingSystem, f"_{attributeName}", value)
            assert getattr(self.failedInspectOperatingSystem, f"check_{attributeName}_conformity")() == True
            assert self.failedInspectOperatingSystem.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedInspectOperatingSystem.set_target_from_instance(source) == True
        assert self.failedInspectOperatingSystem.targetId == 55
        assert self.failedInspectOperatingSystem.targetClassUuid == source.uuid
        assert self.failedInspectOperatingSystem.targetClassName == source.className
        assert self.failedInspectOperatingSystem.targetClassId == 12
        assert self.failedInspectOperatingSystem.targetClassCode == 0x120
        assert self.failedInspectOperatingSystem.targetComponentName == source.componentName
        assert self.failedInspectOperatingSystem.targetComponentType == source.componentType
        assert self.failedInspectOperatingSystem.targetSystemId == source.systemId
        assert self.failedInspectOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedInspectOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedInspectOperatingSystem.set_target_from_instance(badSource) == False
        assert self.failedInspectOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedInspectOperatingSystem.set_target_from_instance(source) == False

        self.failedInspectOperatingSystem.lock()
        assert self.failedInspectOperatingSystem.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedInspectOperatingSystem.set_target_from_component(source) == True
        assert self.failedInspectOperatingSystem.targetId == 55
        assert self.failedInspectOperatingSystem.targetClassUuid == source.uuid
        assert self.failedInspectOperatingSystem.targetClassName == source.className
        assert self.failedInspectOperatingSystem.targetClassId == 12
        assert self.failedInspectOperatingSystem.targetClassCode == 0x120
        assert self.failedInspectOperatingSystem.targetComponentName == source.componentName
        assert self.failedInspectOperatingSystem.targetComponentType == source.componentType
        assert self.failedInspectOperatingSystem.targetSystemId == source.systemId
        assert self.failedInspectOperatingSystem.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedInspectOperatingSystem.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedInspectOperatingSystem.set_target_from_component(badSource) == False
        assert self.failedInspectOperatingSystem.targetId == 55

        source._componentName = 123
        assert self.failedInspectOperatingSystem.set_target_from_component(source) == False

        self.failedInspectOperatingSystem.lock()
        assert self.failedInspectOperatingSystem.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedInspectOperatingSystem.update({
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
        assert self.failedInspectOperatingSystem.accessorName == "new user"
        assert self.failedInspectOperatingSystem.accessType == "write"
        assert self.failedInspectOperatingSystem.targetOperatingSystemRelease == "12"
        assert self.failedInspectOperatingSystem.targetOperatingSystemVersion == "12.0.1"
        assert self.failedInspectOperatingSystem.targetComponentName == "new component"
        assert self.failedInspectOperatingSystem.targetComponentType == "soundCard"
        assert self.failedInspectOperatingSystem.targetSystemId == 8
        assert self.failedInspectOperatingSystem.targetId == 43
        assert self.failedInspectOperatingSystem.targetClassUuid == "new-target-uuid"
        assert self.failedInspectOperatingSystem.targetClassName == "NewTarget"
        assert self.failedInspectOperatingSystem.targetClassId == 11
        assert self.failedInspectOperatingSystem.targetClassCode == 257
        assert self.failedInspectOperatingSystem.description == "updated"

        assert self.failedInspectOperatingSystem.update({"unknownKey": 1}) == False
        assert self.failedInspectOperatingSystem.update("not_a_dict") == False
        assert self.failedInspectOperatingSystem.update({"readOnly": True}) == True
        assert self.failedInspectOperatingSystem.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedInspectOperatingSystem.to_dict()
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
        assert data["checksum"] == self.failedInspectOperatingSystem.checksum
        assert "checksum" not in self.failedInspectOperatingSystem.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedInspectOperatingSystem(readOnly=False)
        assert target.from_dict(self.failedInspectOperatingSystem.to_dict()) == True
        assert target == self.failedInspectOperatingSystem

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedInspectOperatingSystem.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedInspectOperatingSystem.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedInspectOperatingSystem)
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
        assert self.failedInspectOperatingSystem.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedInspectOperatingSystem.uuid == "restored-uuid"
        assert self.failedInspectOperatingSystem.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedInspectOperatingSystem.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedInspectOperatingSystem.checksum
        assert self.failedInspectOperatingSystem.restore_identity({}) == False
        assert self.failedInspectOperatingSystem.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedInspectOperatingSystem.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedInspectOperatingSystem.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedInspectOperatingSystem.clone()
            assert clone.uuid != self.failedInspectOperatingSystem.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedInspectOperatingSystem.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedInspectOperatingSystem = self.build_failedInspectOperatingSystem(readOnly=True)
        assert lockedFailedInspectOperatingSystem.unlock() == True
        assert lockedFailedInspectOperatingSystem.instanceVersion == 2
        assert lockedFailedInspectOperatingSystem.unlock() == False
        assert lockedFailedInspectOperatingSystem.instanceVersion == 2
