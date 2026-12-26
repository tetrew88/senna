"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemError import *

class Test_operatingSystemError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemError

            attribute:
                operatingSystemError: class to test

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

    def build_operatingSystemError(self, readOnly: bool = False):
        return OperatingSystemError(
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
            eventType="operatingSystemError",
            event="operating system error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemError",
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
            self.operatingSystemError = self.build_operatingSystemError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemError, OperatingSystemError)
        assert isinstance(self.operatingSystemError, SystemComponentError)
        assert isinstance(self.operatingSystemError, ClassError)
        assert isinstance(self.operatingSystemError, Error)
        assert isinstance(self.operatingSystemError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemError, SystemComponentEvent)
        assert isinstance(self.operatingSystemError, ClassEvent)
        assert isinstance(self.operatingSystemError, Event)
        assert isinstance(self.operatingSystemError, MainClass)
        assert isinstance(self.operatingSystemError, Exception)

        assert self.operatingSystemError.id == 1
        assert self.operatingSystemError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemError.targetComponentName == "test component"
        assert self.operatingSystemError.targetComponentType == "graphicCard"
        assert self.operatingSystemError.targetSystemId == 7
        assert self.operatingSystemError.targetId == 42
        assert self.operatingSystemError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemError.targetClassName == "TestTarget"
        assert self.operatingSystemError.targetClassId == 10
        assert self.operatingSystemError.targetClassCode == 256
        assert self.operatingSystemError.eventType == "operatingSystemError"
        assert self.operatingSystemError.event == "operating system error"
        assert self.operatingSystemError.classType == "OperatingSystemError"
        assert self.operatingSystemError.className == "OperatingSystemError"
        assert self.operatingSystemError.isConform == True

    def test_creation(self):
        defaultOperatingSystemError = OperatingSystemError()
        assert defaultOperatingSystemError.id == 0
        assert defaultOperatingSystemError.readOnly == True
        assert defaultOperatingSystemError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemError.targetComponentName == ""
        assert defaultOperatingSystemError.targetComponentType == ""
        assert defaultOperatingSystemError.targetSystemId == 0
        assert defaultOperatingSystemError.targetId == 0
        assert defaultOperatingSystemError.targetClassUuid == ""
        assert defaultOperatingSystemError.targetClassName == ""
        assert defaultOperatingSystemError.targetClassId == 0
        assert defaultOperatingSystemError.targetClassCode == 0
        assert defaultOperatingSystemError.eventType == "operatingSystemError"
        assert defaultOperatingSystemError.event == "operating system error"
        assert defaultOperatingSystemError.eventCode == 0
        assert defaultOperatingSystemError.eventLevel == 0
        assert defaultOperatingSystemError.classType == "OperatingSystemError"
        assert defaultOperatingSystemError.className == "OperatingSystemError"
        assert defaultOperatingSystemError.isConform == True

        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemError
        with self.assertRaises(Error):
            raise defaultOperatingSystemError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemError
        with self.assertRaises(Event):
            raise defaultOperatingSystemError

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
                OperatingSystemError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemError.to_dict()
        createdOperatingSystemError = OperatingSystemError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemError, OperatingSystemError)
        assert createdOperatingSystemError == self.operatingSystemError
        assert createdOperatingSystemError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemError = OperatingSystemError.__init_from_json__(self.operatingSystemError.to_json())
        assert isinstance(createdOperatingSystemError, OperatingSystemError)
        assert createdOperatingSystemError == self.operatingSystemError

        with self.assertRaises(TypeError):
            OperatingSystemError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemError = OperatingSystemError.__init_from_bytes__(self.operatingSystemError.to_bytes())
        assert isinstance(createdOperatingSystemError, OperatingSystemError)
        assert createdOperatingSystemError == self.operatingSystemError

        with self.assertRaises(TypeError):
            OperatingSystemError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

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
            setattr(self.operatingSystemError, attributeName, newValue)
            assert getattr(self.operatingSystemError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemError, attributeName, badValue)
            assert getattr(self.operatingSystemError, attributeName) == newValue

            self.operatingSystemError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemError, attributeName, newValue)
            self.operatingSystemError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemError.check_attributes_conformity() == True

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
            value = getattr(self.operatingSystemError, attributeName)
            setattr(self.operatingSystemError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemError.check_attributes_conformity() == False
            assert self.operatingSystemError.isConform == False
            assert str(self.operatingSystemError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemError.set_target_from_instance(source) == True
        assert self.operatingSystemError.targetId == 55
        assert self.operatingSystemError.targetClassUuid == source.uuid
        assert self.operatingSystemError.targetClassName == source.className
        assert self.operatingSystemError.targetClassId == 12
        assert self.operatingSystemError.targetClassCode == 0x120
        assert self.operatingSystemError.targetComponentName == source.componentName
        assert self.operatingSystemError.targetComponentType == source.componentType
        assert self.operatingSystemError.targetSystemId == source.systemId
        assert self.operatingSystemError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemError.set_target_from_instance(badSource) == False
        assert self.operatingSystemError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemError.set_target_from_instance(source) == False

        self.operatingSystemError.lock()
        assert self.operatingSystemError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemError.set_target_from_component(source) == True
        assert self.operatingSystemError.targetId == 55
        assert self.operatingSystemError.targetClassUuid == source.uuid
        assert self.operatingSystemError.targetClassName == source.className
        assert self.operatingSystemError.targetClassId == 12
        assert self.operatingSystemError.targetClassCode == 0x120
        assert self.operatingSystemError.targetComponentName == source.componentName
        assert self.operatingSystemError.targetComponentType == source.componentType
        assert self.operatingSystemError.targetSystemId == source.systemId
        assert self.operatingSystemError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemError.set_target_from_component(badSource) == False
        assert self.operatingSystemError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemError.set_target_from_component(source) == False

        self.operatingSystemError.lock()
        assert self.operatingSystemError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemError.update({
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
        assert self.operatingSystemError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemError.targetComponentName == "new component"
        assert self.operatingSystemError.targetComponentType == "soundCard"
        assert self.operatingSystemError.targetSystemId == 8
        assert self.operatingSystemError.targetId == 43
        assert self.operatingSystemError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemError.targetClassName == "NewTarget"
        assert self.operatingSystemError.targetClassId == 11
        assert self.operatingSystemError.targetClassCode == 257
        assert self.operatingSystemError.description == "updated"

        assert self.operatingSystemError.update({"unknownKey": 1}) == False
        assert self.operatingSystemError.update("not_a_dict") == False
        assert self.operatingSystemError.update({"readOnly": True}) == True
        assert self.operatingSystemError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemError.to_dict()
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
        assert data["checksum"] == self.operatingSystemError.checksum
        assert "checksum" not in self.operatingSystemError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemError(readOnly=False)
        assert target.from_dict(self.operatingSystemError.to_dict()) == True
        assert target == self.operatingSystemError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemError)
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
        assert self.operatingSystemError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemError.uuid == "restored-uuid"
        assert self.operatingSystemError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemError.checksum
        assert self.operatingSystemError.restore_identity({}) == False
        assert self.operatingSystemError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemError.clone()
            assert clone.uuid != self.operatingSystemError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemError = self.build_operatingSystemError(readOnly=True)
        assert lockedOperatingSystemError.unlock() == True
        assert lockedOperatingSystemError.instanceVersion == 2
        assert lockedOperatingSystemError.unlock() == False
        assert lockedOperatingSystemError.instanceVersion == 2
