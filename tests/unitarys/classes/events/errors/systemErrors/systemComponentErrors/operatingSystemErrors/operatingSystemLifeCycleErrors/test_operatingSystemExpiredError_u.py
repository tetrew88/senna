"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.operatingSystemExpiredError import *

class Test_operatingSystemExpiredError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemExpiredError

            attribute:
                operatingSystemExpiredError: class to test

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

    def build_operatingSystemExpiredError(self, readOnly: bool = False):
        return OperatingSystemExpiredError(
            id=1,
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
            eventType="operatingSystemExpiredError",
            event="operating system expired error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemExpiredError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemExpiredError",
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
            self.operatingSystemExpiredError = self.build_operatingSystemExpiredError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemExpiredError, OperatingSystemExpiredError)
        assert isinstance(self.operatingSystemExpiredError, OperatingSystemLifeCycleError)
        assert isinstance(self.operatingSystemExpiredError, OperatingSystemError)
        assert isinstance(self.operatingSystemExpiredError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemExpiredError, SystemComponentExpiredError)
        assert isinstance(self.operatingSystemExpiredError, SystemComponentLifeCycleError)
        assert isinstance(self.operatingSystemExpiredError, SystemComponentError)
        assert isinstance(self.operatingSystemExpiredError, SystemComponentEvent)
        assert isinstance(self.operatingSystemExpiredError, ClassLifeCycleError)
        assert isinstance(self.operatingSystemExpiredError, ClassLifeCycleEvent)
        assert isinstance(self.operatingSystemExpiredError, ClassError)
        assert isinstance(self.operatingSystemExpiredError, ClassEvent)
        assert isinstance(self.operatingSystemExpiredError, Error)
        assert isinstance(self.operatingSystemExpiredError, Event)
        assert isinstance(self.operatingSystemExpiredError, MainClass)
        assert isinstance(self.operatingSystemExpiredError, Exception)

        assert self.operatingSystemExpiredError.id == 1
        assert self.operatingSystemExpiredError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemExpiredError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemExpiredError.targetComponentName == "test component"
        assert self.operatingSystemExpiredError.targetComponentType == "graphicCard"
        assert self.operatingSystemExpiredError.targetSystemId == 7
        assert self.operatingSystemExpiredError.targetId == 42
        assert self.operatingSystemExpiredError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemExpiredError.targetClassName == "TestTarget"
        assert self.operatingSystemExpiredError.targetClassId == 10
        assert self.operatingSystemExpiredError.targetClassCode == 256
        assert self.operatingSystemExpiredError.eventType == "operatingSystemExpiredError"
        assert self.operatingSystemExpiredError.event == "operating system expired error"
        assert self.operatingSystemExpiredError.classType == "OperatingSystemExpiredError"
        assert self.operatingSystemExpiredError.className == "OperatingSystemExpiredError"
        assert self.operatingSystemExpiredError.isConform == True

    def test_creation(self):
        defaultOperatingSystemExpiredError = OperatingSystemExpiredError()
        assert defaultOperatingSystemExpiredError.id == 0
        assert defaultOperatingSystemExpiredError.readOnly == True
        assert defaultOperatingSystemExpiredError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemExpiredError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemExpiredError.targetComponentName == ""
        assert defaultOperatingSystemExpiredError.targetComponentType == ""
        assert defaultOperatingSystemExpiredError.targetSystemId == 0
        assert defaultOperatingSystemExpiredError.targetId == 0
        assert defaultOperatingSystemExpiredError.targetClassUuid == ""
        assert defaultOperatingSystemExpiredError.targetClassName == ""
        assert defaultOperatingSystemExpiredError.targetClassId == 0
        assert defaultOperatingSystemExpiredError.targetClassCode == 0
        assert defaultOperatingSystemExpiredError.eventType == "operatingSystemLifeCycleError"
        assert defaultOperatingSystemExpiredError.event == "operating system expired error"
        assert defaultOperatingSystemExpiredError.eventCode == 410
        assert defaultOperatingSystemExpiredError.eventLevel == 2
        assert defaultOperatingSystemExpiredError.classType == "OperatingSystemExpiredError"
        assert defaultOperatingSystemExpiredError.className == "OperatingSystemExpiredError"
        assert defaultOperatingSystemExpiredError.isConform == True

        with self.assertRaises(OperatingSystemExpiredError):
            raise defaultOperatingSystemExpiredError
        with self.assertRaises(OperatingSystemLifeCycleError):
            raise defaultOperatingSystemExpiredError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemExpiredError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemExpiredError
        with self.assertRaises(SystemComponentExpiredError):
            raise defaultOperatingSystemExpiredError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultOperatingSystemExpiredError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemExpiredError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemExpiredError
        with self.assertRaises(ClassLifeCycleError):
            raise defaultOperatingSystemExpiredError
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultOperatingSystemExpiredError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemExpiredError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemExpiredError
        with self.assertRaises(Error):
            raise defaultOperatingSystemExpiredError
        with self.assertRaises(Event):
            raise defaultOperatingSystemExpiredError

        for attributeName, badValue in [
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
                OperatingSystemExpiredError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemExpiredError.to_dict()
        createdOperatingSystemExpiredError = OperatingSystemExpiredError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemExpiredError, OperatingSystemExpiredError)
        assert createdOperatingSystemExpiredError == self.operatingSystemExpiredError
        assert createdOperatingSystemExpiredError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemExpiredError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemExpiredError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemExpiredError = OperatingSystemExpiredError.__init_from_json__(self.operatingSystemExpiredError.to_json())
        assert isinstance(createdOperatingSystemExpiredError, OperatingSystemExpiredError)
        assert createdOperatingSystemExpiredError == self.operatingSystemExpiredError

        with self.assertRaises(TypeError):
            OperatingSystemExpiredError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemExpiredError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemExpiredError = OperatingSystemExpiredError.__init_from_bytes__(self.operatingSystemExpiredError.to_bytes())
        assert isinstance(createdOperatingSystemExpiredError, OperatingSystemExpiredError)
        assert createdOperatingSystemExpiredError == self.operatingSystemExpiredError

        with self.assertRaises(TypeError):
            OperatingSystemExpiredError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemExpiredError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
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
            setattr(self.operatingSystemExpiredError, attributeName, newValue)
            assert getattr(self.operatingSystemExpiredError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemExpiredError, attributeName, badValue)
            assert getattr(self.operatingSystemExpiredError, attributeName) == newValue

            self.operatingSystemExpiredError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemExpiredError, attributeName, newValue)
            self.operatingSystemExpiredError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemExpiredError.check_attributes_conformity() == True

        for attributeName, badValue in [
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
            value = getattr(self.operatingSystemExpiredError, attributeName)
            setattr(self.operatingSystemExpiredError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemExpiredError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemExpiredError.check_attributes_conformity() == False
            assert self.operatingSystemExpiredError.isConform == False
            assert str(self.operatingSystemExpiredError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemExpiredError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemExpiredError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemExpiredError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemExpiredError.set_target_from_instance(source) == True
        assert self.operatingSystemExpiredError.targetId == 55
        assert self.operatingSystemExpiredError.targetClassUuid == source.uuid
        assert self.operatingSystemExpiredError.targetClassName == source.className
        assert self.operatingSystemExpiredError.targetClassId == 12
        assert self.operatingSystemExpiredError.targetClassCode == 0x120
        assert self.operatingSystemExpiredError.targetComponentName == source.componentName
        assert self.operatingSystemExpiredError.targetComponentType == source.componentType
        assert self.operatingSystemExpiredError.targetSystemId == source.systemId
        assert self.operatingSystemExpiredError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemExpiredError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemExpiredError.set_target_from_instance(badSource) == False
        assert self.operatingSystemExpiredError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemExpiredError.set_target_from_instance(source) == False

        self.operatingSystemExpiredError.lock()
        assert self.operatingSystemExpiredError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemExpiredError.set_target_from_component(source) == True
        assert self.operatingSystemExpiredError.targetId == 55
        assert self.operatingSystemExpiredError.targetClassUuid == source.uuid
        assert self.operatingSystemExpiredError.targetClassName == source.className
        assert self.operatingSystemExpiredError.targetClassId == 12
        assert self.operatingSystemExpiredError.targetClassCode == 0x120
        assert self.operatingSystemExpiredError.targetComponentName == source.componentName
        assert self.operatingSystemExpiredError.targetComponentType == source.componentType
        assert self.operatingSystemExpiredError.targetSystemId == source.systemId
        assert self.operatingSystemExpiredError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemExpiredError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemExpiredError.set_target_from_component(badSource) == False
        assert self.operatingSystemExpiredError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemExpiredError.set_target_from_component(source) == False

        self.operatingSystemExpiredError.lock()
        assert self.operatingSystemExpiredError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemExpiredError.update({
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
        assert self.operatingSystemExpiredError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemExpiredError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemExpiredError.targetComponentName == "new component"
        assert self.operatingSystemExpiredError.targetComponentType == "soundCard"
        assert self.operatingSystemExpiredError.targetSystemId == 8
        assert self.operatingSystemExpiredError.targetId == 43
        assert self.operatingSystemExpiredError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemExpiredError.targetClassName == "NewTarget"
        assert self.operatingSystemExpiredError.targetClassId == 11
        assert self.operatingSystemExpiredError.targetClassCode == 257
        assert self.operatingSystemExpiredError.description == "updated"

        assert self.operatingSystemExpiredError.update({"unknownKey": 1}) == False
        assert self.operatingSystemExpiredError.update("not_a_dict") == False
        assert self.operatingSystemExpiredError.update({"readOnly": True}) == True
        assert self.operatingSystemExpiredError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemExpiredError.to_dict()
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
        assert data["checksum"] == self.operatingSystemExpiredError.checksum
        assert "checksum" not in self.operatingSystemExpiredError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemExpiredError(readOnly=False)
        assert target.from_dict(self.operatingSystemExpiredError.to_dict()) == True
        assert target == self.operatingSystemExpiredError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemExpiredError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemExpiredError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemExpiredError)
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
        assert self.operatingSystemExpiredError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemExpiredError.uuid == "restored-uuid"
        assert self.operatingSystemExpiredError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemExpiredError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemExpiredError.checksum
        assert self.operatingSystemExpiredError.restore_identity({}) == False
        assert self.operatingSystemExpiredError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemExpiredError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemExpiredError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemExpiredError.clone()
            assert clone.uuid != self.operatingSystemExpiredError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemExpiredError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemExpiredError = self.build_operatingSystemExpiredError(readOnly=True)
        assert lockedOperatingSystemExpiredError.unlock() == True
        assert lockedOperatingSystemExpiredError.instanceVersion == 2
        assert lockedOperatingSystemExpiredError.unlock() == False
        assert lockedOperatingSystemExpiredError.instanceVersion == 2
