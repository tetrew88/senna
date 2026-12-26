"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.invalidOperatingSystemChecksum import *

class Test_invalidOperatingSystemChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidOperatingSystemChecksum

            attribute:
                invalidOperatingSystemChecksum: class to test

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
                verify_instance_checksum
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_invalidOperatingSystemChecksum(self, readOnly: bool = False):
        return InvalidOperatingSystemChecksum(
            id=1,
            expectedChecksum="aaaaaaaa",
            actualChecksum="bbbbbbbb",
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
            eventType="invalidOperatingSystemChecksum",
            event="invalid operating system checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="InvalidOperatingSystemChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="InvalidOperatingSystemChecksum",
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
            self.invalidOperatingSystemChecksum = self.build_invalidOperatingSystemChecksum()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.invalidOperatingSystemChecksum, InvalidOperatingSystemChecksum)
        assert isinstance(self.invalidOperatingSystemChecksum, OperatingSystemAccessError)
        assert isinstance(self.invalidOperatingSystemChecksum, OperatingSystemError)
        assert isinstance(self.invalidOperatingSystemChecksum, OperatingSystemEvent)
        assert isinstance(self.invalidOperatingSystemChecksum, InvalidSystemComponentChecksum)
        assert isinstance(self.invalidOperatingSystemChecksum, SystemComponentAccessError)
        assert isinstance(self.invalidOperatingSystemChecksum, SystemComponentError)
        assert isinstance(self.invalidOperatingSystemChecksum, SystemComponentEvent)
        assert isinstance(self.invalidOperatingSystemChecksum, ClassAccessError)
        assert isinstance(self.invalidOperatingSystemChecksum, ClassAccessEvent)
        assert isinstance(self.invalidOperatingSystemChecksum, ClassError)
        assert isinstance(self.invalidOperatingSystemChecksum, ClassEvent)
        assert isinstance(self.invalidOperatingSystemChecksum, Error)
        assert isinstance(self.invalidOperatingSystemChecksum, Event)
        assert isinstance(self.invalidOperatingSystemChecksum, MainClass)
        assert isinstance(self.invalidOperatingSystemChecksum, Exception)

        assert self.invalidOperatingSystemChecksum.id == 1
        assert self.invalidOperatingSystemChecksum.expectedChecksum == "aaaaaaaa"
        assert self.invalidOperatingSystemChecksum.actualChecksum == "bbbbbbbb"
        assert self.invalidOperatingSystemChecksum.accessorName == "test user"
        assert self.invalidOperatingSystemChecksum.accessType == "read"
        assert self.invalidOperatingSystemChecksum.targetOperatingSystemRelease == "11"
        assert self.invalidOperatingSystemChecksum.targetOperatingSystemVersion == "10.0.26100"
        assert self.invalidOperatingSystemChecksum.targetComponentName == "test component"
        assert self.invalidOperatingSystemChecksum.targetComponentType == "graphicCard"
        assert self.invalidOperatingSystemChecksum.targetSystemId == 7
        assert self.invalidOperatingSystemChecksum.targetId == 42
        assert self.invalidOperatingSystemChecksum.targetClassUuid == "test-target-uuid-1234"
        assert self.invalidOperatingSystemChecksum.targetClassName == "TestTarget"
        assert self.invalidOperatingSystemChecksum.targetClassId == 10
        assert self.invalidOperatingSystemChecksum.targetClassCode == 256
        assert self.invalidOperatingSystemChecksum.eventType == "invalidOperatingSystemChecksum"
        assert self.invalidOperatingSystemChecksum.event == "invalid operating system checksum"
        assert self.invalidOperatingSystemChecksum.classType == "InvalidOperatingSystemChecksum"
        assert self.invalidOperatingSystemChecksum.className == "InvalidOperatingSystemChecksum"
        assert self.invalidOperatingSystemChecksum.isConform == True

    def test_creation(self):
        defaultInvalidOperatingSystemChecksum = InvalidOperatingSystemChecksum()
        assert defaultInvalidOperatingSystemChecksum.id == 0
        assert defaultInvalidOperatingSystemChecksum.readOnly == True
        assert defaultInvalidOperatingSystemChecksum.expectedChecksum == ""
        assert defaultInvalidOperatingSystemChecksum.actualChecksum == ""
        assert defaultInvalidOperatingSystemChecksum.accessorName == ""
        assert defaultInvalidOperatingSystemChecksum.accessType == "verify"
        assert defaultInvalidOperatingSystemChecksum.targetOperatingSystemRelease == ""
        assert defaultInvalidOperatingSystemChecksum.targetOperatingSystemVersion == ""
        assert defaultInvalidOperatingSystemChecksum.targetComponentName == ""
        assert defaultInvalidOperatingSystemChecksum.targetComponentType == ""
        assert defaultInvalidOperatingSystemChecksum.targetSystemId == 0
        assert defaultInvalidOperatingSystemChecksum.targetId == 0
        assert defaultInvalidOperatingSystemChecksum.targetClassUuid == ""
        assert defaultInvalidOperatingSystemChecksum.targetClassName == ""
        assert defaultInvalidOperatingSystemChecksum.targetClassId == 0
        assert defaultInvalidOperatingSystemChecksum.targetClassCode == 0
        assert defaultInvalidOperatingSystemChecksum.eventType == "operatingSystemAccessError"
        assert defaultInvalidOperatingSystemChecksum.event == "invalid operating system checksum"
        assert defaultInvalidOperatingSystemChecksum.eventCode == 422
        assert defaultInvalidOperatingSystemChecksum.eventLevel == 3
        assert defaultInvalidOperatingSystemChecksum.classType == "InvalidOperatingSystemChecksum"
        assert defaultInvalidOperatingSystemChecksum.className == "InvalidOperatingSystemChecksum"
        assert defaultInvalidOperatingSystemChecksum.isConform == True

        with self.assertRaises(InvalidOperatingSystemChecksum):
            raise defaultInvalidOperatingSystemChecksum
        with self.assertRaises(OperatingSystemAccessError):
            raise defaultInvalidOperatingSystemChecksum
        with self.assertRaises(OperatingSystemError):
            raise defaultInvalidOperatingSystemChecksum
        with self.assertRaises(OperatingSystemEvent):
            raise defaultInvalidOperatingSystemChecksum
        with self.assertRaises(InvalidSystemComponentChecksum):
            raise defaultInvalidOperatingSystemChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise defaultInvalidOperatingSystemChecksum
        with self.assertRaises(SystemComponentError):
            raise defaultInvalidOperatingSystemChecksum
        with self.assertRaises(SystemComponentEvent):
            raise defaultInvalidOperatingSystemChecksum
        with self.assertRaises(ClassAccessError):
            raise defaultInvalidOperatingSystemChecksum
        with self.assertRaises(ClassAccessEvent):
            raise defaultInvalidOperatingSystemChecksum
        with self.assertRaises(ClassError):
            raise defaultInvalidOperatingSystemChecksum
        with self.assertRaises(ClassEvent):
            raise defaultInvalidOperatingSystemChecksum
        with self.assertRaises(Error):
            raise defaultInvalidOperatingSystemChecksum
        with self.assertRaises(Event):
            raise defaultInvalidOperatingSystemChecksum

        for attributeName, badValue in [
            ("expectedChecksum", 123),
            ("actualChecksum", 123),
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
                InvalidOperatingSystemChecksum(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.invalidOperatingSystemChecksum.to_dict()
        createdInvalidOperatingSystemChecksum = InvalidOperatingSystemChecksum.__init_from_dict__(validDict)
        assert isinstance(createdInvalidOperatingSystemChecksum, InvalidOperatingSystemChecksum)
        assert createdInvalidOperatingSystemChecksum == self.invalidOperatingSystemChecksum
        assert createdInvalidOperatingSystemChecksum.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            InvalidOperatingSystemChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidOperatingSystemChecksum.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdInvalidOperatingSystemChecksum = InvalidOperatingSystemChecksum.__init_from_json__(self.invalidOperatingSystemChecksum.to_json())
        assert isinstance(createdInvalidOperatingSystemChecksum, InvalidOperatingSystemChecksum)
        assert createdInvalidOperatingSystemChecksum == self.invalidOperatingSystemChecksum

        with self.assertRaises(TypeError):
            InvalidOperatingSystemChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidOperatingSystemChecksum.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdInvalidOperatingSystemChecksum = InvalidOperatingSystemChecksum.__init_from_bytes__(self.invalidOperatingSystemChecksum.to_bytes())
        assert isinstance(createdInvalidOperatingSystemChecksum, InvalidOperatingSystemChecksum)
        assert createdInvalidOperatingSystemChecksum == self.invalidOperatingSystemChecksum

        with self.assertRaises(TypeError):
            InvalidOperatingSystemChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidOperatingSystemChecksum.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("expectedChecksum", "cccccccc", 123),
            ("actualChecksum", "dddddddd", 123),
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
            setattr(self.invalidOperatingSystemChecksum, attributeName, newValue)
            assert getattr(self.invalidOperatingSystemChecksum, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidOperatingSystemChecksum, attributeName, badValue)
            assert getattr(self.invalidOperatingSystemChecksum, attributeName) == newValue

            self.invalidOperatingSystemChecksum.lock()
            with self.assertRaises(PermissionError):
                setattr(self.invalidOperatingSystemChecksum, attributeName, newValue)
            self.invalidOperatingSystemChecksum.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.invalidOperatingSystemChecksum.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("expectedChecksum", 123),
            ("actualChecksum", 123),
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
            value = getattr(self.invalidOperatingSystemChecksum, attributeName)
            setattr(self.invalidOperatingSystemChecksum, f"_{attributeName}", badValue)
            assert getattr(self.invalidOperatingSystemChecksum, f"check_{attributeName}_conformity")() == False
            assert self.invalidOperatingSystemChecksum.check_attributes_conformity() == False
            assert self.invalidOperatingSystemChecksum.isConform == False
            assert str(self.invalidOperatingSystemChecksum) == NOT_CONFORM_TEXT

            setattr(self.invalidOperatingSystemChecksum, f"_{attributeName}", value)
            assert getattr(self.invalidOperatingSystemChecksum, f"check_{attributeName}_conformity")() == True
            assert self.invalidOperatingSystemChecksum.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.invalidOperatingSystemChecksum.set_target_from_instance(source) == True
        assert self.invalidOperatingSystemChecksum.targetId == 55
        assert self.invalidOperatingSystemChecksum.targetClassUuid == source.uuid
        assert self.invalidOperatingSystemChecksum.targetClassName == source.className
        assert self.invalidOperatingSystemChecksum.targetClassId == 12
        assert self.invalidOperatingSystemChecksum.targetClassCode == 0x120
        assert self.invalidOperatingSystemChecksum.targetComponentName == source.componentName
        assert self.invalidOperatingSystemChecksum.targetComponentType == source.componentType
        assert self.invalidOperatingSystemChecksum.targetSystemId == source.systemId
        assert self.invalidOperatingSystemChecksum.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.invalidOperatingSystemChecksum.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.invalidOperatingSystemChecksum.set_target_from_instance(badSource) == False
        assert self.invalidOperatingSystemChecksum.targetId == 55

        source._componentName = 123
        assert self.invalidOperatingSystemChecksum.set_target_from_instance(source) == False

        self.invalidOperatingSystemChecksum.lock()
        assert self.invalidOperatingSystemChecksum.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.invalidOperatingSystemChecksum.set_target_from_component(source) == True
        assert self.invalidOperatingSystemChecksum.targetId == 55
        assert self.invalidOperatingSystemChecksum.targetClassUuid == source.uuid
        assert self.invalidOperatingSystemChecksum.targetClassName == source.className
        assert self.invalidOperatingSystemChecksum.targetClassId == 12
        assert self.invalidOperatingSystemChecksum.targetClassCode == 0x120
        assert self.invalidOperatingSystemChecksum.targetComponentName == source.componentName
        assert self.invalidOperatingSystemChecksum.targetComponentType == source.componentType
        assert self.invalidOperatingSystemChecksum.targetSystemId == source.systemId
        assert self.invalidOperatingSystemChecksum.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.invalidOperatingSystemChecksum.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.invalidOperatingSystemChecksum.set_target_from_component(badSource) == False
        assert self.invalidOperatingSystemChecksum.targetId == 55

        source._componentName = 123
        assert self.invalidOperatingSystemChecksum.set_target_from_component(source) == False

        self.invalidOperatingSystemChecksum.lock()
        assert self.invalidOperatingSystemChecksum.set_target_from_component(self.build_source()) == False

    """verify methods tests"""
    def test_verify_instance_checksum(self):
        source = self.build_source()
        assert self.invalidOperatingSystemChecksum.verify_instance_checksum(source, "bad checksum") == True
        assert self.invalidOperatingSystemChecksum.expectedChecksum == "bad checksum"
        assert self.invalidOperatingSystemChecksum.actualChecksum == source.checksum
        assert self.invalidOperatingSystemChecksum.targetId == 55

        # good checksum: there is no error to fill
        assert self.invalidOperatingSystemChecksum.verify_instance_checksum(source, source.checksum) == False
        assert self.invalidOperatingSystemChecksum.verify_instance_checksum(source, 123) == False
        assert self.invalidOperatingSystemChecksum.verify_instance_checksum(SystemComponent(), "bad checksum") == False

        source._componentName = 123
        assert self.invalidOperatingSystemChecksum.verify_instance_checksum(source, "bad checksum") == False

        self.invalidOperatingSystemChecksum.lock()
        assert self.invalidOperatingSystemChecksum.verify_instance_checksum(self.build_source(), "bad checksum") == False

    """update methods tests"""
    def test_update(self):
        assert self.invalidOperatingSystemChecksum.update({
            "expectedChecksum": "cccccccc",
            "actualChecksum": "dddddddd",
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
        assert self.invalidOperatingSystemChecksum.expectedChecksum == "cccccccc"
        assert self.invalidOperatingSystemChecksum.actualChecksum == "dddddddd"
        assert self.invalidOperatingSystemChecksum.accessorName == "new user"
        assert self.invalidOperatingSystemChecksum.accessType == "write"
        assert self.invalidOperatingSystemChecksum.targetOperatingSystemRelease == "12"
        assert self.invalidOperatingSystemChecksum.targetOperatingSystemVersion == "12.0.1"
        assert self.invalidOperatingSystemChecksum.targetComponentName == "new component"
        assert self.invalidOperatingSystemChecksum.targetComponentType == "soundCard"
        assert self.invalidOperatingSystemChecksum.targetSystemId == 8
        assert self.invalidOperatingSystemChecksum.targetId == 43
        assert self.invalidOperatingSystemChecksum.targetClassUuid == "new-target-uuid"
        assert self.invalidOperatingSystemChecksum.targetClassName == "NewTarget"
        assert self.invalidOperatingSystemChecksum.targetClassId == 11
        assert self.invalidOperatingSystemChecksum.targetClassCode == 257
        assert self.invalidOperatingSystemChecksum.description == "updated"

        assert self.invalidOperatingSystemChecksum.update({"unknownKey": 1}) == False
        assert self.invalidOperatingSystemChecksum.update("not_a_dict") == False
        assert self.invalidOperatingSystemChecksum.update({"readOnly": True}) == True
        assert self.invalidOperatingSystemChecksum.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.invalidOperatingSystemChecksum.to_dict()
        assert data["expectedChecksum"] == "aaaaaaaa"
        assert data["actualChecksum"] == "bbbbbbbb"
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
        assert data["checksum"] == self.invalidOperatingSystemChecksum.checksum
        assert "checksum" not in self.invalidOperatingSystemChecksum.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = InvalidOperatingSystemChecksum(readOnly=False)
        assert target.from_dict(self.invalidOperatingSystemChecksum.to_dict()) == True
        assert target == self.invalidOperatingSystemChecksum

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.invalidOperatingSystemChecksum.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.invalidOperatingSystemChecksum.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.invalidOperatingSystemChecksum)
        assert "expectedChecksum: aaaaaaaa" in text
        assert "actualChecksum: bbbbbbbb" in text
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
        assert self.invalidOperatingSystemChecksum.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.invalidOperatingSystemChecksum.uuid == "restored-uuid"
        assert self.invalidOperatingSystemChecksum.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.invalidOperatingSystemChecksum.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.invalidOperatingSystemChecksum.checksum
        assert self.invalidOperatingSystemChecksum.restore_identity({}) == False
        assert self.invalidOperatingSystemChecksum.checksum == checksum

        with self.assertRaises(TypeError):
            self.invalidOperatingSystemChecksum.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.invalidOperatingSystemChecksum.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.invalidOperatingSystemChecksum.clone()
            assert clone.uuid != self.invalidOperatingSystemChecksum.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.invalidOperatingSystemChecksum.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedInvalidOperatingSystemChecksum = self.build_invalidOperatingSystemChecksum(readOnly=True)
        assert lockedInvalidOperatingSystemChecksum.unlock() == True
        assert lockedInvalidOperatingSystemChecksum.instanceVersion == 2
        assert lockedInvalidOperatingSystemChecksum.unlock() == False
        assert lockedInvalidOperatingSystemChecksum.instanceVersion == 2
