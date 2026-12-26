"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.invalidSystemComponentChecksum import *

class Test_invalidSystemComponentChecksum_u(unittest.TestCase):
    """
        testing class of the InvalidSystemComponentChecksum

            attribute:
                invalidSystemComponentChecksum: class to test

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

    def build_invalidSystemComponentChecksum(self, readOnly: bool = False):
        return InvalidSystemComponentChecksum(
            id=1,
            expectedChecksum="aaaaaaaa",
            actualChecksum="bbbbbbbb",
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
            eventType="invalidSystemComponentChecksum",
            event="invalid system component checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="InvalidSystemComponentChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="InvalidSystemComponentChecksum",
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
            self.invalidSystemComponentChecksum = self.build_invalidSystemComponentChecksum()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.invalidSystemComponentChecksum, InvalidSystemComponentChecksum)
        assert isinstance(self.invalidSystemComponentChecksum, SystemComponentAccessError)
        assert isinstance(self.invalidSystemComponentChecksum, SystemComponentError)
        assert isinstance(self.invalidSystemComponentChecksum, SystemComponentEvent)
        assert isinstance(self.invalidSystemComponentChecksum, ClassAccessError)
        assert isinstance(self.invalidSystemComponentChecksum, ClassAccessEvent)
        assert isinstance(self.invalidSystemComponentChecksum, ClassError)
        assert isinstance(self.invalidSystemComponentChecksum, ClassEvent)
        assert isinstance(self.invalidSystemComponentChecksum, Error)
        assert isinstance(self.invalidSystemComponentChecksum, Event)
        assert isinstance(self.invalidSystemComponentChecksum, MainClass)
        assert isinstance(self.invalidSystemComponentChecksum, Exception)

        assert self.invalidSystemComponentChecksum.id == 1
        assert self.invalidSystemComponentChecksum.expectedChecksum == "aaaaaaaa"
        assert self.invalidSystemComponentChecksum.actualChecksum == "bbbbbbbb"
        assert self.invalidSystemComponentChecksum.accessorName == "test user"
        assert self.invalidSystemComponentChecksum.accessType == "read"
        assert self.invalidSystemComponentChecksum.targetComponentName == "test component"
        assert self.invalidSystemComponentChecksum.targetComponentType == "graphicCard"
        assert self.invalidSystemComponentChecksum.targetSystemId == 7
        assert self.invalidSystemComponentChecksum.targetId == 42
        assert self.invalidSystemComponentChecksum.targetClassUuid == "test-target-uuid-1234"
        assert self.invalidSystemComponentChecksum.targetClassName == "TestTarget"
        assert self.invalidSystemComponentChecksum.targetClassId == 10
        assert self.invalidSystemComponentChecksum.targetClassCode == 256
        assert self.invalidSystemComponentChecksum.eventType == "invalidSystemComponentChecksum"
        assert self.invalidSystemComponentChecksum.event == "invalid system component checksum"
        assert self.invalidSystemComponentChecksum.classType == "InvalidSystemComponentChecksum"
        assert self.invalidSystemComponentChecksum.className == "InvalidSystemComponentChecksum"
        assert self.invalidSystemComponentChecksum.isConform == True

    def test_creation(self):
        defaultInvalidSystemComponentChecksum = InvalidSystemComponentChecksum()
        assert defaultInvalidSystemComponentChecksum.id == 0
        assert defaultInvalidSystemComponentChecksum.readOnly == True
        assert defaultInvalidSystemComponentChecksum.expectedChecksum == ""
        assert defaultInvalidSystemComponentChecksum.actualChecksum == ""
        assert defaultInvalidSystemComponentChecksum.accessorName == ""
        assert defaultInvalidSystemComponentChecksum.accessType == "verify"
        assert defaultInvalidSystemComponentChecksum.targetComponentName == ""
        assert defaultInvalidSystemComponentChecksum.targetComponentType == ""
        assert defaultInvalidSystemComponentChecksum.targetSystemId == 0
        assert defaultInvalidSystemComponentChecksum.targetId == 0
        assert defaultInvalidSystemComponentChecksum.targetClassUuid == ""
        assert defaultInvalidSystemComponentChecksum.targetClassName == ""
        assert defaultInvalidSystemComponentChecksum.targetClassId == 0
        assert defaultInvalidSystemComponentChecksum.targetClassCode == 0
        assert defaultInvalidSystemComponentChecksum.eventType == "systemComponentAccessError"
        assert defaultInvalidSystemComponentChecksum.event == "invalid system component checksum"
        assert defaultInvalidSystemComponentChecksum.eventCode == 422
        assert defaultInvalidSystemComponentChecksum.eventLevel == 3
        assert defaultInvalidSystemComponentChecksum.classType == "InvalidSystemComponentChecksum"
        assert defaultInvalidSystemComponentChecksum.className == "InvalidSystemComponentChecksum"
        assert defaultInvalidSystemComponentChecksum.isConform == True

        with self.assertRaises(InvalidSystemComponentChecksum):
            raise defaultInvalidSystemComponentChecksum
        with self.assertRaises(SystemComponentAccessError):
            raise defaultInvalidSystemComponentChecksum
        with self.assertRaises(SystemComponentError):
            raise defaultInvalidSystemComponentChecksum
        with self.assertRaises(SystemComponentEvent):
            raise defaultInvalidSystemComponentChecksum
        with self.assertRaises(ClassAccessError):
            raise defaultInvalidSystemComponentChecksum
        with self.assertRaises(ClassAccessEvent):
            raise defaultInvalidSystemComponentChecksum
        with self.assertRaises(ClassError):
            raise defaultInvalidSystemComponentChecksum
        with self.assertRaises(ClassEvent):
            raise defaultInvalidSystemComponentChecksum
        with self.assertRaises(Error):
            raise defaultInvalidSystemComponentChecksum
        with self.assertRaises(Event):
            raise defaultInvalidSystemComponentChecksum

        for attributeName, badValue in [
            ("expectedChecksum", 123),
            ("actualChecksum", 123),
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
                InvalidSystemComponentChecksum(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.invalidSystemComponentChecksum.to_dict()
        createdInvalidSystemComponentChecksum = InvalidSystemComponentChecksum.__init_from_dict__(validDict)
        assert isinstance(createdInvalidSystemComponentChecksum, InvalidSystemComponentChecksum)
        assert createdInvalidSystemComponentChecksum == self.invalidSystemComponentChecksum
        assert createdInvalidSystemComponentChecksum.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            InvalidSystemComponentChecksum.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            InvalidSystemComponentChecksum.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdInvalidSystemComponentChecksum = InvalidSystemComponentChecksum.__init_from_json__(self.invalidSystemComponentChecksum.to_json())
        assert isinstance(createdInvalidSystemComponentChecksum, InvalidSystemComponentChecksum)
        assert createdInvalidSystemComponentChecksum == self.invalidSystemComponentChecksum

        with self.assertRaises(TypeError):
            InvalidSystemComponentChecksum.__init_from_json__(False)
        with self.assertRaises(KeyError):
            InvalidSystemComponentChecksum.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdInvalidSystemComponentChecksum = InvalidSystemComponentChecksum.__init_from_bytes__(self.invalidSystemComponentChecksum.to_bytes())
        assert isinstance(createdInvalidSystemComponentChecksum, InvalidSystemComponentChecksum)
        assert createdInvalidSystemComponentChecksum == self.invalidSystemComponentChecksum

        with self.assertRaises(TypeError):
            InvalidSystemComponentChecksum.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            InvalidSystemComponentChecksum.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("expectedChecksum", "cccccccc", 123),
            ("actualChecksum", "dddddddd", 123),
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
            setattr(self.invalidSystemComponentChecksum, attributeName, newValue)
            assert getattr(self.invalidSystemComponentChecksum, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.invalidSystemComponentChecksum, attributeName, badValue)
            assert getattr(self.invalidSystemComponentChecksum, attributeName) == newValue

            self.invalidSystemComponentChecksum.lock()
            with self.assertRaises(PermissionError):
                setattr(self.invalidSystemComponentChecksum, attributeName, newValue)
            self.invalidSystemComponentChecksum.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.invalidSystemComponentChecksum.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("expectedChecksum", 123),
            ("actualChecksum", 123),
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
            value = getattr(self.invalidSystemComponentChecksum, attributeName)
            setattr(self.invalidSystemComponentChecksum, f"_{attributeName}", badValue)
            assert getattr(self.invalidSystemComponentChecksum, f"check_{attributeName}_conformity")() == False
            assert self.invalidSystemComponentChecksum.check_attributes_conformity() == False
            assert self.invalidSystemComponentChecksum.isConform == False
            assert str(self.invalidSystemComponentChecksum) == NOT_CONFORM_TEXT

            setattr(self.invalidSystemComponentChecksum, f"_{attributeName}", value)
            assert getattr(self.invalidSystemComponentChecksum, f"check_{attributeName}_conformity")() == True
            assert self.invalidSystemComponentChecksum.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.invalidSystemComponentChecksum.set_target_from_instance(source) == True
        assert self.invalidSystemComponentChecksum.targetId == 55
        assert self.invalidSystemComponentChecksum.targetClassUuid == source.uuid
        assert self.invalidSystemComponentChecksum.targetClassName == source.className
        assert self.invalidSystemComponentChecksum.targetClassId == 12
        assert self.invalidSystemComponentChecksum.targetClassCode == 0x120
        assert self.invalidSystemComponentChecksum.targetComponentName == source.componentName
        assert self.invalidSystemComponentChecksum.targetComponentType == source.componentType
        assert self.invalidSystemComponentChecksum.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.invalidSystemComponentChecksum.set_target_from_instance(badSource) == False
        assert self.invalidSystemComponentChecksum.targetId == 55

        source._componentName = 123
        assert self.invalidSystemComponentChecksum.set_target_from_instance(source) == False

        self.invalidSystemComponentChecksum.lock()
        assert self.invalidSystemComponentChecksum.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.invalidSystemComponentChecksum.set_target_from_component(source) == True
        assert self.invalidSystemComponentChecksum.targetId == 55
        assert self.invalidSystemComponentChecksum.targetClassUuid == source.uuid
        assert self.invalidSystemComponentChecksum.targetClassName == source.className
        assert self.invalidSystemComponentChecksum.targetClassId == 12
        assert self.invalidSystemComponentChecksum.targetClassCode == 0x120
        assert self.invalidSystemComponentChecksum.targetComponentName == source.componentName
        assert self.invalidSystemComponentChecksum.targetComponentType == source.componentType
        assert self.invalidSystemComponentChecksum.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.invalidSystemComponentChecksum.set_target_from_component(badSource) == False
        assert self.invalidSystemComponentChecksum.targetId == 55

        source._componentName = 123
        assert self.invalidSystemComponentChecksum.set_target_from_component(source) == False

        self.invalidSystemComponentChecksum.lock()
        assert self.invalidSystemComponentChecksum.set_target_from_component(self.build_source()) == False

    """verify methods tests"""
    def test_verify_instance_checksum(self):
        source = self.build_source()
        assert self.invalidSystemComponentChecksum.verify_instance_checksum(source, "bad checksum") == True
        assert self.invalidSystemComponentChecksum.expectedChecksum == "bad checksum"
        assert self.invalidSystemComponentChecksum.actualChecksum == source.checksum
        assert self.invalidSystemComponentChecksum.targetId == 55

        # good checksum: there is no error to fill
        assert self.invalidSystemComponentChecksum.verify_instance_checksum(source, source.checksum) == False
        assert self.invalidSystemComponentChecksum.verify_instance_checksum(source, 123) == False
        assert self.invalidSystemComponentChecksum.verify_instance_checksum(MainClass(), "bad checksum") == False

        source._componentName = 123
        assert self.invalidSystemComponentChecksum.verify_instance_checksum(source, "bad checksum") == False

        self.invalidSystemComponentChecksum.lock()
        assert self.invalidSystemComponentChecksum.verify_instance_checksum(self.build_source(), "bad checksum") == False

    """update methods tests"""
    def test_update(self):
        assert self.invalidSystemComponentChecksum.update({
            "expectedChecksum": "cccccccc",
            "actualChecksum": "dddddddd",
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
        assert self.invalidSystemComponentChecksum.expectedChecksum == "cccccccc"
        assert self.invalidSystemComponentChecksum.actualChecksum == "dddddddd"
        assert self.invalidSystemComponentChecksum.accessorName == "new user"
        assert self.invalidSystemComponentChecksum.accessType == "write"
        assert self.invalidSystemComponentChecksum.targetComponentName == "new component"
        assert self.invalidSystemComponentChecksum.targetComponentType == "soundCard"
        assert self.invalidSystemComponentChecksum.targetSystemId == 8
        assert self.invalidSystemComponentChecksum.targetId == 43
        assert self.invalidSystemComponentChecksum.targetClassUuid == "new-target-uuid"
        assert self.invalidSystemComponentChecksum.targetClassName == "NewTarget"
        assert self.invalidSystemComponentChecksum.targetClassId == 11
        assert self.invalidSystemComponentChecksum.targetClassCode == 257
        assert self.invalidSystemComponentChecksum.description == "updated"

        assert self.invalidSystemComponentChecksum.update({"unknownKey": 1}) == False
        assert self.invalidSystemComponentChecksum.update("not_a_dict") == False
        assert self.invalidSystemComponentChecksum.update({"readOnly": True}) == True
        assert self.invalidSystemComponentChecksum.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.invalidSystemComponentChecksum.to_dict()
        assert data["expectedChecksum"] == "aaaaaaaa"
        assert data["actualChecksum"] == "bbbbbbbb"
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
        assert data["checksum"] == self.invalidSystemComponentChecksum.checksum
        assert "checksum" not in self.invalidSystemComponentChecksum.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = InvalidSystemComponentChecksum(readOnly=False)
        assert target.from_dict(self.invalidSystemComponentChecksum.to_dict()) == True
        assert target == self.invalidSystemComponentChecksum

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.invalidSystemComponentChecksum.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.invalidSystemComponentChecksum.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.invalidSystemComponentChecksum)
        assert "expectedChecksum: aaaaaaaa" in text
        assert "actualChecksum: bbbbbbbb" in text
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
        assert self.invalidSystemComponentChecksum.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.invalidSystemComponentChecksum.uuid == "restored-uuid"
        assert self.invalidSystemComponentChecksum.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.invalidSystemComponentChecksum.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.invalidSystemComponentChecksum.checksum
        assert self.invalidSystemComponentChecksum.restore_identity({}) == False
        assert self.invalidSystemComponentChecksum.checksum == checksum

        with self.assertRaises(TypeError):
            self.invalidSystemComponentChecksum.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.invalidSystemComponentChecksum.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.invalidSystemComponentChecksum.clone()
            assert clone.uuid != self.invalidSystemComponentChecksum.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.invalidSystemComponentChecksum.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedInvalidSystemComponentChecksum = self.build_invalidSystemComponentChecksum(readOnly=True)
        assert lockedInvalidSystemComponentChecksum.unlock() == True
        assert lockedInvalidSystemComponentChecksum.instanceVersion == 2
        assert lockedInvalidSystemComponentChecksum.unlock() == False
        assert lockedInvalidSystemComponentChecksum.instanceVersion == 2
