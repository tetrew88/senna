"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.failedCheckOperatingSystemChecksum import *

class Test_failedCheckOperatingSystemChecksum_u(unittest.TestCase):
    """
        testing class of the FailedCheckOperatingSystemChecksum

            attribute:
                failedCheckOperatingSystemChecksum: class to test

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

    def build_failedCheckOperatingSystemChecksum(self, readOnly: bool = False):
        return FailedCheckOperatingSystemChecksum(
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
            eventType="failedCheckOperatingSystemChecksum",
            event="failed check operating system checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckOperatingSystemChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckOperatingSystemChecksum",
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
            self.failedCheckOperatingSystemChecksum = self.build_failedCheckOperatingSystemChecksum()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckOperatingSystemChecksum, FailedCheckOperatingSystemChecksum)
        assert isinstance(self.failedCheckOperatingSystemChecksum, OperatingSystemAccessError)
        assert isinstance(self.failedCheckOperatingSystemChecksum, OperatingSystemError)
        assert isinstance(self.failedCheckOperatingSystemChecksum, OperatingSystemEvent)
        assert isinstance(self.failedCheckOperatingSystemChecksum, FailedCheckSystemComponentChecksum)
        assert isinstance(self.failedCheckOperatingSystemChecksum, SystemComponentAccessError)
        assert isinstance(self.failedCheckOperatingSystemChecksum, SystemComponentError)
        assert isinstance(self.failedCheckOperatingSystemChecksum, SystemComponentEvent)
        assert isinstance(self.failedCheckOperatingSystemChecksum, ClassAccessError)
        assert isinstance(self.failedCheckOperatingSystemChecksum, ClassAccessEvent)
        assert isinstance(self.failedCheckOperatingSystemChecksum, ClassError)
        assert isinstance(self.failedCheckOperatingSystemChecksum, ClassEvent)
        assert isinstance(self.failedCheckOperatingSystemChecksum, Error)
        assert isinstance(self.failedCheckOperatingSystemChecksum, Event)
        assert isinstance(self.failedCheckOperatingSystemChecksum, MainClass)
        assert isinstance(self.failedCheckOperatingSystemChecksum, Exception)

        assert self.failedCheckOperatingSystemChecksum.id == 1
        assert self.failedCheckOperatingSystemChecksum.accessorName == "test user"
        assert self.failedCheckOperatingSystemChecksum.accessType == "read"
        assert self.failedCheckOperatingSystemChecksum.targetOperatingSystemRelease == "11"
        assert self.failedCheckOperatingSystemChecksum.targetOperatingSystemVersion == "10.0.26100"
        assert self.failedCheckOperatingSystemChecksum.targetComponentName == "test component"
        assert self.failedCheckOperatingSystemChecksum.targetComponentType == "graphicCard"
        assert self.failedCheckOperatingSystemChecksum.targetSystemId == 7
        assert self.failedCheckOperatingSystemChecksum.targetId == 42
        assert self.failedCheckOperatingSystemChecksum.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckOperatingSystemChecksum.targetClassName == "TestTarget"
        assert self.failedCheckOperatingSystemChecksum.targetClassId == 10
        assert self.failedCheckOperatingSystemChecksum.targetClassCode == 256
        assert self.failedCheckOperatingSystemChecksum.eventType == "failedCheckOperatingSystemChecksum"
        assert self.failedCheckOperatingSystemChecksum.event == "failed check operating system checksum"
        assert self.failedCheckOperatingSystemChecksum.classType == "FailedCheckOperatingSystemChecksum"
        assert self.failedCheckOperatingSystemChecksum.className == "FailedCheckOperatingSystemChecksum"
        assert self.failedCheckOperatingSystemChecksum.isConform == True

    def test_creation(self):
        defaultFailedCheckOperatingSystemChecksum = FailedCheckOperatingSystemChecksum()
        assert defaultFailedCheckOperatingSystemChecksum.id == 0
        assert defaultFailedCheckOperatingSystemChecksum.readOnly == True
        assert defaultFailedCheckOperatingSystemChecksum.accessorName == ""
        assert defaultFailedCheckOperatingSystemChecksum.accessType == "verify"
        assert defaultFailedCheckOperatingSystemChecksum.targetOperatingSystemRelease == ""
        assert defaultFailedCheckOperatingSystemChecksum.targetOperatingSystemVersion == ""
        assert defaultFailedCheckOperatingSystemChecksum.targetComponentName == ""
        assert defaultFailedCheckOperatingSystemChecksum.targetComponentType == ""
        assert defaultFailedCheckOperatingSystemChecksum.targetSystemId == 0
        assert defaultFailedCheckOperatingSystemChecksum.targetId == 0
        assert defaultFailedCheckOperatingSystemChecksum.targetClassUuid == ""
        assert defaultFailedCheckOperatingSystemChecksum.targetClassName == ""
        assert defaultFailedCheckOperatingSystemChecksum.targetClassId == 0
        assert defaultFailedCheckOperatingSystemChecksum.targetClassCode == 0
        assert defaultFailedCheckOperatingSystemChecksum.eventType == "operatingSystemAccessError"
        assert defaultFailedCheckOperatingSystemChecksum.event == "failed check operating system checksum"
        assert defaultFailedCheckOperatingSystemChecksum.eventCode == 500
        assert defaultFailedCheckOperatingSystemChecksum.eventLevel == 2
        assert defaultFailedCheckOperatingSystemChecksum.classType == "FailedCheckOperatingSystemChecksum"
        assert defaultFailedCheckOperatingSystemChecksum.className == "FailedCheckOperatingSystemChecksum"
        assert defaultFailedCheckOperatingSystemChecksum.isConform == True

        with self.assertRaises(FailedCheckOperatingSystemChecksum):
            raise defaultFailedCheckOperatingSystemChecksum
        with self.assertRaises(OperatingSystemAccessError):
            raise defaultFailedCheckOperatingSystemChecksum
        with self.assertRaises(OperatingSystemError):
            raise defaultFailedCheckOperatingSystemChecksum
        with self.assertRaises(OperatingSystemEvent):
            raise defaultFailedCheckOperatingSystemChecksum
        with self.assertRaises(FailedCheckSystemComponentChecksum):
            raise defaultFailedCheckOperatingSystemChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedCheckOperatingSystemChecksum
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckOperatingSystemChecksum
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckOperatingSystemChecksum
        with self.assertRaises(ClassAccessError):
            raise defaultFailedCheckOperatingSystemChecksum
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedCheckOperatingSystemChecksum
        with self.assertRaises(ClassError):
            raise defaultFailedCheckOperatingSystemChecksum
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckOperatingSystemChecksum
        with self.assertRaises(Error):
            raise defaultFailedCheckOperatingSystemChecksum
        with self.assertRaises(Event):
            raise defaultFailedCheckOperatingSystemChecksum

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
                FailedCheckOperatingSystemChecksum(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckOperatingSystemChecksum.to_dict()
        createdFailedCheckOperatingSystemChecksum = FailedCheckOperatingSystemChecksum.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckOperatingSystemChecksum, FailedCheckOperatingSystemChecksum)
        assert createdFailedCheckOperatingSystemChecksum == self.failedCheckOperatingSystemChecksum
        assert createdFailedCheckOperatingSystemChecksum.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckOperatingSystemChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckOperatingSystemChecksum.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckOperatingSystemChecksum = FailedCheckOperatingSystemChecksum.__init_from_json__(self.failedCheckOperatingSystemChecksum.to_json())
        assert isinstance(createdFailedCheckOperatingSystemChecksum, FailedCheckOperatingSystemChecksum)
        assert createdFailedCheckOperatingSystemChecksum == self.failedCheckOperatingSystemChecksum

        with self.assertRaises(TypeError):
            FailedCheckOperatingSystemChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckOperatingSystemChecksum.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckOperatingSystemChecksum = FailedCheckOperatingSystemChecksum.__init_from_bytes__(self.failedCheckOperatingSystemChecksum.to_bytes())
        assert isinstance(createdFailedCheckOperatingSystemChecksum, FailedCheckOperatingSystemChecksum)
        assert createdFailedCheckOperatingSystemChecksum == self.failedCheckOperatingSystemChecksum

        with self.assertRaises(TypeError):
            FailedCheckOperatingSystemChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckOperatingSystemChecksum.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedCheckOperatingSystemChecksum, attributeName, newValue)
            assert getattr(self.failedCheckOperatingSystemChecksum, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckOperatingSystemChecksum, attributeName, badValue)
            assert getattr(self.failedCheckOperatingSystemChecksum, attributeName) == newValue

            self.failedCheckOperatingSystemChecksum.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckOperatingSystemChecksum, attributeName, newValue)
            self.failedCheckOperatingSystemChecksum.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckOperatingSystemChecksum.check_attributes_conformity() == True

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
            value = getattr(self.failedCheckOperatingSystemChecksum, attributeName)
            setattr(self.failedCheckOperatingSystemChecksum, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckOperatingSystemChecksum, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckOperatingSystemChecksum.check_attributes_conformity() == False
            assert self.failedCheckOperatingSystemChecksum.isConform == False
            assert str(self.failedCheckOperatingSystemChecksum) == NOT_CONFORM_TEXT

            setattr(self.failedCheckOperatingSystemChecksum, f"_{attributeName}", value)
            assert getattr(self.failedCheckOperatingSystemChecksum, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckOperatingSystemChecksum.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckOperatingSystemChecksum.set_target_from_instance(source) == True
        assert self.failedCheckOperatingSystemChecksum.targetId == 55
        assert self.failedCheckOperatingSystemChecksum.targetClassUuid == source.uuid
        assert self.failedCheckOperatingSystemChecksum.targetClassName == source.className
        assert self.failedCheckOperatingSystemChecksum.targetClassId == 12
        assert self.failedCheckOperatingSystemChecksum.targetClassCode == 0x120
        assert self.failedCheckOperatingSystemChecksum.targetComponentName == source.componentName
        assert self.failedCheckOperatingSystemChecksum.targetComponentType == source.componentType
        assert self.failedCheckOperatingSystemChecksum.targetSystemId == source.systemId
        assert self.failedCheckOperatingSystemChecksum.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCheckOperatingSystemChecksum.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedCheckOperatingSystemChecksum.set_target_from_instance(badSource) == False
        assert self.failedCheckOperatingSystemChecksum.targetId == 55

        source._componentName = 123
        assert self.failedCheckOperatingSystemChecksum.set_target_from_instance(source) == False

        self.failedCheckOperatingSystemChecksum.lock()
        assert self.failedCheckOperatingSystemChecksum.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckOperatingSystemChecksum.set_target_from_component(source) == True
        assert self.failedCheckOperatingSystemChecksum.targetId == 55
        assert self.failedCheckOperatingSystemChecksum.targetClassUuid == source.uuid
        assert self.failedCheckOperatingSystemChecksum.targetClassName == source.className
        assert self.failedCheckOperatingSystemChecksum.targetClassId == 12
        assert self.failedCheckOperatingSystemChecksum.targetClassCode == 0x120
        assert self.failedCheckOperatingSystemChecksum.targetComponentName == source.componentName
        assert self.failedCheckOperatingSystemChecksum.targetComponentType == source.componentType
        assert self.failedCheckOperatingSystemChecksum.targetSystemId == source.systemId
        assert self.failedCheckOperatingSystemChecksum.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.failedCheckOperatingSystemChecksum.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.failedCheckOperatingSystemChecksum.set_target_from_component(badSource) == False
        assert self.failedCheckOperatingSystemChecksum.targetId == 55

        source._componentName = 123
        assert self.failedCheckOperatingSystemChecksum.set_target_from_component(source) == False

        self.failedCheckOperatingSystemChecksum.lock()
        assert self.failedCheckOperatingSystemChecksum.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckOperatingSystemChecksum.update({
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
        assert self.failedCheckOperatingSystemChecksum.accessorName == "new user"
        assert self.failedCheckOperatingSystemChecksum.accessType == "write"
        assert self.failedCheckOperatingSystemChecksum.targetOperatingSystemRelease == "12"
        assert self.failedCheckOperatingSystemChecksum.targetOperatingSystemVersion == "12.0.1"
        assert self.failedCheckOperatingSystemChecksum.targetComponentName == "new component"
        assert self.failedCheckOperatingSystemChecksum.targetComponentType == "soundCard"
        assert self.failedCheckOperatingSystemChecksum.targetSystemId == 8
        assert self.failedCheckOperatingSystemChecksum.targetId == 43
        assert self.failedCheckOperatingSystemChecksum.targetClassUuid == "new-target-uuid"
        assert self.failedCheckOperatingSystemChecksum.targetClassName == "NewTarget"
        assert self.failedCheckOperatingSystemChecksum.targetClassId == 11
        assert self.failedCheckOperatingSystemChecksum.targetClassCode == 257
        assert self.failedCheckOperatingSystemChecksum.description == "updated"

        assert self.failedCheckOperatingSystemChecksum.update({"unknownKey": 1}) == False
        assert self.failedCheckOperatingSystemChecksum.update("not_a_dict") == False
        assert self.failedCheckOperatingSystemChecksum.update({"readOnly": True}) == True
        assert self.failedCheckOperatingSystemChecksum.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckOperatingSystemChecksum.to_dict()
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
        assert data["checksum"] == self.failedCheckOperatingSystemChecksum.checksum
        assert "checksum" not in self.failedCheckOperatingSystemChecksum.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckOperatingSystemChecksum(readOnly=False)
        assert target.from_dict(self.failedCheckOperatingSystemChecksum.to_dict()) == True
        assert target == self.failedCheckOperatingSystemChecksum

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckOperatingSystemChecksum.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckOperatingSystemChecksum.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckOperatingSystemChecksum)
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
        assert self.failedCheckOperatingSystemChecksum.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckOperatingSystemChecksum.uuid == "restored-uuid"
        assert self.failedCheckOperatingSystemChecksum.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckOperatingSystemChecksum.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckOperatingSystemChecksum.checksum
        assert self.failedCheckOperatingSystemChecksum.restore_identity({}) == False
        assert self.failedCheckOperatingSystemChecksum.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckOperatingSystemChecksum.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckOperatingSystemChecksum.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckOperatingSystemChecksum.clone()
            assert clone.uuid != self.failedCheckOperatingSystemChecksum.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckOperatingSystemChecksum.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckOperatingSystemChecksum = self.build_failedCheckOperatingSystemChecksum(readOnly=True)
        assert lockedFailedCheckOperatingSystemChecksum.unlock() == True
        assert lockedFailedCheckOperatingSystemChecksum.instanceVersion == 2
        assert lockedFailedCheckOperatingSystemChecksum.unlock() == False
        assert lockedFailedCheckOperatingSystemChecksum.instanceVersion == 2
