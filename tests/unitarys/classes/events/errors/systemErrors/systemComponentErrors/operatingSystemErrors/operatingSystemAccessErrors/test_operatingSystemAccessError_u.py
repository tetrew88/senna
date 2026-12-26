"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.operatingSystemAccessError import *

class Test_operatingSystemAccessError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemAccessError

            attribute:
                operatingSystemAccessError: class to test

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

    def build_operatingSystemAccessError(self, readOnly: bool = False):
        return OperatingSystemAccessError(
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
            eventType="operatingSystemAccessError",
            event="operating system access error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemAccessError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemAccessError",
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
            self.operatingSystemAccessError = self.build_operatingSystemAccessError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemAccessError, OperatingSystemAccessError)
        assert isinstance(self.operatingSystemAccessError, OperatingSystemError)
        assert isinstance(self.operatingSystemAccessError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemAccessError, SystemComponentAccessError)
        assert isinstance(self.operatingSystemAccessError, SystemComponentError)
        assert isinstance(self.operatingSystemAccessError, SystemComponentEvent)
        assert isinstance(self.operatingSystemAccessError, ClassAccessError)
        assert isinstance(self.operatingSystemAccessError, ClassAccessEvent)
        assert isinstance(self.operatingSystemAccessError, ClassError)
        assert isinstance(self.operatingSystemAccessError, ClassEvent)
        assert isinstance(self.operatingSystemAccessError, Error)
        assert isinstance(self.operatingSystemAccessError, Event)
        assert isinstance(self.operatingSystemAccessError, MainClass)
        assert isinstance(self.operatingSystemAccessError, Exception)

        assert self.operatingSystemAccessError.id == 1
        assert self.operatingSystemAccessError.accessorName == "test user"
        assert self.operatingSystemAccessError.accessType == "read"
        assert self.operatingSystemAccessError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemAccessError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemAccessError.targetComponentName == "test component"
        assert self.operatingSystemAccessError.targetComponentType == "graphicCard"
        assert self.operatingSystemAccessError.targetSystemId == 7
        assert self.operatingSystemAccessError.targetId == 42
        assert self.operatingSystemAccessError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemAccessError.targetClassName == "TestTarget"
        assert self.operatingSystemAccessError.targetClassId == 10
        assert self.operatingSystemAccessError.targetClassCode == 256
        assert self.operatingSystemAccessError.eventType == "operatingSystemAccessError"
        assert self.operatingSystemAccessError.event == "operating system access error"
        assert self.operatingSystemAccessError.classType == "OperatingSystemAccessError"
        assert self.operatingSystemAccessError.className == "OperatingSystemAccessError"
        assert self.operatingSystemAccessError.isConform == True

    def test_creation(self):
        defaultOperatingSystemAccessError = OperatingSystemAccessError()
        assert defaultOperatingSystemAccessError.id == 0
        assert defaultOperatingSystemAccessError.readOnly == True
        assert defaultOperatingSystemAccessError.accessorName == ""
        assert defaultOperatingSystemAccessError.accessType == "read"
        assert defaultOperatingSystemAccessError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemAccessError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemAccessError.targetComponentName == ""
        assert defaultOperatingSystemAccessError.targetComponentType == ""
        assert defaultOperatingSystemAccessError.targetSystemId == 0
        assert defaultOperatingSystemAccessError.targetId == 0
        assert defaultOperatingSystemAccessError.targetClassUuid == ""
        assert defaultOperatingSystemAccessError.targetClassName == ""
        assert defaultOperatingSystemAccessError.targetClassId == 0
        assert defaultOperatingSystemAccessError.targetClassCode == 0
        assert defaultOperatingSystemAccessError.eventType == "operatingSystemAccessError"
        assert defaultOperatingSystemAccessError.event == "operating system access error"
        assert defaultOperatingSystemAccessError.eventCode == 403
        assert defaultOperatingSystemAccessError.eventLevel == 2
        assert defaultOperatingSystemAccessError.classType == "OperatingSystemAccessError"
        assert defaultOperatingSystemAccessError.className == "OperatingSystemAccessError"
        assert defaultOperatingSystemAccessError.isConform == True

        with self.assertRaises(OperatingSystemAccessError):
            raise defaultOperatingSystemAccessError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemAccessError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemAccessError
        with self.assertRaises(SystemComponentAccessError):
            raise defaultOperatingSystemAccessError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemAccessError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemAccessError
        with self.assertRaises(ClassAccessError):
            raise defaultOperatingSystemAccessError
        with self.assertRaises(ClassAccessEvent):
            raise defaultOperatingSystemAccessError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemAccessError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemAccessError
        with self.assertRaises(Error):
            raise defaultOperatingSystemAccessError
        with self.assertRaises(Event):
            raise defaultOperatingSystemAccessError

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
                OperatingSystemAccessError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemAccessError.to_dict()
        createdOperatingSystemAccessError = OperatingSystemAccessError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemAccessError, OperatingSystemAccessError)
        assert createdOperatingSystemAccessError == self.operatingSystemAccessError
        assert createdOperatingSystemAccessError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemAccessError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemAccessError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemAccessError = OperatingSystemAccessError.__init_from_json__(self.operatingSystemAccessError.to_json())
        assert isinstance(createdOperatingSystemAccessError, OperatingSystemAccessError)
        assert createdOperatingSystemAccessError == self.operatingSystemAccessError

        with self.assertRaises(TypeError):
            OperatingSystemAccessError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemAccessError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemAccessError = OperatingSystemAccessError.__init_from_bytes__(self.operatingSystemAccessError.to_bytes())
        assert isinstance(createdOperatingSystemAccessError, OperatingSystemAccessError)
        assert createdOperatingSystemAccessError == self.operatingSystemAccessError

        with self.assertRaises(TypeError):
            OperatingSystemAccessError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemAccessError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemAccessError, attributeName, newValue)
            assert getattr(self.operatingSystemAccessError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemAccessError, attributeName, badValue)
            assert getattr(self.operatingSystemAccessError, attributeName) == newValue

            self.operatingSystemAccessError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemAccessError, attributeName, newValue)
            self.operatingSystemAccessError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemAccessError.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemAccessError, attributeName)
            setattr(self.operatingSystemAccessError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemAccessError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemAccessError.check_attributes_conformity() == False
            assert self.operatingSystemAccessError.isConform == False
            assert str(self.operatingSystemAccessError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemAccessError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemAccessError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemAccessError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemAccessError.set_target_from_instance(source) == True
        assert self.operatingSystemAccessError.targetId == 55
        assert self.operatingSystemAccessError.targetClassUuid == source.uuid
        assert self.operatingSystemAccessError.targetClassName == source.className
        assert self.operatingSystemAccessError.targetClassId == 12
        assert self.operatingSystemAccessError.targetClassCode == 0x120
        assert self.operatingSystemAccessError.targetComponentName == source.componentName
        assert self.operatingSystemAccessError.targetComponentType == source.componentType
        assert self.operatingSystemAccessError.targetSystemId == source.systemId
        assert self.operatingSystemAccessError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemAccessError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemAccessError.set_target_from_instance(badSource) == False
        assert self.operatingSystemAccessError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemAccessError.set_target_from_instance(source) == False

        self.operatingSystemAccessError.lock()
        assert self.operatingSystemAccessError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemAccessError.set_target_from_component(source) == True
        assert self.operatingSystemAccessError.targetId == 55
        assert self.operatingSystemAccessError.targetClassUuid == source.uuid
        assert self.operatingSystemAccessError.targetClassName == source.className
        assert self.operatingSystemAccessError.targetClassId == 12
        assert self.operatingSystemAccessError.targetClassCode == 0x120
        assert self.operatingSystemAccessError.targetComponentName == source.componentName
        assert self.operatingSystemAccessError.targetComponentType == source.componentType
        assert self.operatingSystemAccessError.targetSystemId == source.systemId
        assert self.operatingSystemAccessError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemAccessError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemAccessError.set_target_from_component(badSource) == False
        assert self.operatingSystemAccessError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemAccessError.set_target_from_component(source) == False

        self.operatingSystemAccessError.lock()
        assert self.operatingSystemAccessError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemAccessError.update({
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
        assert self.operatingSystemAccessError.accessorName == "new user"
        assert self.operatingSystemAccessError.accessType == "write"
        assert self.operatingSystemAccessError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemAccessError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemAccessError.targetComponentName == "new component"
        assert self.operatingSystemAccessError.targetComponentType == "soundCard"
        assert self.operatingSystemAccessError.targetSystemId == 8
        assert self.operatingSystemAccessError.targetId == 43
        assert self.operatingSystemAccessError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemAccessError.targetClassName == "NewTarget"
        assert self.operatingSystemAccessError.targetClassId == 11
        assert self.operatingSystemAccessError.targetClassCode == 257
        assert self.operatingSystemAccessError.description == "updated"

        assert self.operatingSystemAccessError.update({"unknownKey": 1}) == False
        assert self.operatingSystemAccessError.update("not_a_dict") == False
        assert self.operatingSystemAccessError.update({"readOnly": True}) == True
        assert self.operatingSystemAccessError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemAccessError.to_dict()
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
        assert data["checksum"] == self.operatingSystemAccessError.checksum
        assert "checksum" not in self.operatingSystemAccessError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemAccessError(readOnly=False)
        assert target.from_dict(self.operatingSystemAccessError.to_dict()) == True
        assert target == self.operatingSystemAccessError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemAccessError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemAccessError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemAccessError)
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
        assert self.operatingSystemAccessError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemAccessError.uuid == "restored-uuid"
        assert self.operatingSystemAccessError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemAccessError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemAccessError.checksum
        assert self.operatingSystemAccessError.restore_identity({}) == False
        assert self.operatingSystemAccessError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemAccessError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemAccessError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemAccessError.clone()
            assert clone.uuid != self.operatingSystemAccessError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemAccessError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemAccessError = self.build_operatingSystemAccessError(readOnly=True)
        assert lockedOperatingSystemAccessError.unlock() == True
        assert lockedOperatingSystemAccessError.instanceVersion == 2
        assert lockedOperatingSystemAccessError.unlock() == False
        assert lockedOperatingSystemAccessError.instanceVersion == 2
