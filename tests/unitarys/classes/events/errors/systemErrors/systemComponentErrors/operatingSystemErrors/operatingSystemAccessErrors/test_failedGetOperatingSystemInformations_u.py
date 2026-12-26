"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedGetOperatingSystemInformations import *

class Test_failedGetOperatingSystemInformations_u(unittest.TestCase):
    """
        testing class of the FailedGetOperatingSystemInformations

            attribute:
                failedGetOperatingSystemInformations: class to test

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

    def build_failedGetOperatingSystemInformations(self, readOnly: bool = False):
        return FailedGetOperatingSystemInformations(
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
            eventType="failedGetOperatingSystemInformations",
            event="failed get operating system informations",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedGetOperatingSystemInformations",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedGetOperatingSystemInformations",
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
            self.failedGetOperatingSystemInformations = self.build_failedGetOperatingSystemInformations()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedGetOperatingSystemInformations, FailedGetOperatingSystemInformations)
        assert isinstance(self.failedGetOperatingSystemInformations, OperatingSystemAccessError)
        assert isinstance(self.failedGetOperatingSystemInformations, OperatingSystemError)
        assert isinstance(self.failedGetOperatingSystemInformations, OperatingSystemEvent)
        assert isinstance(self.failedGetOperatingSystemInformations, FailedGetSystemComponentInformations)
        assert isinstance(self.failedGetOperatingSystemInformations, SystemComponentAccessError)
        assert isinstance(self.failedGetOperatingSystemInformations, SystemComponentError)
        assert isinstance(self.failedGetOperatingSystemInformations, SystemComponentEvent)
        assert isinstance(self.failedGetOperatingSystemInformations, ClassAccessError)
        assert isinstance(self.failedGetOperatingSystemInformations, ClassAccessEvent)
        assert isinstance(self.failedGetOperatingSystemInformations, ClassError)
        assert isinstance(self.failedGetOperatingSystemInformations, ClassEvent)
        assert isinstance(self.failedGetOperatingSystemInformations, Error)
        assert isinstance(self.failedGetOperatingSystemInformations, Event)
        assert isinstance(self.failedGetOperatingSystemInformations, MainClass)
        assert isinstance(self.failedGetOperatingSystemInformations, Exception)

        assert self.failedGetOperatingSystemInformations.id == 1
        assert self.failedGetOperatingSystemInformations.accessorName == "test user"
        assert self.failedGetOperatingSystemInformations.accessType == "read"
        assert self.failedGetOperatingSystemInformations.targetOperatingSystemRelease == "11"
        assert self.failedGetOperatingSystemInformations.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedGetOperatingSystemInformations.targetComponentName == "test component"
        assert self.failedGetOperatingSystemInformations.targetComponentType == "graphicCard"
        assert self.failedGetOperatingSystemInformations.targetSystemId == 7
        assert self.failedGetOperatingSystemInformations.targetId == 42
        assert self.failedGetOperatingSystemInformations.targetClassUuid == "test-target-uuid-1234"
        assert self.failedGetOperatingSystemInformations.targetClassName == "TestTarget"
        assert self.failedGetOperatingSystemInformations.targetClassId == 10
        assert self.failedGetOperatingSystemInformations.targetClassCode == 256
        assert self.failedGetOperatingSystemInformations.eventType == "failedGetOperatingSystemInformations"
        assert self.failedGetOperatingSystemInformations.event == "failed get operating system informations"
        assert self.failedGetOperatingSystemInformations.classType == "FailedGetOperatingSystemInformations"
        assert self.failedGetOperatingSystemInformations.className == "FailedGetOperatingSystemInformations"
        assert self.failedGetOperatingSystemInformations.isConform == True

    def test_creation(self):
        defaultFailedGetOperatingSystemInformations = FailedGetOperatingSystemInformations()
        assert defaultFailedGetOperatingSystemInformations.id == 0
        assert defaultFailedGetOperatingSystemInformations.readOnly == True
        assert defaultFailedGetOperatingSystemInformations.accessorName == ""
        assert defaultFailedGetOperatingSystemInformations.accessType == "inspect"
        assert defaultFailedGetOperatingSystemInformations.targetOperatingSystemRelease == ""
        assert defaultFailedGetOperatingSystemInformations.targetOperatingSystemVersion == ""
        assert defaultFailedGetOperatingSystemInformations.targetComponentName == ""
        assert defaultFailedGetOperatingSystemInformations.targetComponentType == ""
        assert defaultFailedGetOperatingSystemInformations.targetSystemId == 0
        assert defaultFailedGetOperatingSystemInformations.targetId == 0
        assert defaultFailedGetOperatingSystemInformations.targetClassUuid == ""
        assert defaultFailedGetOperatingSystemInformations.targetClassName == ""
        assert defaultFailedGetOperatingSystemInformations.targetClassId == 0
        assert defaultFailedGetOperatingSystemInformations.targetClassCode == 0
        assert defaultFailedGetOperatingSystemInformations.eventType == "operatingSystemAccessError"
        assert defaultFailedGetOperatingSystemInformations.event == "failed get operating system informations"
        assert defaultFailedGetOperatingSystemInformations.eventCode == 500
        assert defaultFailedGetOperatingSystemInformations.eventLevel == 2
        assert defaultFailedGetOperatingSystemInformations.classType == "FailedGetOperatingSystemInformations"
        assert defaultFailedGetOperatingSystemInformations.className == "FailedGetOperatingSystemInformations"
        assert defaultFailedGetOperatingSystemInformations.isConform == True

        with self.assertRaises(FailedGetOperatingSystemInformations):
            raise defaultFailedGetOperatingSystemInformations
        with self.assertRaises(OperatingSystemAccessError):
            raise defaultFailedGetOperatingSystemInformations
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedGetOperatingSystemInformations
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedGetOperatingSystemInformations
        with self.assertRaises(FailedGetSystemComponentInformations):
            raise defaultFailedGetOperatingSystemInformations
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedGetOperatingSystemInformations
        with self.assertRaises(SystemComponentError):
            raise defaultFailedGetOperatingSystemInformations
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedGetOperatingSystemInformations
        with self.assertRaises(ClassAccessError):
            raise defaultFailedGetOperatingSystemInformations
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedGetOperatingSystemInformations
        with self.assertRaises(ClassError):
            raise defaultFailedGetOperatingSystemInformations
        with self.assertRaises(ClassEvent):
            raise defaultFailedGetOperatingSystemInformations
        with self.assertRaises(Error):
            raise defaultFailedGetOperatingSystemInformations
        with self.assertRaises(Event):
            raise defaultFailedGetOperatingSystemInformations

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
                FailedGetOperatingSystemInformations(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedGetOperatingSystemInformations.to_dict()
        createdFailedGetOperatingSystemInformations = FailedGetOperatingSystemInformations.__init_from_dict__(validDict)
        assert isinstance(createdFailedGetOperatingSystemInformations, FailedGetOperatingSystemInformations)
        assert createdFailedGetOperatingSystemInformations == self.failedGetOperatingSystemInformations
        assert createdFailedGetOperatingSystemInformations.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedGetOperatingSystemInformations.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetOperatingSystemInformations.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedGetOperatingSystemInformations = FailedGetOperatingSystemInformations.__init_from_json__(self.failedGetOperatingSystemInformations.to_json())
        assert isinstance(createdFailedGetOperatingSystemInformations, FailedGetOperatingSystemInformations)
        assert createdFailedGetOperatingSystemInformations == self.failedGetOperatingSystemInformations

        with self.assertRaises(TypeError):
            FailedGetOperatingSystemInformations.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetOperatingSystemInformations.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedGetOperatingSystemInformations = FailedGetOperatingSystemInformations.__init_from_bytes__(self.failedGetOperatingSystemInformations.to_bytes())
        assert isinstance(createdFailedGetOperatingSystemInformations, FailedGetOperatingSystemInformations)
        assert createdFailedGetOperatingSystemInformations == self.failedGetOperatingSystemInformations

        with self.assertRaises(TypeError):
            FailedGetOperatingSystemInformations.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetOperatingSystemInformations.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedGetOperatingSystemInformations, attributeName, newValue)
            assert getattr(self.failedGetOperatingSystemInformations, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetOperatingSystemInformations, attributeName, badValue)
            assert getattr(self.failedGetOperatingSystemInformations, attributeName) == newValue

            self.failedGetOperatingSystemInformations.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedGetOperatingSystemInformations, attributeName, newValue)
            self.failedGetOperatingSystemInformations.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedGetOperatingSystemInformations.check_attributes_conformity() == True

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
            value = getattr(self.failedGetOperatingSystemInformations, attributeName)
            setattr(self.failedGetOperatingSystemInformations, f"_{attributeName}", badValue)
            assert getattr(self.failedGetOperatingSystemInformations, f"check_{attributeName}_conformity")() == False
            assert self.failedGetOperatingSystemInformations.check_attributes_conformity() == False
            assert self.failedGetOperatingSystemInformations.isConform == False
            assert str(self.failedGetOperatingSystemInformations) == NOT_CONFORM_TEXT

            setattr(self.failedGetOperatingSystemInformations, f"_{attributeName}", value)
            assert getattr(self.failedGetOperatingSystemInformations, f"check_{attributeName}_conformity")() == True
            assert self.failedGetOperatingSystemInformations.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedGetOperatingSystemInformations.set_target_from_instance(source) == True
        assert self.failedGetOperatingSystemInformations.targetId == 55
        assert self.failedGetOperatingSystemInformations.targetClassUuid == source.uuid
        assert self.failedGetOperatingSystemInformations.targetClassName == source.className
        assert self.failedGetOperatingSystemInformations.targetClassId == 12
        assert self.failedGetOperatingSystemInformations.targetClassCode == 0x120
        assert self.failedGetOperatingSystemInformations.targetComponentName == source.componentName
        assert self.failedGetOperatingSystemInformations.targetComponentType == source.componentType
        assert self.failedGetOperatingSystemInformations.targetSystemId == source.systemId
        assert self.failedGetOperatingSystemInformations.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedGetOperatingSystemInformations.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedGetOperatingSystemInformations.set_target_from_instance(badSource) == False
        assert self.failedGetOperatingSystemInformations.targetId == 55

        source._componentName = 123
        assert self.failedGetOperatingSystemInformations.set_target_from_instance(source) == False

        self.failedGetOperatingSystemInformations.lock()
        assert self.failedGetOperatingSystemInformations.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedGetOperatingSystemInformations.set_target_from_component(source) == True
        assert self.failedGetOperatingSystemInformations.targetId == 55
        assert self.failedGetOperatingSystemInformations.targetClassUuid == source.uuid
        assert self.failedGetOperatingSystemInformations.targetClassName == source.className
        assert self.failedGetOperatingSystemInformations.targetClassId == 12
        assert self.failedGetOperatingSystemInformations.targetClassCode == 0x120
        assert self.failedGetOperatingSystemInformations.targetComponentName == source.componentName
        assert self.failedGetOperatingSystemInformations.targetComponentType == source.componentType
        assert self.failedGetOperatingSystemInformations.targetSystemId == source.systemId
        assert self.failedGetOperatingSystemInformations.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedGetOperatingSystemInformations.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedGetOperatingSystemInformations.set_target_from_component(badSource) == False
        assert self.failedGetOperatingSystemInformations.targetId == 55

        source._componentName = 123
        assert self.failedGetOperatingSystemInformations.set_target_from_component(source) == False

        self.failedGetOperatingSystemInformations.lock()
        assert self.failedGetOperatingSystemInformations.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedGetOperatingSystemInformations.update({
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
        assert self.failedGetOperatingSystemInformations.accessorName == "new user"
        assert self.failedGetOperatingSystemInformations.accessType == "write"
        assert self.failedGetOperatingSystemInformations.targetOperatingSystemRelease == "12"
        assert self.failedGetOperatingSystemInformations.targetOperatingSystemVersion == "12.0.1"
        assert self.failedGetOperatingSystemInformations.targetComponentName == "new component"
        assert self.failedGetOperatingSystemInformations.targetComponentType == "soundCard"
        assert self.failedGetOperatingSystemInformations.targetSystemId == 8
        assert self.failedGetOperatingSystemInformations.targetId == 43
        assert self.failedGetOperatingSystemInformations.targetClassUuid == "new-target-uuid"
        assert self.failedGetOperatingSystemInformations.targetClassName == "NewTarget"
        assert self.failedGetOperatingSystemInformations.targetClassId == 11
        assert self.failedGetOperatingSystemInformations.targetClassCode == 257
        assert self.failedGetOperatingSystemInformations.description == "updated"

        assert self.failedGetOperatingSystemInformations.update({"unknownKey": 1}) == False
        assert self.failedGetOperatingSystemInformations.update("not_a_dict") == False
        assert self.failedGetOperatingSystemInformations.update({"readOnly": True}) == True
        assert self.failedGetOperatingSystemInformations.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedGetOperatingSystemInformations.to_dict()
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
        assert data["checksum"] == self.failedGetOperatingSystemInformations.checksum
        assert "checksum" not in self.failedGetOperatingSystemInformations.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedGetOperatingSystemInformations(readOnly=False)
        assert target.from_dict(self.failedGetOperatingSystemInformations.to_dict()) == True
        assert target == self.failedGetOperatingSystemInformations

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedGetOperatingSystemInformations.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedGetOperatingSystemInformations.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedGetOperatingSystemInformations)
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
        assert self.failedGetOperatingSystemInformations.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedGetOperatingSystemInformations.uuid == "restored-uuid"
        assert self.failedGetOperatingSystemInformations.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedGetOperatingSystemInformations.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedGetOperatingSystemInformations.checksum
        assert self.failedGetOperatingSystemInformations.restore_identity({}) == False
        assert self.failedGetOperatingSystemInformations.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedGetOperatingSystemInformations.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedGetOperatingSystemInformations.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedGetOperatingSystemInformations.clone()
            assert clone.uuid != self.failedGetOperatingSystemInformations.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedGetOperatingSystemInformations.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedGetOperatingSystemInformations = self.build_failedGetOperatingSystemInformations(readOnly=True)
        assert lockedFailedGetOperatingSystemInformations.unlock() == True
        assert lockedFailedGetOperatingSystemInformations.instanceVersion == 2
        assert lockedFailedGetOperatingSystemInformations.unlock() == False
        assert lockedFailedGetOperatingSystemInformations.instanceVersion == 2
