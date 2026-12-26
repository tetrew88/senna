"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.systemComparisonError import *

class Test_systemComparisonError_u(unittest.TestCase):
    """
        testing class of the SystemComparisonError

            attribute:
                systemComparisonError: class to test

            test list:
                class_conformity
                creation
                __init_from_dict__
                __init_from_json__
                __init_from_bytes__
                properties
                check_attributes_conformity
                set_target_from_instance
                set_target_from_system
                update
                to_dict
                from_dict
                __str__
                restore_identity
                clone_new_identity_same_content
                unlock_updates_version_only_when_locked
    """

    def build_systemComparisonError(self, readOnly: bool = False):
        return SystemComparisonError(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComparisonError",
            event="system comparison error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComparisonError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComparisonError",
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
            self.systemComparisonError = self.build_systemComparisonError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.systemComparisonError, SystemComparisonError)
        assert isinstance(self.systemComparisonError, SystemError)
        assert isinstance(self.systemComparisonError, SystemEvent)
        assert isinstance(self.systemComparisonError, ClassComparisonError)
        assert isinstance(self.systemComparisonError, ClassComparisonEvent)
        assert isinstance(self.systemComparisonError, ClassError)
        assert isinstance(self.systemComparisonError, ClassEvent)
        assert isinstance(self.systemComparisonError, Error)
        assert isinstance(self.systemComparisonError, Event)
        assert isinstance(self.systemComparisonError, MainClass)
        assert isinstance(self.systemComparisonError, Exception)

        assert self.systemComparisonError.id == 1
        assert self.systemComparisonError.comparedId == 50
        assert self.systemComparisonError.comparedClassUuid == "test-compared-uuid"
        assert self.systemComparisonError.comparedClassName == "TestCompared"
        assert self.systemComparisonError.comparedClassId == 14
        assert self.systemComparisonError.comparedClassCode == 320
        assert self.systemComparisonError.targetSystemName == "office-computer"
        assert self.systemComparisonError.targetSystemMachine == "AMD64"
        assert self.systemComparisonError.targetSystemComponentCount == 4
        assert self.systemComparisonError.targetId == 42
        assert self.systemComparisonError.targetClassUuid == "test-target-uuid-1234"
        assert self.systemComparisonError.targetClassName == "TestTarget"
        assert self.systemComparisonError.targetClassId == 10
        assert self.systemComparisonError.targetClassCode == 256
        assert self.systemComparisonError.eventType == "systemComparisonError"
        assert self.systemComparisonError.event == "system comparison error"
        assert self.systemComparisonError.classType == "SystemComparisonError"
        assert self.systemComparisonError.className == "SystemComparisonError"
        assert self.systemComparisonError.isConform == True

    def test_creation(self):
        defaultSystemComparisonError = SystemComparisonError()
        assert defaultSystemComparisonError.id == 0
        assert defaultSystemComparisonError.readOnly == True
        assert defaultSystemComparisonError.comparedId == 0
        assert defaultSystemComparisonError.comparedClassUuid == ""
        assert defaultSystemComparisonError.comparedClassName == ""
        assert defaultSystemComparisonError.comparedClassId == 0
        assert defaultSystemComparisonError.comparedClassCode == 0
        assert defaultSystemComparisonError.targetSystemName == ""
        assert defaultSystemComparisonError.targetSystemMachine == ""
        assert defaultSystemComparisonError.targetSystemComponentCount == 0
        assert defaultSystemComparisonError.targetId == 0
        assert defaultSystemComparisonError.targetClassUuid == ""
        assert defaultSystemComparisonError.targetClassName == ""
        assert defaultSystemComparisonError.targetClassId == 0
        assert defaultSystemComparisonError.targetClassCode == 0
        assert defaultSystemComparisonError.eventType == "systemComparisonError"
        assert defaultSystemComparisonError.event == "system comparison error"
        assert defaultSystemComparisonError.eventCode == 500
        assert defaultSystemComparisonError.eventLevel == 2
        assert defaultSystemComparisonError.classType == "SystemComparisonError"
        assert defaultSystemComparisonError.className == "SystemComparisonError"
        assert defaultSystemComparisonError.isConform == True

        with self.assertRaises(SystemComparisonError):
            raise defaultSystemComparisonError
        with self.assertRaises(SystemError):
            raise defaultSystemComparisonError
        with self.assertRaises(SystemEvent):
            raise defaultSystemComparisonError
        with self.assertRaises(ClassComparisonError):
            raise defaultSystemComparisonError
        with self.assertRaises(ClassComparisonEvent):
            raise defaultSystemComparisonError
        with self.assertRaises(ClassError):
            raise defaultSystemComparisonError
        with self.assertRaises(ClassEvent):
            raise defaultSystemComparisonError
        with self.assertRaises(Error):
            raise defaultSystemComparisonError
        with self.assertRaises(Event):
            raise defaultSystemComparisonError

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            with self.assertRaises(TypeError):
                SystemComparisonError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.systemComparisonError.to_dict()
        createdSystemComparisonError = SystemComparisonError.__init_from_dict__(validDict)
        assert isinstance(createdSystemComparisonError, SystemComparisonError)
        assert createdSystemComparisonError == self.systemComparisonError
        assert createdSystemComparisonError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            SystemComparisonError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            SystemComparisonError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdSystemComparisonError = SystemComparisonError.__init_from_json__(self.systemComparisonError.to_json())
        assert isinstance(createdSystemComparisonError, SystemComparisonError)
        assert createdSystemComparisonError == self.systemComparisonError

        with self.assertRaises(TypeError):
            SystemComparisonError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            SystemComparisonError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdSystemComparisonError = SystemComparisonError.__init_from_bytes__(self.systemComparisonError.to_bytes())
        assert isinstance(createdSystemComparisonError, SystemComparisonError)
        assert createdSystemComparisonError == self.systemComparisonError

        with self.assertRaises(TypeError):
            SystemComparisonError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            SystemComparisonError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("comparedId", 51, "bad_int"),
            ("comparedClassUuid", "new-compared-uuid", 123),
            ("comparedClassName", "NewCompared", 123),
            ("comparedClassId", 15, "bad_int"),
            ("comparedClassCode", 321, "bad_int"),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.systemComparisonError, attributeName, newValue)
            assert getattr(self.systemComparisonError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.systemComparisonError, attributeName, badValue)
            assert getattr(self.systemComparisonError, attributeName) == newValue

            self.systemComparisonError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.systemComparisonError, attributeName, newValue)
            self.systemComparisonError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.systemComparisonError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("comparedId", "bad_int"),
            ("comparedClassUuid", 123),
            ("comparedClassName", 123),
            ("comparedClassId", "bad_int"),
            ("comparedClassCode", "bad_int"),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.systemComparisonError, attributeName)
            setattr(self.systemComparisonError, f"_{attributeName}", badValue)
            assert getattr(self.systemComparisonError, f"check_{attributeName}_conformity")() == False
            assert self.systemComparisonError.check_attributes_conformity() == False
            assert self.systemComparisonError.isConform == False
            assert str(self.systemComparisonError) == NOT_CONFORM_TEXT

            setattr(self.systemComparisonError, f"_{attributeName}", value)
            assert getattr(self.systemComparisonError, f"check_{attributeName}_conformity")() == True
            assert self.systemComparisonError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.systemComparisonError.set_target_from_instance(source) == True
        assert self.systemComparisonError.targetId == 55
        assert self.systemComparisonError.targetClassUuid == source.uuid
        assert self.systemComparisonError.targetClassName == source.className
        assert self.systemComparisonError.targetClassId == 12
        assert self.systemComparisonError.targetClassCode == 0x120
        assert self.systemComparisonError.targetSystemName == source.systemName
        assert self.systemComparisonError.targetSystemMachine == source.systemMachine
        assert self.systemComparisonError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemComparisonError.set_target_from_instance(badSource) == False
        assert self.systemComparisonError.targetId == 55

        source._systemName = 123
        assert self.systemComparisonError.set_target_from_instance(source) == False

        self.systemComparisonError.lock()
        assert self.systemComparisonError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.systemComparisonError.set_target_from_system(source) == True
        assert self.systemComparisonError.targetId == 55
        assert self.systemComparisonError.targetClassUuid == source.uuid
        assert self.systemComparisonError.targetClassName == source.className
        assert self.systemComparisonError.targetClassId == 12
        assert self.systemComparisonError.targetClassCode == 0x120
        assert self.systemComparisonError.targetSystemName == source.systemName
        assert self.systemComparisonError.targetSystemMachine == source.systemMachine
        assert self.systemComparisonError.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.systemComparisonError.set_target_from_system(badSource) == False
        assert self.systemComparisonError.targetId == 55

        source._systemName = 123
        assert self.systemComparisonError.set_target_from_system(source) == False

        self.systemComparisonError.lock()
        assert self.systemComparisonError.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.systemComparisonError.update({
            "comparedId": 51,
            "comparedClassUuid": "new-compared-uuid",
            "comparedClassName": "NewCompared",
            "comparedClassId": 15,
            "comparedClassCode": 321,
            "targetSystemName": "new-computer",
            "targetSystemMachine": "arm64",
            "targetSystemComponentCount": 5,
            "targetId": 43,
            "targetClassUuid": "new-target-uuid",
            "targetClassName": "NewTarget",
            "targetClassId": 11,
            "targetClassCode": 257,
            "description": "updated"
        }) == True
        assert self.systemComparisonError.comparedId == 51
        assert self.systemComparisonError.comparedClassUuid == "new-compared-uuid"
        assert self.systemComparisonError.comparedClassName == "NewCompared"
        assert self.systemComparisonError.comparedClassId == 15
        assert self.systemComparisonError.comparedClassCode == 321
        assert self.systemComparisonError.targetSystemName == "new-computer"
        assert self.systemComparisonError.targetSystemMachine == "arm64"
        assert self.systemComparisonError.targetSystemComponentCount == 5
        assert self.systemComparisonError.targetId == 43
        assert self.systemComparisonError.targetClassUuid == "new-target-uuid"
        assert self.systemComparisonError.targetClassName == "NewTarget"
        assert self.systemComparisonError.targetClassId == 11
        assert self.systemComparisonError.targetClassCode == 257
        assert self.systemComparisonError.description == "updated"

        assert self.systemComparisonError.update({"unknownKey": 1}) == False
        assert self.systemComparisonError.update("not_a_dict") == False
        assert self.systemComparisonError.update({"readOnly": True}) == True
        assert self.systemComparisonError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.systemComparisonError.to_dict()
        assert data["comparedId"] == 50
        assert data["comparedClassUuid"] == "test-compared-uuid"
        assert data["comparedClassName"] == "TestCompared"
        assert data["comparedClassId"] == 14
        assert data["comparedClassCode"] == 320
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.systemComparisonError.checksum
        assert "checksum" not in self.systemComparisonError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = SystemComparisonError(readOnly=False)
        assert target.from_dict(self.systemComparisonError.to_dict()) == True
        assert target == self.systemComparisonError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.systemComparisonError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.systemComparisonError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.systemComparisonError)
        assert "comparedId: 50" in text
        assert "comparedClassUuid: test-compared-uuid" in text
        assert "comparedClassName: TestCompared" in text
        assert "comparedClassId: 14" in text
        assert "comparedClassCode: 320" in text
        assert "targetSystemName: office-computer" in text
        assert "targetSystemMachine: AMD64" in text
        assert "targetSystemComponentCount: 4" in text
        assert "targetId: 42" in text
        assert "targetClassUuid: test-target-uuid-1234" in text
        assert "targetClassName: TestTarget" in text
        assert "targetClassId: 10" in text
        assert "targetClassCode: 256" in text

    """identity tests"""
    def test_restore_identity(self):
        assert self.systemComparisonError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.systemComparisonError.uuid == "restored-uuid"
        assert self.systemComparisonError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.systemComparisonError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.systemComparisonError.checksum
        assert self.systemComparisonError.restore_identity({}) == False
        assert self.systemComparisonError.checksum == checksum

        with self.assertRaises(TypeError):
            self.systemComparisonError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.systemComparisonError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.systemComparisonError.clone()
            assert clone.uuid != self.systemComparisonError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.systemComparisonError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedSystemComparisonError = self.build_systemComparisonError(readOnly=True)
        assert lockedSystemComparisonError.unlock() == True
        assert lockedSystemComparisonError.instanceVersion == 2
        assert lockedSystemComparisonError.unlock() == False
        assert lockedSystemComparisonError.instanceVersion == 2
