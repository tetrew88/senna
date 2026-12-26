"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemChecksumVerified import *

class Test_operatingSystemChecksumVerified_u(unittest.TestCase):
    """
        testing class of the OperatingSystemChecksumVerified

            attribute:
                operatingSystemChecksumVerified: class to test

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

    def build_operatingSystemChecksumVerified(self, readOnly: bool = False):
        return OperatingSystemChecksumVerified(
            id=1,
            isValid=False,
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
            eventType="operatingSystemChecksumVerified",
            event="operating system checksum verified",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemChecksumVerified",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemChecksumVerified",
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
            self.operatingSystemChecksumVerified = self.build_operatingSystemChecksumVerified()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemChecksumVerified, OperatingSystemChecksumVerified)
        assert isinstance(self.operatingSystemChecksumVerified, OperatingSystemAccessEvent)
        assert isinstance(self.operatingSystemChecksumVerified, OperatingSystemEvent)
        assert isinstance(self.operatingSystemChecksumVerified, SystemComponentChecksumVerified)
        assert isinstance(self.operatingSystemChecksumVerified, SystemComponentAccessEvent)
        assert isinstance(self.operatingSystemChecksumVerified, SystemComponentEvent)
        assert isinstance(self.operatingSystemChecksumVerified, ClassAccessEvent)
        assert isinstance(self.operatingSystemChecksumVerified, ClassEvent)
        assert isinstance(self.operatingSystemChecksumVerified, Event)
        assert isinstance(self.operatingSystemChecksumVerified, MainClass)
        assert isinstance(self.operatingSystemChecksumVerified, Exception)

        assert self.operatingSystemChecksumVerified.id == 1
        assert self.operatingSystemChecksumVerified.isValid == False
        assert self.operatingSystemChecksumVerified.accessorName == "test user"
        assert self.operatingSystemChecksumVerified.accessType == "read"
        assert self.operatingSystemChecksumVerified.targetOperatingSystemRelease == "11"
        assert self.operatingSystemChecksumVerified.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemChecksumVerified.targetComponentName == "test component"
        assert self.operatingSystemChecksumVerified.targetComponentType == "graphicCard"
        assert self.operatingSystemChecksumVerified.targetSystemId == 7
        assert self.operatingSystemChecksumVerified.targetId == 42
        assert self.operatingSystemChecksumVerified.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemChecksumVerified.targetClassName == "TestTarget"
        assert self.operatingSystemChecksumVerified.targetClassId == 10
        assert self.operatingSystemChecksumVerified.targetClassCode == 256
        assert self.operatingSystemChecksumVerified.eventType == "operatingSystemChecksumVerified"
        assert self.operatingSystemChecksumVerified.event == "operating system checksum verified"
        assert self.operatingSystemChecksumVerified.classType == "OperatingSystemChecksumVerified"
        assert self.operatingSystemChecksumVerified.className == "OperatingSystemChecksumVerified"
        assert self.operatingSystemChecksumVerified.isConform == True

    def test_creation(self):
        defaultOperatingSystemChecksumVerified = OperatingSystemChecksumVerified()
        assert defaultOperatingSystemChecksumVerified.id == 0
        assert defaultOperatingSystemChecksumVerified.readOnly == True
        assert defaultOperatingSystemChecksumVerified.isValid == True
        assert defaultOperatingSystemChecksumVerified.accessorName == ""
        assert defaultOperatingSystemChecksumVerified.accessType == "verify"
        assert defaultOperatingSystemChecksumVerified.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemChecksumVerified.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemChecksumVerified.targetComponentName == ""
        assert defaultOperatingSystemChecksumVerified.targetComponentType == ""
        assert defaultOperatingSystemChecksumVerified.targetSystemId == 0
        assert defaultOperatingSystemChecksumVerified.targetId == 0
        assert defaultOperatingSystemChecksumVerified.targetClassUuid == ""
        assert defaultOperatingSystemChecksumVerified.targetClassName == ""
        assert defaultOperatingSystemChecksumVerified.targetClassId == 0
        assert defaultOperatingSystemChecksumVerified.targetClassCode == 0
        assert defaultOperatingSystemChecksumVerified.eventType == "operatingSystemAccessEvent"
        assert defaultOperatingSystemChecksumVerified.event == "operating system checksum verified"
        assert defaultOperatingSystemChecksumVerified.eventCode == 0
        assert defaultOperatingSystemChecksumVerified.eventLevel == 0
        assert defaultOperatingSystemChecksumVerified.classType == "OperatingSystemChecksumVerified"
        assert defaultOperatingSystemChecksumVerified.className == "OperatingSystemChecksumVerified"
        assert defaultOperatingSystemChecksumVerified.isConform == True

        with self.assertRaises(OperatingSystemChecksumVerified):
            raise defaultOperatingSystemChecksumVerified
        with self.assertRaises(OperatingSystemAccessEvent):
            raise defaultOperatingSystemChecksumVerified
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemChecksumVerified
        with self.assertRaises(SystemComponentChecksumVerified):
            raise defaultOperatingSystemChecksumVerified
        with self.assertRaises(SystemComponentAccessEvent):
            raise defaultOperatingSystemChecksumVerified
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemChecksumVerified
        with self.assertRaises(ClassAccessEvent):
            raise defaultOperatingSystemChecksumVerified
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemChecksumVerified
        with self.assertRaises(Event):
            raise defaultOperatingSystemChecksumVerified

        for attributeName, badValue in [
            ("isValid", "bad_bool"),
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
                OperatingSystemChecksumVerified(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemChecksumVerified.to_dict()
        createdOperatingSystemChecksumVerified = OperatingSystemChecksumVerified.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemChecksumVerified, OperatingSystemChecksumVerified)
        assert createdOperatingSystemChecksumVerified == self.operatingSystemChecksumVerified
        assert createdOperatingSystemChecksumVerified.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemChecksumVerified.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemChecksumVerified.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemChecksumVerified = OperatingSystemChecksumVerified.__init_from_json__(self.operatingSystemChecksumVerified.to_json())
        assert isinstance(createdOperatingSystemChecksumVerified, OperatingSystemChecksumVerified)
        assert createdOperatingSystemChecksumVerified == self.operatingSystemChecksumVerified

        with self.assertRaises(TypeError):
            OperatingSystemChecksumVerified.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemChecksumVerified.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemChecksumVerified = OperatingSystemChecksumVerified.__init_from_bytes__(self.operatingSystemChecksumVerified.to_bytes())
        assert isinstance(createdOperatingSystemChecksumVerified, OperatingSystemChecksumVerified)
        assert createdOperatingSystemChecksumVerified == self.operatingSystemChecksumVerified

        with self.assertRaises(TypeError):
            OperatingSystemChecksumVerified.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemChecksumVerified.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("isValid", True, "bad_bool"),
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
            setattr(self.operatingSystemChecksumVerified, attributeName, newValue)
            assert getattr(self.operatingSystemChecksumVerified, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemChecksumVerified, attributeName, badValue)
            assert getattr(self.operatingSystemChecksumVerified, attributeName) == newValue

            self.operatingSystemChecksumVerified.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemChecksumVerified, attributeName, newValue)
            self.operatingSystemChecksumVerified.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemChecksumVerified.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("isValid", "bad_bool"),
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
            value = getattr(self.operatingSystemChecksumVerified, attributeName)
            setattr(self.operatingSystemChecksumVerified, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemChecksumVerified, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemChecksumVerified.check_attributes_conformity() == False
            assert self.operatingSystemChecksumVerified.isConform == False
            assert str(self.operatingSystemChecksumVerified) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemChecksumVerified, f"_{attributeName}", value)
            assert getattr(self.operatingSystemChecksumVerified, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemChecksumVerified.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemChecksumVerified.set_target_from_instance(source) == True
        assert self.operatingSystemChecksumVerified.targetId == 55
        assert self.operatingSystemChecksumVerified.targetClassUuid == source.uuid
        assert self.operatingSystemChecksumVerified.targetClassName == source.className
        assert self.operatingSystemChecksumVerified.targetClassId == 12
        assert self.operatingSystemChecksumVerified.targetClassCode == 0x120
        assert self.operatingSystemChecksumVerified.targetComponentName == source.componentName
        assert self.operatingSystemChecksumVerified.targetComponentType == source.componentType
        assert self.operatingSystemChecksumVerified.targetSystemId == source.systemId
        assert self.operatingSystemChecksumVerified.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemChecksumVerified.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemChecksumVerified.set_target_from_instance(badSource) == False
        assert self.operatingSystemChecksumVerified.targetId == 55

        source._componentName = 123
        assert self.operatingSystemChecksumVerified.set_target_from_instance(source) == False

        self.operatingSystemChecksumVerified.lock()
        assert self.operatingSystemChecksumVerified.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemChecksumVerified.set_target_from_component(source) == True
        assert self.operatingSystemChecksumVerified.targetId == 55
        assert self.operatingSystemChecksumVerified.targetClassUuid == source.uuid
        assert self.operatingSystemChecksumVerified.targetClassName == source.className
        assert self.operatingSystemChecksumVerified.targetClassId == 12
        assert self.operatingSystemChecksumVerified.targetClassCode == 0x120
        assert self.operatingSystemChecksumVerified.targetComponentName == source.componentName
        assert self.operatingSystemChecksumVerified.targetComponentType == source.componentType
        assert self.operatingSystemChecksumVerified.targetSystemId == source.systemId
        assert self.operatingSystemChecksumVerified.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemChecksumVerified.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemChecksumVerified.set_target_from_component(badSource) == False
        assert self.operatingSystemChecksumVerified.targetId == 55

        source._componentName = 123
        assert self.operatingSystemChecksumVerified.set_target_from_component(source) == False

        self.operatingSystemChecksumVerified.lock()
        assert self.operatingSystemChecksumVerified.set_target_from_component(self.build_source()) == False

    """verify methods tests"""
    def test_verify_instance_checksum(self):
        source = self.build_source()
        assert self.operatingSystemChecksumVerified.verify_instance_checksum(source, source.checksum) == True
        assert self.operatingSystemChecksumVerified.isValid == True
        assert self.operatingSystemChecksumVerified.targetId == 55
        assert self.operatingSystemChecksumVerified.verify_instance_checksum(source, "bad checksum") == True
        assert self.operatingSystemChecksumVerified.isValid == False
        assert self.operatingSystemChecksumVerified.verify_instance_checksum(source, 123) == False
        assert self.operatingSystemChecksumVerified.verify_instance_checksum(SystemComponent(), "bad checksum") == False

        source._componentName = 123
        assert self.operatingSystemChecksumVerified.verify_instance_checksum(source, "bad checksum") == False

        self.operatingSystemChecksumVerified.lock()
        assert self.operatingSystemChecksumVerified.verify_instance_checksum(self.build_source(), "bad checksum") == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemChecksumVerified.update({
            "isValid": True,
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
        assert self.operatingSystemChecksumVerified.isValid == True
        assert self.operatingSystemChecksumVerified.accessorName == "new user"
        assert self.operatingSystemChecksumVerified.accessType == "write"
        assert self.operatingSystemChecksumVerified.targetOperatingSystemRelease == "12"
        assert self.operatingSystemChecksumVerified.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemChecksumVerified.targetComponentName == "new component"
        assert self.operatingSystemChecksumVerified.targetComponentType == "soundCard"
        assert self.operatingSystemChecksumVerified.targetSystemId == 8
        assert self.operatingSystemChecksumVerified.targetId == 43
        assert self.operatingSystemChecksumVerified.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemChecksumVerified.targetClassName == "NewTarget"
        assert self.operatingSystemChecksumVerified.targetClassId == 11
        assert self.operatingSystemChecksumVerified.targetClassCode == 257
        assert self.operatingSystemChecksumVerified.description == "updated"

        assert self.operatingSystemChecksumVerified.update({"unknownKey": 1}) == False
        assert self.operatingSystemChecksumVerified.update("not_a_dict") == False
        assert self.operatingSystemChecksumVerified.update({"readOnly": True}) == True
        assert self.operatingSystemChecksumVerified.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemChecksumVerified.to_dict()
        assert data["isValid"] == False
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
        assert data["checksum"] == self.operatingSystemChecksumVerified.checksum
        assert "checksum" not in self.operatingSystemChecksumVerified.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemChecksumVerified(readOnly=False)
        assert target.from_dict(self.operatingSystemChecksumVerified.to_dict()) == True
        assert target == self.operatingSystemChecksumVerified

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemChecksumVerified.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemChecksumVerified.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemChecksumVerified)
        assert "isValid: False" in text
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
        assert self.operatingSystemChecksumVerified.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemChecksumVerified.uuid == "restored-uuid"
        assert self.operatingSystemChecksumVerified.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemChecksumVerified.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemChecksumVerified.checksum
        assert self.operatingSystemChecksumVerified.restore_identity({}) == False
        assert self.operatingSystemChecksumVerified.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemChecksumVerified.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemChecksumVerified.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemChecksumVerified.clone()
            assert clone.uuid != self.operatingSystemChecksumVerified.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemChecksumVerified.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemChecksumVerified = self.build_operatingSystemChecksumVerified(readOnly=True)
        assert lockedOperatingSystemChecksumVerified.unlock() == True
        assert lockedOperatingSystemChecksumVerified.instanceVersion == 2
        assert lockedOperatingSystemChecksumVerified.unlock() == False
        assert lockedOperatingSystemChecksumVerified.instanceVersion == 2
