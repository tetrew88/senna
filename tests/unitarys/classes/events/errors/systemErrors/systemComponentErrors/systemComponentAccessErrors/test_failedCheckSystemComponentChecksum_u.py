"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedCheckSystemComponentChecksum import *

class Test_failedCheckSystemComponentChecksum_u(unittest.TestCase):
    """
        testing class of the FailedCheckSystemComponentChecksum

            attribute:
                failedCheckSystemComponentChecksum: class to test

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

    def build_failedCheckSystemComponentChecksum(self, readOnly: bool = False):
        return FailedCheckSystemComponentChecksum(
            id=1,
            accessorName="test user",
            accessType="read",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedCheckSystemComponentChecksum",
            event="failed check system component checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemComponentChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemComponentChecksum",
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
            self.failedCheckSystemComponentChecksum = self.build_failedCheckSystemComponentChecksum()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedCheckSystemComponentChecksum, FailedCheckSystemComponentChecksum)
        assert isinstance(self.failedCheckSystemComponentChecksum, SystemComponentAccessError)
        assert isinstance(self.failedCheckSystemComponentChecksum, SystemComponentError)
        assert isinstance(self.failedCheckSystemComponentChecksum, SystemComponentEvent)
        assert isinstance(self.failedCheckSystemComponentChecksum, ClassAccessError)
        assert isinstance(self.failedCheckSystemComponentChecksum, ClassAccessEvent)
        assert isinstance(self.failedCheckSystemComponentChecksum, ClassError)
        assert isinstance(self.failedCheckSystemComponentChecksum, ClassEvent)
        assert isinstance(self.failedCheckSystemComponentChecksum, Error)
        assert isinstance(self.failedCheckSystemComponentChecksum, Event)
        assert isinstance(self.failedCheckSystemComponentChecksum, MainClass)
        assert isinstance(self.failedCheckSystemComponentChecksum, Exception)

        assert self.failedCheckSystemComponentChecksum.id == 1
        assert self.failedCheckSystemComponentChecksum.accessorName == "test user"
        assert self.failedCheckSystemComponentChecksum.accessType == "read"
        assert self.failedCheckSystemComponentChecksum.targetComponentName == "test component"
        assert self.failedCheckSystemComponentChecksum.targetComponentType == "graphicCard"
        assert self.failedCheckSystemComponentChecksum.targetSystemId == 7
        assert self.failedCheckSystemComponentChecksum.targetId == 42
        assert self.failedCheckSystemComponentChecksum.targetClassUuid == "test-target-uuid-1234"
        assert self.failedCheckSystemComponentChecksum.targetClassName == "TestTarget"
        assert self.failedCheckSystemComponentChecksum.targetClassId == 10
        assert self.failedCheckSystemComponentChecksum.targetClassCode == 256
        assert self.failedCheckSystemComponentChecksum.eventType == "failedCheckSystemComponentChecksum"
        assert self.failedCheckSystemComponentChecksum.event == "failed check system component checksum"
        assert self.failedCheckSystemComponentChecksum.classType == "FailedCheckSystemComponentChecksum"
        assert self.failedCheckSystemComponentChecksum.className == "FailedCheckSystemComponentChecksum"
        assert self.failedCheckSystemComponentChecksum.isConform == True

    def test_creation(self):
        defaultFailedCheckSystemComponentChecksum = FailedCheckSystemComponentChecksum()
        assert defaultFailedCheckSystemComponentChecksum.id == 0
        assert defaultFailedCheckSystemComponentChecksum.readOnly == True
        assert defaultFailedCheckSystemComponentChecksum.accessorName == ""
        assert defaultFailedCheckSystemComponentChecksum.accessType == "verify"
        assert defaultFailedCheckSystemComponentChecksum.targetComponentName == ""
        assert defaultFailedCheckSystemComponentChecksum.targetComponentType == ""
        assert defaultFailedCheckSystemComponentChecksum.targetSystemId == 0
        assert defaultFailedCheckSystemComponentChecksum.targetId == 0
        assert defaultFailedCheckSystemComponentChecksum.targetClassUuid == ""
        assert defaultFailedCheckSystemComponentChecksum.targetClassName == ""
        assert defaultFailedCheckSystemComponentChecksum.targetClassId == 0
        assert defaultFailedCheckSystemComponentChecksum.targetClassCode == 0
        assert defaultFailedCheckSystemComponentChecksum.eventType == "systemComponentAccessError"
        assert defaultFailedCheckSystemComponentChecksum.event == "failed check system component checksum"
        assert defaultFailedCheckSystemComponentChecksum.eventCode == 500
        assert defaultFailedCheckSystemComponentChecksum.eventLevel == 2
        assert defaultFailedCheckSystemComponentChecksum.classType == "FailedCheckSystemComponentChecksum"
        assert defaultFailedCheckSystemComponentChecksum.className == "FailedCheckSystemComponentChecksum"
        assert defaultFailedCheckSystemComponentChecksum.isConform == True

        with self.assertRaises(FailedCheckSystemComponentChecksum):
            raise defaultFailedCheckSystemComponentChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedCheckSystemComponentChecksum
        with self.assertRaises(SystemComponentError):
            raise defaultFailedCheckSystemComponentChecksum
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedCheckSystemComponentChecksum
        with self.assertRaises(ClassAccessError):
            raise defaultFailedCheckSystemComponentChecksum
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedCheckSystemComponentChecksum
        with self.assertRaises(ClassError):
            raise defaultFailedCheckSystemComponentChecksum
        with self.assertRaises(ClassEvent):
            raise defaultFailedCheckSystemComponentChecksum
        with self.assertRaises(Error):
            raise defaultFailedCheckSystemComponentChecksum
        with self.assertRaises(Event):
            raise defaultFailedCheckSystemComponentChecksum

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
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
                FailedCheckSystemComponentChecksum(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedCheckSystemComponentChecksum.to_dict()
        createdFailedCheckSystemComponentChecksum = FailedCheckSystemComponentChecksum.__init_from_dict__(validDict)
        assert isinstance(createdFailedCheckSystemComponentChecksum, FailedCheckSystemComponentChecksum)
        assert createdFailedCheckSystemComponentChecksum == self.failedCheckSystemComponentChecksum
        assert createdFailedCheckSystemComponentChecksum.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedCheckSystemComponentChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemComponentChecksum.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedCheckSystemComponentChecksum = FailedCheckSystemComponentChecksum.__init_from_json__(self.failedCheckSystemComponentChecksum.to_json())
        assert isinstance(createdFailedCheckSystemComponentChecksum, FailedCheckSystemComponentChecksum)
        assert createdFailedCheckSystemComponentChecksum == self.failedCheckSystemComponentChecksum

        with self.assertRaises(TypeError):
            FailedCheckSystemComponentChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemComponentChecksum.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedCheckSystemComponentChecksum = FailedCheckSystemComponentChecksum.__init_from_bytes__(self.failedCheckSystemComponentChecksum.to_bytes())
        assert isinstance(createdFailedCheckSystemComponentChecksum, FailedCheckSystemComponentChecksum)
        assert createdFailedCheckSystemComponentChecksum == self.failedCheckSystemComponentChecksum

        with self.assertRaises(TypeError):
            FailedCheckSystemComponentChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedCheckSystemComponentChecksum.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("accessorName", "new user", 123),
            ("accessType", "write", 123),
            ("targetComponentName", "new component", 123),
            ("targetComponentType", "soundCard", 123),
            ("targetSystemId", 8, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedCheckSystemComponentChecksum, attributeName, newValue)
            assert getattr(self.failedCheckSystemComponentChecksum, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedCheckSystemComponentChecksum, attributeName, badValue)
            assert getattr(self.failedCheckSystemComponentChecksum, attributeName) == newValue

            self.failedCheckSystemComponentChecksum.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckSystemComponentChecksum, attributeName, newValue)
            self.failedCheckSystemComponentChecksum.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedCheckSystemComponentChecksum.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("accessorName", 123),
            ("accessType", 123),
            ("targetComponentName", 123),
            ("targetComponentType", 123),
            ("targetSystemId", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedCheckSystemComponentChecksum, attributeName)
            setattr(self.failedCheckSystemComponentChecksum, f"_{attributeName}", badValue)
            assert getattr(self.failedCheckSystemComponentChecksum, f"check_{attributeName}_conformity")() == False
            assert self.failedCheckSystemComponentChecksum.check_attributes_conformity() == False
            assert self.failedCheckSystemComponentChecksum.isConform == False
            assert str(self.failedCheckSystemComponentChecksum) == NOT_CONFORM_TEXT

            setattr(self.failedCheckSystemComponentChecksum, f"_{attributeName}", value)
            assert getattr(self.failedCheckSystemComponentChecksum, f"check_{attributeName}_conformity")() == True
            assert self.failedCheckSystemComponentChecksum.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedCheckSystemComponentChecksum.set_target_from_instance(source) == True
        assert self.failedCheckSystemComponentChecksum.targetId == 55
        assert self.failedCheckSystemComponentChecksum.targetClassUuid == source.uuid
        assert self.failedCheckSystemComponentChecksum.targetClassName == source.className
        assert self.failedCheckSystemComponentChecksum.targetClassId == 12
        assert self.failedCheckSystemComponentChecksum.targetClassCode == 0x120
        assert self.failedCheckSystemComponentChecksum.targetComponentName == source.componentName
        assert self.failedCheckSystemComponentChecksum.targetComponentType == source.componentType
        assert self.failedCheckSystemComponentChecksum.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedCheckSystemComponentChecksum.set_target_from_instance(badSource) == False
        assert self.failedCheckSystemComponentChecksum.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemComponentChecksum.set_target_from_instance(source) == False

        self.failedCheckSystemComponentChecksum.lock()
        assert self.failedCheckSystemComponentChecksum.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedCheckSystemComponentChecksum.set_target_from_component(source) == True
        assert self.failedCheckSystemComponentChecksum.targetId == 55
        assert self.failedCheckSystemComponentChecksum.targetClassUuid == source.uuid
        assert self.failedCheckSystemComponentChecksum.targetClassName == source.className
        assert self.failedCheckSystemComponentChecksum.targetClassId == 12
        assert self.failedCheckSystemComponentChecksum.targetClassCode == 0x120
        assert self.failedCheckSystemComponentChecksum.targetComponentName == source.componentName
        assert self.failedCheckSystemComponentChecksum.targetComponentType == source.componentType
        assert self.failedCheckSystemComponentChecksum.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedCheckSystemComponentChecksum.set_target_from_component(badSource) == False
        assert self.failedCheckSystemComponentChecksum.targetId == 55

        source._componentName = 123
        assert self.failedCheckSystemComponentChecksum.set_target_from_component(source) == False

        self.failedCheckSystemComponentChecksum.lock()
        assert self.failedCheckSystemComponentChecksum.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedCheckSystemComponentChecksum.update({
            "accessorName": "new user",
            "accessType": "write",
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
        assert self.failedCheckSystemComponentChecksum.accessorName == "new user"
        assert self.failedCheckSystemComponentChecksum.accessType == "write"
        assert self.failedCheckSystemComponentChecksum.targetComponentName == "new component"
        assert self.failedCheckSystemComponentChecksum.targetComponentType == "soundCard"
        assert self.failedCheckSystemComponentChecksum.targetSystemId == 8
        assert self.failedCheckSystemComponentChecksum.targetId == 43
        assert self.failedCheckSystemComponentChecksum.targetClassUuid == "new-target-uuid"
        assert self.failedCheckSystemComponentChecksum.targetClassName == "NewTarget"
        assert self.failedCheckSystemComponentChecksum.targetClassId == 11
        assert self.failedCheckSystemComponentChecksum.targetClassCode == 257
        assert self.failedCheckSystemComponentChecksum.description == "updated"

        assert self.failedCheckSystemComponentChecksum.update({"unknownKey": 1}) == False
        assert self.failedCheckSystemComponentChecksum.update("not_a_dict") == False
        assert self.failedCheckSystemComponentChecksum.update({"readOnly": True}) == True
        assert self.failedCheckSystemComponentChecksum.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedCheckSystemComponentChecksum.to_dict()
        assert data["accessorName"] == "test user"
        assert data["accessType"] == "read"
        assert data["targetComponentName"] == "test component"
        assert data["targetComponentType"] == "graphicCard"
        assert data["targetSystemId"] == 7
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedCheckSystemComponentChecksum.checksum
        assert "checksum" not in self.failedCheckSystemComponentChecksum.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedCheckSystemComponentChecksum(readOnly=False)
        assert target.from_dict(self.failedCheckSystemComponentChecksum.to_dict()) == True
        assert target == self.failedCheckSystemComponentChecksum

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedCheckSystemComponentChecksum.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedCheckSystemComponentChecksum.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedCheckSystemComponentChecksum)
        assert "accessorName: test user" in text
        assert "accessType: read" in text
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
        assert self.failedCheckSystemComponentChecksum.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedCheckSystemComponentChecksum.uuid == "restored-uuid"
        assert self.failedCheckSystemComponentChecksum.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedCheckSystemComponentChecksum.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedCheckSystemComponentChecksum.checksum
        assert self.failedCheckSystemComponentChecksum.restore_identity({}) == False
        assert self.failedCheckSystemComponentChecksum.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedCheckSystemComponentChecksum.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedCheckSystemComponentChecksum.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedCheckSystemComponentChecksum.clone()
            assert clone.uuid != self.failedCheckSystemComponentChecksum.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedCheckSystemComponentChecksum.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedCheckSystemComponentChecksum = self.build_failedCheckSystemComponentChecksum(readOnly=True)
        assert lockedFailedCheckSystemComponentChecksum.unlock() == True
        assert lockedFailedCheckSystemComponentChecksum.instanceVersion == 2
        assert lockedFailedCheckSystemComponentChecksum.unlock() == False
        assert lockedFailedCheckSystemComponentChecksum.instanceVersion == 2
