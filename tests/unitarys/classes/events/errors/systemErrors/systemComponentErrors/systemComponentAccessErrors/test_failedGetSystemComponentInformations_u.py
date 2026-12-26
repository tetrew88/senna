"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedGetSystemComponentInformations import *

class Test_failedGetSystemComponentInformations_u(unittest.TestCase):
    """
        testing class of the FailedGetSystemComponentInformations

            attribute:
                failedGetSystemComponentInformations: class to test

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

    def build_failedGetSystemComponentInformations(self, readOnly: bool = False):
        return FailedGetSystemComponentInformations(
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
            eventType="failedGetSystemComponentInformations",
            event="failed get system component informations",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedGetSystemComponentInformations",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedGetSystemComponentInformations",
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
            self.failedGetSystemComponentInformations = self.build_failedGetSystemComponentInformations()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedGetSystemComponentInformations, FailedGetSystemComponentInformations)
        assert isinstance(self.failedGetSystemComponentInformations, SystemComponentAccessError)
        assert isinstance(self.failedGetSystemComponentInformations, SystemComponentError)
        assert isinstance(self.failedGetSystemComponentInformations, SystemComponentEvent)
        assert isinstance(self.failedGetSystemComponentInformations, ClassAccessError)
        assert isinstance(self.failedGetSystemComponentInformations, ClassAccessEvent)
        assert isinstance(self.failedGetSystemComponentInformations, ClassError)
        assert isinstance(self.failedGetSystemComponentInformations, ClassEvent)
        assert isinstance(self.failedGetSystemComponentInformations, Error)
        assert isinstance(self.failedGetSystemComponentInformations, Event)
        assert isinstance(self.failedGetSystemComponentInformations, MainClass)
        assert isinstance(self.failedGetSystemComponentInformations, Exception)

        assert self.failedGetSystemComponentInformations.id == 1
        assert self.failedGetSystemComponentInformations.accessorName == "test user"
        assert self.failedGetSystemComponentInformations.accessType == "read"
        assert self.failedGetSystemComponentInformations.targetComponentName == "test component"
        assert self.failedGetSystemComponentInformations.targetComponentType == "graphicCard"
        assert self.failedGetSystemComponentInformations.targetSystemId == 7
        assert self.failedGetSystemComponentInformations.targetId == 42
        assert self.failedGetSystemComponentInformations.targetClassUuid == "test-target-uuid-1234"
        assert self.failedGetSystemComponentInformations.targetClassName == "TestTarget"
        assert self.failedGetSystemComponentInformations.targetClassId == 10
        assert self.failedGetSystemComponentInformations.targetClassCode == 256
        assert self.failedGetSystemComponentInformations.eventType == "failedGetSystemComponentInformations"
        assert self.failedGetSystemComponentInformations.event == "failed get system component informations"
        assert self.failedGetSystemComponentInformations.classType == "FailedGetSystemComponentInformations"
        assert self.failedGetSystemComponentInformations.className == "FailedGetSystemComponentInformations"
        assert self.failedGetSystemComponentInformations.isConform == True

    def test_creation(self):
        defaultFailedGetSystemComponentInformations = FailedGetSystemComponentInformations()
        assert defaultFailedGetSystemComponentInformations.id == 0
        assert defaultFailedGetSystemComponentInformations.readOnly == True
        assert defaultFailedGetSystemComponentInformations.accessorName == ""
        assert defaultFailedGetSystemComponentInformations.accessType == "inspect"
        assert defaultFailedGetSystemComponentInformations.targetComponentName == ""
        assert defaultFailedGetSystemComponentInformations.targetComponentType == ""
        assert defaultFailedGetSystemComponentInformations.targetSystemId == 0
        assert defaultFailedGetSystemComponentInformations.targetId == 0
        assert defaultFailedGetSystemComponentInformations.targetClassUuid == ""
        assert defaultFailedGetSystemComponentInformations.targetClassName == ""
        assert defaultFailedGetSystemComponentInformations.targetClassId == 0
        assert defaultFailedGetSystemComponentInformations.targetClassCode == 0
        assert defaultFailedGetSystemComponentInformations.eventType == "systemComponentAccessError"
        assert defaultFailedGetSystemComponentInformations.event == "failed get system component informations"
        assert defaultFailedGetSystemComponentInformations.eventCode == 500
        assert defaultFailedGetSystemComponentInformations.eventLevel == 2
        assert defaultFailedGetSystemComponentInformations.classType == "FailedGetSystemComponentInformations"
        assert defaultFailedGetSystemComponentInformations.className == "FailedGetSystemComponentInformations"
        assert defaultFailedGetSystemComponentInformations.isConform == True

        with self.assertRaises(FailedGetSystemComponentInformations):
            raise defaultFailedGetSystemComponentInformations
        with self.assertRaises(SystemComponentAccessError):
            raise defaultFailedGetSystemComponentInformations
        with self.assertRaises(SystemComponentError):
            raise defaultFailedGetSystemComponentInformations
        with self.assertRaises(SystemComponentEvent):
            raise defaultFailedGetSystemComponentInformations
        with self.assertRaises(ClassAccessError):
            raise defaultFailedGetSystemComponentInformations
        with self.assertRaises(ClassAccessEvent):
            raise defaultFailedGetSystemComponentInformations
        with self.assertRaises(ClassError):
            raise defaultFailedGetSystemComponentInformations
        with self.assertRaises(ClassEvent):
            raise defaultFailedGetSystemComponentInformations
        with self.assertRaises(Error):
            raise defaultFailedGetSystemComponentInformations
        with self.assertRaises(Event):
            raise defaultFailedGetSystemComponentInformations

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
                FailedGetSystemComponentInformations(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedGetSystemComponentInformations.to_dict()
        createdFailedGetSystemComponentInformations = FailedGetSystemComponentInformations.__init_from_dict__(validDict)
        assert isinstance(createdFailedGetSystemComponentInformations, FailedGetSystemComponentInformations)
        assert createdFailedGetSystemComponentInformations == self.failedGetSystemComponentInformations
        assert createdFailedGetSystemComponentInformations.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedGetSystemComponentInformations.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedGetSystemComponentInformations.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedGetSystemComponentInformations = FailedGetSystemComponentInformations.__init_from_json__(self.failedGetSystemComponentInformations.to_json())
        assert isinstance(createdFailedGetSystemComponentInformations, FailedGetSystemComponentInformations)
        assert createdFailedGetSystemComponentInformations == self.failedGetSystemComponentInformations

        with self.assertRaises(TypeError):
            FailedGetSystemComponentInformations.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedGetSystemComponentInformations.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedGetSystemComponentInformations = FailedGetSystemComponentInformations.__init_from_bytes__(self.failedGetSystemComponentInformations.to_bytes())
        assert isinstance(createdFailedGetSystemComponentInformations, FailedGetSystemComponentInformations)
        assert createdFailedGetSystemComponentInformations == self.failedGetSystemComponentInformations

        with self.assertRaises(TypeError):
            FailedGetSystemComponentInformations.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedGetSystemComponentInformations.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.failedGetSystemComponentInformations, attributeName, newValue)
            assert getattr(self.failedGetSystemComponentInformations, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedGetSystemComponentInformations, attributeName, badValue)
            assert getattr(self.failedGetSystemComponentInformations, attributeName) == newValue

            self.failedGetSystemComponentInformations.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedGetSystemComponentInformations, attributeName, newValue)
            self.failedGetSystemComponentInformations.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedGetSystemComponentInformations.check_attributes_conformity() == True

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
            value = getattr(self.failedGetSystemComponentInformations, attributeName)
            setattr(self.failedGetSystemComponentInformations, f"_{attributeName}", badValue)
            assert getattr(self.failedGetSystemComponentInformations, f"check_{attributeName}_conformity")() == False
            assert self.failedGetSystemComponentInformations.check_attributes_conformity() == False
            assert self.failedGetSystemComponentInformations.isConform == False
            assert str(self.failedGetSystemComponentInformations) == NOT_CONFORM_TEXT

            setattr(self.failedGetSystemComponentInformations, f"_{attributeName}", value)
            assert getattr(self.failedGetSystemComponentInformations, f"check_{attributeName}_conformity")() == True
            assert self.failedGetSystemComponentInformations.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedGetSystemComponentInformations.set_target_from_instance(source) == True
        assert self.failedGetSystemComponentInformations.targetId == 55
        assert self.failedGetSystemComponentInformations.targetClassUuid == source.uuid
        assert self.failedGetSystemComponentInformations.targetClassName == source.className
        assert self.failedGetSystemComponentInformations.targetClassId == 12
        assert self.failedGetSystemComponentInformations.targetClassCode == 0x120
        assert self.failedGetSystemComponentInformations.targetComponentName == source.componentName
        assert self.failedGetSystemComponentInformations.targetComponentType == source.componentType
        assert self.failedGetSystemComponentInformations.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedGetSystemComponentInformations.set_target_from_instance(badSource) == False
        assert self.failedGetSystemComponentInformations.targetId == 55

        source._componentName = 123
        assert self.failedGetSystemComponentInformations.set_target_from_instance(source) == False

        self.failedGetSystemComponentInformations.lock()
        assert self.failedGetSystemComponentInformations.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.failedGetSystemComponentInformations.set_target_from_component(source) == True
        assert self.failedGetSystemComponentInformations.targetId == 55
        assert self.failedGetSystemComponentInformations.targetClassUuid == source.uuid
        assert self.failedGetSystemComponentInformations.targetClassName == source.className
        assert self.failedGetSystemComponentInformations.targetClassId == 12
        assert self.failedGetSystemComponentInformations.targetClassCode == 0x120
        assert self.failedGetSystemComponentInformations.targetComponentName == source.componentName
        assert self.failedGetSystemComponentInformations.targetComponentType == source.componentType
        assert self.failedGetSystemComponentInformations.targetSystemId == source.systemId

        # only a system component can be the target
        for badSource in [MainClass(), "not_a_system_component", None]:
            assert self.failedGetSystemComponentInformations.set_target_from_component(badSource) == False
        assert self.failedGetSystemComponentInformations.targetId == 55

        source._componentName = 123
        assert self.failedGetSystemComponentInformations.set_target_from_component(source) == False

        self.failedGetSystemComponentInformations.lock()
        assert self.failedGetSystemComponentInformations.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedGetSystemComponentInformations.update({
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
        assert self.failedGetSystemComponentInformations.accessorName == "new user"
        assert self.failedGetSystemComponentInformations.accessType == "write"
        assert self.failedGetSystemComponentInformations.targetComponentName == "new component"
        assert self.failedGetSystemComponentInformations.targetComponentType == "soundCard"
        assert self.failedGetSystemComponentInformations.targetSystemId == 8
        assert self.failedGetSystemComponentInformations.targetId == 43
        assert self.failedGetSystemComponentInformations.targetClassUuid == "new-target-uuid"
        assert self.failedGetSystemComponentInformations.targetClassName == "NewTarget"
        assert self.failedGetSystemComponentInformations.targetClassId == 11
        assert self.failedGetSystemComponentInformations.targetClassCode == 257
        assert self.failedGetSystemComponentInformations.description == "updated"

        assert self.failedGetSystemComponentInformations.update({"unknownKey": 1}) == False
        assert self.failedGetSystemComponentInformations.update("not_a_dict") == False
        assert self.failedGetSystemComponentInformations.update({"readOnly": True}) == True
        assert self.failedGetSystemComponentInformations.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedGetSystemComponentInformations.to_dict()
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
        assert data["checksum"] == self.failedGetSystemComponentInformations.checksum
        assert "checksum" not in self.failedGetSystemComponentInformations.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedGetSystemComponentInformations(readOnly=False)
        assert target.from_dict(self.failedGetSystemComponentInformations.to_dict()) == True
        assert target == self.failedGetSystemComponentInformations

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedGetSystemComponentInformations.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedGetSystemComponentInformations.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedGetSystemComponentInformations)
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
        assert self.failedGetSystemComponentInformations.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedGetSystemComponentInformations.uuid == "restored-uuid"
        assert self.failedGetSystemComponentInformations.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedGetSystemComponentInformations.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedGetSystemComponentInformations.checksum
        assert self.failedGetSystemComponentInformations.restore_identity({}) == False
        assert self.failedGetSystemComponentInformations.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedGetSystemComponentInformations.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedGetSystemComponentInformations.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedGetSystemComponentInformations.clone()
            assert clone.uuid != self.failedGetSystemComponentInformations.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedGetSystemComponentInformations.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedGetSystemComponentInformations = self.build_failedGetSystemComponentInformations(readOnly=True)
        assert lockedFailedGetSystemComponentInformations.unlock() == True
        assert lockedFailedGetSystemComponentInformations.instanceVersion == 2
        assert lockedFailedGetSystemComponentInformations.unlock() == False
        assert lockedFailedGetSystemComponentInformations.instanceVersion == 2
