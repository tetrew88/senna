"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemAccessErrors.operatingSystemAccessDenied import *

class Test_operatingSystemAccessDenied_u(unittest.TestCase):
    """
        testing class of the OperatingSystemAccessDenied

            attribute:
                operatingSystemAccessDenied: class to test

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

    def build_operatingSystemAccessDenied(self, readOnly: bool = False):
        return OperatingSystemAccessDenied(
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
            eventType="operatingSystemAccessDenied",
            event="operating system access denied",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemAccessDenied",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemAccessDenied",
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
            self.operatingSystemAccessDenied = self.build_operatingSystemAccessDenied()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemAccessDenied, OperatingSystemAccessDenied)
        assert isinstance(self.operatingSystemAccessDenied, OperatingSystemAccessError)
        assert isinstance(self.operatingSystemAccessDenied, OperatingSystemError)
        assert isinstance(self.operatingSystemAccessDenied, OperatingSystemEvent)
        assert isinstance(self.operatingSystemAccessDenied, SystemComponentAccessDenied)
        assert isinstance(self.operatingSystemAccessDenied, SystemComponentAccessError)
        assert isinstance(self.operatingSystemAccessDenied, SystemComponentError)
        assert isinstance(self.operatingSystemAccessDenied, SystemComponentEvent)
        assert isinstance(self.operatingSystemAccessDenied, ClassAccessError)
        assert isinstance(self.operatingSystemAccessDenied, ClassAccessEvent)
        assert isinstance(self.operatingSystemAccessDenied, ClassError)
        assert isinstance(self.operatingSystemAccessDenied, ClassEvent)
        assert isinstance(self.operatingSystemAccessDenied, Error)
        assert isinstance(self.operatingSystemAccessDenied, Event)
        assert isinstance(self.operatingSystemAccessDenied, MainClass)
        assert isinstance(self.operatingSystemAccessDenied, Exception)

        assert self.operatingSystemAccessDenied.id == 1
        assert self.operatingSystemAccessDenied.accessorName == "test user"
        assert self.operatingSystemAccessDenied.accessType == "read"
        assert self.operatingSystemAccessDenied.targetOperatingSystemRelease == "11"
        assert self.operatingSystemAccessDenied.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemAccessDenied.targetComponentName == "test component"
        assert self.operatingSystemAccessDenied.targetComponentType == "graphicCard"
        assert self.operatingSystemAccessDenied.targetSystemId == 7
        assert self.operatingSystemAccessDenied.targetId == 42
        assert self.operatingSystemAccessDenied.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemAccessDenied.targetClassName == "TestTarget"
        assert self.operatingSystemAccessDenied.targetClassId == 10
        assert self.operatingSystemAccessDenied.targetClassCode == 256
        assert self.operatingSystemAccessDenied.eventType == "operatingSystemAccessDenied"
        assert self.operatingSystemAccessDenied.event == "operating system access denied"
        assert self.operatingSystemAccessDenied.classType == "OperatingSystemAccessDenied"
        assert self.operatingSystemAccessDenied.className == "OperatingSystemAccessDenied"
        assert self.operatingSystemAccessDenied.isConform == True

    def test_creation(self):
        defaultOperatingSystemAccessDenied = OperatingSystemAccessDenied()
        assert defaultOperatingSystemAccessDenied.id == 0
        assert defaultOperatingSystemAccessDenied.readOnly == True
        assert defaultOperatingSystemAccessDenied.accessorName == ""
        assert defaultOperatingSystemAccessDenied.accessType == "read"
        assert defaultOperatingSystemAccessDenied.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemAccessDenied.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemAccessDenied.targetComponentName == ""
        assert defaultOperatingSystemAccessDenied.targetComponentType == ""
        assert defaultOperatingSystemAccessDenied.targetSystemId == 0
        assert defaultOperatingSystemAccessDenied.targetId == 0
        assert defaultOperatingSystemAccessDenied.targetClassUuid == ""
        assert defaultOperatingSystemAccessDenied.targetClassName == ""
        assert defaultOperatingSystemAccessDenied.targetClassId == 0
        assert defaultOperatingSystemAccessDenied.targetClassCode == 0
        assert defaultOperatingSystemAccessDenied.eventType == "operatingSystemAccessError"
        assert defaultOperatingSystemAccessDenied.event == "operating system access denied"
        assert defaultOperatingSystemAccessDenied.eventCode == 403
        assert defaultOperatingSystemAccessDenied.eventLevel == 3
        assert defaultOperatingSystemAccessDenied.classType == "OperatingSystemAccessDenied"
        assert defaultOperatingSystemAccessDenied.className == "OperatingSystemAccessDenied"
        assert defaultOperatingSystemAccessDenied.isConform == True

        with self.assertRaises(OperatingSystemAccessDenied):
            raise defaultOperatingSystemAccessDenied
        with self.assertRaises(OperatingSystemAccessError):
            raise defaultOperatingSystemAccessDenied
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemAccessDenied
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemAccessDenied
        with self.assertRaises(SystemComponentAccessDenied):
            raise defaultOperatingSystemAccessDenied
        with self.assertRaises(SystemComponentAccessError):
            raise defaultOperatingSystemAccessDenied
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemAccessDenied
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemAccessDenied
        with self.assertRaises(ClassAccessError):
            raise defaultOperatingSystemAccessDenied
        with self.assertRaises(ClassAccessEvent):
            raise defaultOperatingSystemAccessDenied
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemAccessDenied
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemAccessDenied
        with self.assertRaises(Error):
            raise defaultOperatingSystemAccessDenied
        with self.assertRaises(Event):
            raise defaultOperatingSystemAccessDenied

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
                OperatingSystemAccessDenied(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemAccessDenied.to_dict()
        createdOperatingSystemAccessDenied = OperatingSystemAccessDenied.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemAccessDenied, OperatingSystemAccessDenied)
        assert createdOperatingSystemAccessDenied == self.operatingSystemAccessDenied
        assert createdOperatingSystemAccessDenied.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemAccessDenied.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemAccessDenied.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemAccessDenied = OperatingSystemAccessDenied.__init_from_json__(self.operatingSystemAccessDenied.to_json())
        assert isinstance(createdOperatingSystemAccessDenied, OperatingSystemAccessDenied)
        assert createdOperatingSystemAccessDenied == self.operatingSystemAccessDenied

        with self.assertRaises(TypeError):
            OperatingSystemAccessDenied.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemAccessDenied.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemAccessDenied = OperatingSystemAccessDenied.__init_from_bytes__(self.operatingSystemAccessDenied.to_bytes())
        assert isinstance(createdOperatingSystemAccessDenied, OperatingSystemAccessDenied)
        assert createdOperatingSystemAccessDenied == self.operatingSystemAccessDenied

        with self.assertRaises(TypeError):
            OperatingSystemAccessDenied.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemAccessDenied.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemAccessDenied, attributeName, newValue)
            assert getattr(self.operatingSystemAccessDenied, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemAccessDenied, attributeName, badValue)
            assert getattr(self.operatingSystemAccessDenied, attributeName) == newValue

            self.operatingSystemAccessDenied.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemAccessDenied, attributeName, newValue)
            self.operatingSystemAccessDenied.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemAccessDenied.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemAccessDenied, attributeName)
            setattr(self.operatingSystemAccessDenied, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemAccessDenied, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemAccessDenied.check_attributes_conformity() == False
            assert self.operatingSystemAccessDenied.isConform == False
            assert str(self.operatingSystemAccessDenied) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemAccessDenied, f"_{attributeName}", value)
            assert getattr(self.operatingSystemAccessDenied, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemAccessDenied.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemAccessDenied.set_target_from_instance(source) == True
        assert self.operatingSystemAccessDenied.targetId == 55
        assert self.operatingSystemAccessDenied.targetClassUuid == source.uuid
        assert self.operatingSystemAccessDenied.targetClassName == source.className
        assert self.operatingSystemAccessDenied.targetClassId == 12
        assert self.operatingSystemAccessDenied.targetClassCode == 0x120
        assert self.operatingSystemAccessDenied.targetComponentName == source.componentName
        assert self.operatingSystemAccessDenied.targetComponentType == source.componentType
        assert self.operatingSystemAccessDenied.targetSystemId == source.systemId
        assert self.operatingSystemAccessDenied.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemAccessDenied.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemAccessDenied.set_target_from_instance(badSource) == False
        assert self.operatingSystemAccessDenied.targetId == 55

        source._componentName = 123
        assert self.operatingSystemAccessDenied.set_target_from_instance(source) == False

        self.operatingSystemAccessDenied.lock()
        assert self.operatingSystemAccessDenied.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemAccessDenied.set_target_from_component(source) == True
        assert self.operatingSystemAccessDenied.targetId == 55
        assert self.operatingSystemAccessDenied.targetClassUuid == source.uuid
        assert self.operatingSystemAccessDenied.targetClassName == source.className
        assert self.operatingSystemAccessDenied.targetClassId == 12
        assert self.operatingSystemAccessDenied.targetClassCode == 0x120
        assert self.operatingSystemAccessDenied.targetComponentName == source.componentName
        assert self.operatingSystemAccessDenied.targetComponentType == source.componentType
        assert self.operatingSystemAccessDenied.targetSystemId == source.systemId
        assert self.operatingSystemAccessDenied.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemAccessDenied.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemAccessDenied.set_target_from_component(badSource) == False
        assert self.operatingSystemAccessDenied.targetId == 55

        source._componentName = 123
        assert self.operatingSystemAccessDenied.set_target_from_component(source) == False

        self.operatingSystemAccessDenied.lock()
        assert self.operatingSystemAccessDenied.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemAccessDenied.update({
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
        assert self.operatingSystemAccessDenied.accessorName == "new user"
        assert self.operatingSystemAccessDenied.accessType == "write"
        assert self.operatingSystemAccessDenied.targetOperatingSystemRelease == "12"
        assert self.operatingSystemAccessDenied.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemAccessDenied.targetComponentName == "new component"
        assert self.operatingSystemAccessDenied.targetComponentType == "soundCard"
        assert self.operatingSystemAccessDenied.targetSystemId == 8
        assert self.operatingSystemAccessDenied.targetId == 43
        assert self.operatingSystemAccessDenied.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemAccessDenied.targetClassName == "NewTarget"
        assert self.operatingSystemAccessDenied.targetClassId == 11
        assert self.operatingSystemAccessDenied.targetClassCode == 257
        assert self.operatingSystemAccessDenied.description == "updated"

        assert self.operatingSystemAccessDenied.update({"unknownKey": 1}) == False
        assert self.operatingSystemAccessDenied.update("not_a_dict") == False
        assert self.operatingSystemAccessDenied.update({"readOnly": True}) == True
        assert self.operatingSystemAccessDenied.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemAccessDenied.to_dict()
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
        assert data["checksum"] == self.operatingSystemAccessDenied.checksum
        assert "checksum" not in self.operatingSystemAccessDenied.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemAccessDenied(readOnly=False)
        assert target.from_dict(self.operatingSystemAccessDenied.to_dict()) == True
        assert target == self.operatingSystemAccessDenied

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemAccessDenied.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemAccessDenied.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemAccessDenied)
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
        assert self.operatingSystemAccessDenied.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemAccessDenied.uuid == "restored-uuid"
        assert self.operatingSystemAccessDenied.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemAccessDenied.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemAccessDenied.checksum
        assert self.operatingSystemAccessDenied.restore_identity({}) == False
        assert self.operatingSystemAccessDenied.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemAccessDenied.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemAccessDenied.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemAccessDenied.clone()
            assert clone.uuid != self.operatingSystemAccessDenied.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemAccessDenied.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemAccessDenied = self.build_operatingSystemAccessDenied(readOnly=True)
        assert lockedOperatingSystemAccessDenied.unlock() == True
        assert lockedOperatingSystemAccessDenied.instanceVersion == 2
        assert lockedOperatingSystemAccessDenied.unlock() == False
        assert lockedOperatingSystemAccessDenied.instanceVersion == 2
