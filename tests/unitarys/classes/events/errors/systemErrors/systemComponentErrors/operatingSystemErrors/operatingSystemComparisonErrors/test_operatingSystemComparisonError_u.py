"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.operatingSystemComparisonError import *

class Test_operatingSystemComparisonError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemComparisonError

            attribute:
                operatingSystemComparisonError: class to test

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

    def build_operatingSystemComparisonError(self, readOnly: bool = False):
        return OperatingSystemComparisonError(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="operatingSystemComparisonError",
            event="operating system comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemComparisonError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemComparisonError",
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
            self.operatingSystemComparisonError = self.build_operatingSystemComparisonError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemComparisonError, OperatingSystemComparisonError)
        assert isinstance(self.operatingSystemComparisonError, OperatingSystemError)
        assert isinstance(self.operatingSystemComparisonError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemComparisonError, SystemComponentComparisonError)
        assert isinstance(self.operatingSystemComparisonError, SystemComponentError)
        assert isinstance(self.operatingSystemComparisonError, SystemComponentEvent)
        assert isinstance(self.operatingSystemComparisonError, ClassComparisonError)
        assert isinstance(self.operatingSystemComparisonError, ClassComparisonEvent)
        assert isinstance(self.operatingSystemComparisonError, ClassError)
        assert isinstance(self.operatingSystemComparisonError, ClassEvent)
        assert isinstance(self.operatingSystemComparisonError, Error)
        assert isinstance(self.operatingSystemComparisonError, Event)
        assert isinstance(self.operatingSystemComparisonError, MainClass)
        assert isinstance(self.operatingSystemComparisonError, Exception)

        assert self.operatingSystemComparisonError.id == 1
        assert self.operatingSystemComparisonError.comparedId == 50
        assert self.operatingSystemComparisonError.comparedClassUuid == "test-compared-uuid"
        assert self.operatingSystemComparisonError.comparedClassName == "TestCompared"
        assert self.operatingSystemComparisonError.comparedClassId == 14
        assert self.operatingSystemComparisonError.comparedClassCode == 320
        assert self.operatingSystemComparisonError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemComparisonError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemComparisonError.targetComponentName == "test component"
        assert self.operatingSystemComparisonError.targetComponentType == "graphicCard"
        assert self.operatingSystemComparisonError.targetSystemId == 7
        assert self.operatingSystemComparisonError.targetId == 42
        assert self.operatingSystemComparisonError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemComparisonError.targetClassName == "TestTarget"
        assert self.operatingSystemComparisonError.targetClassId == 10
        assert self.operatingSystemComparisonError.targetClassCode == 256
        assert self.operatingSystemComparisonError.eventType == "operatingSystemComparisonError"
        assert self.operatingSystemComparisonError.event == "operating system comparison error"
        assert self.operatingSystemComparisonError.classType == "OperatingSystemComparisonError"
        assert self.operatingSystemComparisonError.className == "OperatingSystemComparisonError"
        assert self.operatingSystemComparisonError.isConform == True

    def test_creation(self):
        defaultOperatingSystemComparisonError = OperatingSystemComparisonError()
        assert defaultOperatingSystemComparisonError.id == 0
        assert defaultOperatingSystemComparisonError.readOnly == True
        assert defaultOperatingSystemComparisonError.comparedId == 0
        assert defaultOperatingSystemComparisonError.comparedClassUuid == ""
        assert defaultOperatingSystemComparisonError.comparedClassName == ""
        assert defaultOperatingSystemComparisonError.comparedClassId == 0
        assert defaultOperatingSystemComparisonError.comparedClassCode == 0
        assert defaultOperatingSystemComparisonError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemComparisonError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemComparisonError.targetComponentName == ""
        assert defaultOperatingSystemComparisonError.targetComponentType == ""
        assert defaultOperatingSystemComparisonError.targetSystemId == 0
        assert defaultOperatingSystemComparisonError.targetId == 0
        assert defaultOperatingSystemComparisonError.targetClassUuid == ""
        assert defaultOperatingSystemComparisonError.targetClassName == ""
        assert defaultOperatingSystemComparisonError.targetClassId == 0
        assert defaultOperatingSystemComparisonError.targetClassCode == 0
        assert defaultOperatingSystemComparisonError.eventType == "operatingSystemComparisonError"
        assert defaultOperatingSystemComparisonError.event == "operating system comparison error"
        assert defaultOperatingSystemComparisonError.eventCode == 500
        assert defaultOperatingSystemComparisonError.eventLevel == 2
        assert defaultOperatingSystemComparisonError.classType == "OperatingSystemComparisonError"
        assert defaultOperatingSystemComparisonError.className == "OperatingSystemComparisonError"
        assert defaultOperatingSystemComparisonError.isConform == True

        with self.assertRaises(OperatingSystemComparisonError):
            raise defaultOperatingSystemComparisonError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemComparisonError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemComparisonError
        with self.assertRaises(SystemComponentComparisonError):
            raise defaultOperatingSystemComparisonError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemComparisonError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemComparisonError
        with self.assertRaises(ClassComparisonError):
            raise defaultOperatingSystemComparisonError
        with self.assertRaises(ClassComparisonEvent):
            raise defaultOperatingSystemComparisonError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemComparisonError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemComparisonError
        with self.assertRaises(Error):
            raise defaultOperatingSystemComparisonError
        with self.assertRaises(Event):
            raise defaultOperatingSystemComparisonError

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
                OperatingSystemComparisonError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemComparisonError.to_dict()
        createdOperatingSystemComparisonError = OperatingSystemComparisonError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemComparisonError, OperatingSystemComparisonError)
        assert createdOperatingSystemComparisonError == self.operatingSystemComparisonError
        assert createdOperatingSystemComparisonError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemComparisonError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemComparisonError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemComparisonError = OperatingSystemComparisonError.__init_from_json__(self.operatingSystemComparisonError.to_json())
        assert isinstance(createdOperatingSystemComparisonError, OperatingSystemComparisonError)
        assert createdOperatingSystemComparisonError == self.operatingSystemComparisonError

        with self.assertRaises(TypeError):
            OperatingSystemComparisonError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemComparisonError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemComparisonError = OperatingSystemComparisonError.__init_from_bytes__(self.operatingSystemComparisonError.to_bytes())
        assert isinstance(createdOperatingSystemComparisonError, OperatingSystemComparisonError)
        assert createdOperatingSystemComparisonError == self.operatingSystemComparisonError

        with self.assertRaises(TypeError):
            OperatingSystemComparisonError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemComparisonError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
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
            setattr(self.operatingSystemComparisonError, attributeName, newValue)
            assert getattr(self.operatingSystemComparisonError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemComparisonError, attributeName, badValue)
            assert getattr(self.operatingSystemComparisonError, attributeName) == newValue

            self.operatingSystemComparisonError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemComparisonError, attributeName, newValue)
            self.operatingSystemComparisonError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemComparisonError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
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
            value = getattr(self.operatingSystemComparisonError, attributeName)
            setattr(self.operatingSystemComparisonError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemComparisonError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemComparisonError.check_attributes_conformity() == False
            assert self.operatingSystemComparisonError.isConform == False
            assert str(self.operatingSystemComparisonError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemComparisonError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemComparisonError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemComparisonError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemComparisonError.set_target_from_instance(source) == True
        assert self.operatingSystemComparisonError.targetId == 55
        assert self.operatingSystemComparisonError.targetClassUuid == source.uuid
        assert self.operatingSystemComparisonError.targetClassName == source.className
        assert self.operatingSystemComparisonError.targetClassId == 12
        assert self.operatingSystemComparisonError.targetClassCode == 0x120
        assert self.operatingSystemComparisonError.targetComponentName == source.componentName
        assert self.operatingSystemComparisonError.targetComponentType == source.componentType
        assert self.operatingSystemComparisonError.targetSystemId == source.systemId
        assert self.operatingSystemComparisonError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemComparisonError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemComparisonError.set_target_from_instance(badSource) == False
        assert self.operatingSystemComparisonError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemComparisonError.set_target_from_instance(source) == False

        self.operatingSystemComparisonError.lock()
        assert self.operatingSystemComparisonError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemComparisonError.set_target_from_component(source) == True
        assert self.operatingSystemComparisonError.targetId == 55
        assert self.operatingSystemComparisonError.targetClassUuid == source.uuid
        assert self.operatingSystemComparisonError.targetClassName == source.className
        assert self.operatingSystemComparisonError.targetClassId == 12
        assert self.operatingSystemComparisonError.targetClassCode == 0x120
        assert self.operatingSystemComparisonError.targetComponentName == source.componentName
        assert self.operatingSystemComparisonError.targetComponentType == source.componentType
        assert self.operatingSystemComparisonError.targetSystemId == source.systemId
        assert self.operatingSystemComparisonError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemComparisonError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemComparisonError.set_target_from_component(badSource) == False
        assert self.operatingSystemComparisonError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemComparisonError.set_target_from_component(source) == False

        self.operatingSystemComparisonError.lock()
        assert self.operatingSystemComparisonError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemComparisonError.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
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
        assert self.operatingSystemComparisonError.comparedId == 51
        assert self.operatingSystemComparisonError.comparedClassUuid == "new-compared-uuid"
        assert self.operatingSystemComparisonError.comparedClassName == "NewCompared"
        assert self.operatingSystemComparisonError.comparedClassId == 15
        assert self.operatingSystemComparisonError.comparedClassCode == 321
        assert self.operatingSystemComparisonError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemComparisonError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemComparisonError.targetComponentName == "new component"
        assert self.operatingSystemComparisonError.targetComponentType == "soundCard"
        assert self.operatingSystemComparisonError.targetSystemId == 8
        assert self.operatingSystemComparisonError.targetId == 43
        assert self.operatingSystemComparisonError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemComparisonError.targetClassName == "NewTarget"
        assert self.operatingSystemComparisonError.targetClassId == 11
        assert self.operatingSystemComparisonError.targetClassCode == 257
        assert self.operatingSystemComparisonError.description == "updated"

        assert self.operatingSystemComparisonError.update({"unknownKey": 1}) == False
        assert self.operatingSystemComparisonError.update("not_a_dict") == False
        assert self.operatingSystemComparisonError.update({"readOnly": True}) == True
        assert self.operatingSystemComparisonError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemComparisonError.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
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
        assert data["checksum"] == self.operatingSystemComparisonError.checksum
        assert "checksum" not in self.operatingSystemComparisonError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemComparisonError(readOnly=False)
        assert target.from_dict(self.operatingSystemComparisonError.to_dict()) == True
        assert target == self.operatingSystemComparisonError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemComparisonError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemComparisonError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemComparisonError)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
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
        assert self.operatingSystemComparisonError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemComparisonError.uuid == "restored-uuid"
        assert self.operatingSystemComparisonError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemComparisonError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemComparisonError.checksum
        assert self.operatingSystemComparisonError.restore_identity({}) == False
        assert self.operatingSystemComparisonError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemComparisonError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemComparisonError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemComparisonError.clone()
            assert clone.uuid != self.operatingSystemComparisonError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemComparisonError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemComparisonError = self.build_operatingSystemComparisonError(readOnly=True)
        assert lockedOperatingSystemComparisonError.unlock() == True
        assert lockedOperatingSystemComparisonError.instanceVersion == 2
        assert lockedOperatingSystemComparisonError.unlock() == False
        assert lockedOperatingSystemComparisonError.instanceVersion == 2
