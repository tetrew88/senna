"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.operatingSystemLifeCycleError import *

class Test_operatingSystemLifeCycleError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemLifeCycleError

            attribute:
                operatingSystemLifeCycleError: class to test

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

    def build_operatingSystemLifeCycleError(self, readOnly: bool = False):
        return OperatingSystemLifeCycleError(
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
            eventType="operatingSystemLifeCycleError",
            event="operating system life cycle error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemLifeCycleError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemLifeCycleError",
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
            self.operatingSystemLifeCycleError = self.build_operatingSystemLifeCycleError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemLifeCycleError, OperatingSystemLifeCycleError)
        assert isinstance(self.operatingSystemLifeCycleError, OperatingSystemError)
        assert isinstance(self.operatingSystemLifeCycleError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemLifeCycleError, SystemComponentLifeCycleError)
        assert isinstance(self.operatingSystemLifeCycleError, SystemComponentError)
        assert isinstance(self.operatingSystemLifeCycleError, SystemComponentEvent)
        assert isinstance(self.operatingSystemLifeCycleError, ClassLifeCycleError)
        assert isinstance(self.operatingSystemLifeCycleError, ClassLifeCycleEvent)
        assert isinstance(self.operatingSystemLifeCycleError, ClassError)
        assert isinstance(self.operatingSystemLifeCycleError, ClassEvent)
        assert isinstance(self.operatingSystemLifeCycleError, Error)
        assert isinstance(self.operatingSystemLifeCycleError, Event)
        assert isinstance(self.operatingSystemLifeCycleError, MainClass)
        assert isinstance(self.operatingSystemLifeCycleError, Exception)

        assert self.operatingSystemLifeCycleError.id == 1
        assert self.operatingSystemLifeCycleError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemLifeCycleError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemLifeCycleError.targetComponentName == "test component"
        assert self.operatingSystemLifeCycleError.targetComponentType == "graphicCard"
        assert self.operatingSystemLifeCycleError.targetSystemId == 7
        assert self.operatingSystemLifeCycleError.targetId == 42
        assert self.operatingSystemLifeCycleError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemLifeCycleError.targetClassName == "TestTarget"
        assert self.operatingSystemLifeCycleError.targetClassId == 10
        assert self.operatingSystemLifeCycleError.targetClassCode == 256
        assert self.operatingSystemLifeCycleError.eventType == "operatingSystemLifeCycleError"
        assert self.operatingSystemLifeCycleError.event == "operating system life cycle error"
        assert self.operatingSystemLifeCycleError.classType == "OperatingSystemLifeCycleError"
        assert self.operatingSystemLifeCycleError.className == "OperatingSystemLifeCycleError"
        assert self.operatingSystemLifeCycleError.isConform == True

    def test_creation(self):
        defaultOperatingSystemLifeCycleError = OperatingSystemLifeCycleError()
        assert defaultOperatingSystemLifeCycleError.id == 0
        assert defaultOperatingSystemLifeCycleError.readOnly == True
        assert defaultOperatingSystemLifeCycleError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemLifeCycleError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemLifeCycleError.targetComponentName == ""
        assert defaultOperatingSystemLifeCycleError.targetComponentType == ""
        assert defaultOperatingSystemLifeCycleError.targetSystemId == 0
        assert defaultOperatingSystemLifeCycleError.targetId == 0
        assert defaultOperatingSystemLifeCycleError.targetClassUuid == ""
        assert defaultOperatingSystemLifeCycleError.targetClassName == ""
        assert defaultOperatingSystemLifeCycleError.targetClassId == 0
        assert defaultOperatingSystemLifeCycleError.targetClassCode == 0
        assert defaultOperatingSystemLifeCycleError.eventType == "operatingSystemLifeCycleError"
        assert defaultOperatingSystemLifeCycleError.event == "operating system life cycle error"
        assert defaultOperatingSystemLifeCycleError.eventCode == 500
        assert defaultOperatingSystemLifeCycleError.eventLevel == 2
        assert defaultOperatingSystemLifeCycleError.classType == "OperatingSystemLifeCycleError"
        assert defaultOperatingSystemLifeCycleError.className == "OperatingSystemLifeCycleError"
        assert defaultOperatingSystemLifeCycleError.isConform == True

        with self.assertRaises(OperatingSystemLifeCycleError):
            raise defaultOperatingSystemLifeCycleError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemLifeCycleError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemLifeCycleError
        with self.assertRaises(SystemComponentLifeCycleError):
            raise defaultOperatingSystemLifeCycleError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemLifeCycleError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemLifeCycleError
        with self.assertRaises(ClassLifeCycleError):
            raise defaultOperatingSystemLifeCycleError
        with self.assertRaises(ClassLifeCycleEvent):
            raise defaultOperatingSystemLifeCycleError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemLifeCycleError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemLifeCycleError
        with self.assertRaises(Error):
            raise defaultOperatingSystemLifeCycleError
        with self.assertRaises(Event):
            raise defaultOperatingSystemLifeCycleError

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
                OperatingSystemLifeCycleError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemLifeCycleError.to_dict()
        createdOperatingSystemLifeCycleError = OperatingSystemLifeCycleError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemLifeCycleError, OperatingSystemLifeCycleError)
        assert createdOperatingSystemLifeCycleError == self.operatingSystemLifeCycleError
        assert createdOperatingSystemLifeCycleError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemLifeCycleError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLifeCycleError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemLifeCycleError = OperatingSystemLifeCycleError.__init_from_json__(self.operatingSystemLifeCycleError.to_json())
        assert isinstance(createdOperatingSystemLifeCycleError, OperatingSystemLifeCycleError)
        assert createdOperatingSystemLifeCycleError == self.operatingSystemLifeCycleError

        with self.assertRaises(TypeError):
            OperatingSystemLifeCycleError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLifeCycleError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemLifeCycleError = OperatingSystemLifeCycleError.__init_from_bytes__(self.operatingSystemLifeCycleError.to_bytes())
        assert isinstance(createdOperatingSystemLifeCycleError, OperatingSystemLifeCycleError)
        assert createdOperatingSystemLifeCycleError == self.operatingSystemLifeCycleError

        with self.assertRaises(TypeError):
            OperatingSystemLifeCycleError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemLifeCycleError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemLifeCycleError, attributeName, newValue)
            assert getattr(self.operatingSystemLifeCycleError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemLifeCycleError, attributeName, badValue)
            assert getattr(self.operatingSystemLifeCycleError, attributeName) == newValue

            self.operatingSystemLifeCycleError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemLifeCycleError, attributeName, newValue)
            self.operatingSystemLifeCycleError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemLifeCycleError.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemLifeCycleError, attributeName)
            setattr(self.operatingSystemLifeCycleError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemLifeCycleError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemLifeCycleError.check_attributes_conformity() == False
            assert self.operatingSystemLifeCycleError.isConform == False
            assert str(self.operatingSystemLifeCycleError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemLifeCycleError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemLifeCycleError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemLifeCycleError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemLifeCycleError.set_target_from_instance(source) == True
        assert self.operatingSystemLifeCycleError.targetId == 55
        assert self.operatingSystemLifeCycleError.targetClassUuid == source.uuid
        assert self.operatingSystemLifeCycleError.targetClassName == source.className
        assert self.operatingSystemLifeCycleError.targetClassId == 12
        assert self.operatingSystemLifeCycleError.targetClassCode == 0x120
        assert self.operatingSystemLifeCycleError.targetComponentName == source.componentName
        assert self.operatingSystemLifeCycleError.targetComponentType == source.componentType
        assert self.operatingSystemLifeCycleError.targetSystemId == source.systemId
        assert self.operatingSystemLifeCycleError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLifeCycleError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemLifeCycleError.set_target_from_instance(badSource) == False
        assert self.operatingSystemLifeCycleError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemLifeCycleError.set_target_from_instance(source) == False

        self.operatingSystemLifeCycleError.lock()
        assert self.operatingSystemLifeCycleError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemLifeCycleError.set_target_from_component(source) == True
        assert self.operatingSystemLifeCycleError.targetId == 55
        assert self.operatingSystemLifeCycleError.targetClassUuid == source.uuid
        assert self.operatingSystemLifeCycleError.targetClassName == source.className
        assert self.operatingSystemLifeCycleError.targetClassId == 12
        assert self.operatingSystemLifeCycleError.targetClassCode == 0x120
        assert self.operatingSystemLifeCycleError.targetComponentName == source.componentName
        assert self.operatingSystemLifeCycleError.targetComponentType == source.componentType
        assert self.operatingSystemLifeCycleError.targetSystemId == source.systemId
        assert self.operatingSystemLifeCycleError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemLifeCycleError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemLifeCycleError.set_target_from_component(badSource) == False
        assert self.operatingSystemLifeCycleError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemLifeCycleError.set_target_from_component(source) == False

        self.operatingSystemLifeCycleError.lock()
        assert self.operatingSystemLifeCycleError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemLifeCycleError.update({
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
        assert self.operatingSystemLifeCycleError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemLifeCycleError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemLifeCycleError.targetComponentName == "new component"
        assert self.operatingSystemLifeCycleError.targetComponentType == "soundCard"
        assert self.operatingSystemLifeCycleError.targetSystemId == 8
        assert self.operatingSystemLifeCycleError.targetId == 43
        assert self.operatingSystemLifeCycleError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemLifeCycleError.targetClassName == "NewTarget"
        assert self.operatingSystemLifeCycleError.targetClassId == 11
        assert self.operatingSystemLifeCycleError.targetClassCode == 257
        assert self.operatingSystemLifeCycleError.description == "updated"

        assert self.operatingSystemLifeCycleError.update({"unknownKey": 1}) == False
        assert self.operatingSystemLifeCycleError.update("not_a_dict") == False
        assert self.operatingSystemLifeCycleError.update({"readOnly": True}) == True
        assert self.operatingSystemLifeCycleError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemLifeCycleError.to_dict()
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
        assert data["checksum"] == self.operatingSystemLifeCycleError.checksum
        assert "checksum" not in self.operatingSystemLifeCycleError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemLifeCycleError(readOnly=False)
        assert target.from_dict(self.operatingSystemLifeCycleError.to_dict()) == True
        assert target == self.operatingSystemLifeCycleError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemLifeCycleError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemLifeCycleError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemLifeCycleError)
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
        assert self.operatingSystemLifeCycleError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemLifeCycleError.uuid == "restored-uuid"
        assert self.operatingSystemLifeCycleError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemLifeCycleError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemLifeCycleError.checksum
        assert self.operatingSystemLifeCycleError.restore_identity({}) == False
        assert self.operatingSystemLifeCycleError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemLifeCycleError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemLifeCycleError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemLifeCycleError.clone()
            assert clone.uuid != self.operatingSystemLifeCycleError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemLifeCycleError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemLifeCycleError = self.build_operatingSystemLifeCycleError(readOnly=True)
        assert lockedOperatingSystemLifeCycleError.unlock() == True
        assert lockedOperatingSystemLifeCycleError.instanceVersion == 2
        assert lockedOperatingSystemLifeCycleError.unlock() == False
        assert lockedOperatingSystemLifeCycleError.instanceVersion == 2
