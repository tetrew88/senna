"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemSerializationErrors.operatingSystemSerializationError import *

class Test_operatingSystemSerializationError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemSerializationError

            attribute:
                operatingSystemSerializationError: class to test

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

    def build_operatingSystemSerializationError(self, readOnly: bool = False):
        return OperatingSystemSerializationError(
            id=1,
            serializationFormat="json",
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
            eventType="operatingSystemSerializationError",
            event="operating system serialization error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemSerializationError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemSerializationError",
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
            self.operatingSystemSerializationError = self.build_operatingSystemSerializationError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemSerializationError, OperatingSystemSerializationError)
        assert isinstance(self.operatingSystemSerializationError, OperatingSystemError)
        assert isinstance(self.operatingSystemSerializationError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemSerializationError, SystemComponentSerializationError)
        assert isinstance(self.operatingSystemSerializationError, SystemComponentError)
        assert isinstance(self.operatingSystemSerializationError, SystemComponentEvent)
        assert isinstance(self.operatingSystemSerializationError, ClassSerializationError)
        assert isinstance(self.operatingSystemSerializationError, ClassSerializationEvent)
        assert isinstance(self.operatingSystemSerializationError, ClassError)
        assert isinstance(self.operatingSystemSerializationError, ClassEvent)
        assert isinstance(self.operatingSystemSerializationError, Error)
        assert isinstance(self.operatingSystemSerializationError, Event)
        assert isinstance(self.operatingSystemSerializationError, MainClass)
        assert isinstance(self.operatingSystemSerializationError, Exception)

        assert self.operatingSystemSerializationError.id == 1
        assert self.operatingSystemSerializationError.serializationFormat == "json"
        assert self.operatingSystemSerializationError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemSerializationError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemSerializationError.targetComponentName == "test component"
        assert self.operatingSystemSerializationError.targetComponentType == "graphicCard"
        assert self.operatingSystemSerializationError.targetSystemId == 7
        assert self.operatingSystemSerializationError.targetId == 42
        assert self.operatingSystemSerializationError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemSerializationError.targetClassName == "TestTarget"
        assert self.operatingSystemSerializationError.targetClassId == 10
        assert self.operatingSystemSerializationError.targetClassCode == 256
        assert self.operatingSystemSerializationError.eventType == "operatingSystemSerializationError"
        assert self.operatingSystemSerializationError.event == "operating system serialization error"
        assert self.operatingSystemSerializationError.classType == "OperatingSystemSerializationError"
        assert self.operatingSystemSerializationError.className == "OperatingSystemSerializationError"
        assert self.operatingSystemSerializationError.isConform == True

    def test_creation(self):
        defaultOperatingSystemSerializationError = OperatingSystemSerializationError()
        assert defaultOperatingSystemSerializationError.id == 0
        assert defaultOperatingSystemSerializationError.readOnly == True
        assert defaultOperatingSystemSerializationError.serializationFormat == "json"
        assert defaultOperatingSystemSerializationError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemSerializationError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemSerializationError.targetComponentName == ""
        assert defaultOperatingSystemSerializationError.targetComponentType == ""
        assert defaultOperatingSystemSerializationError.targetSystemId == 0
        assert defaultOperatingSystemSerializationError.targetId == 0
        assert defaultOperatingSystemSerializationError.targetClassUuid == ""
        assert defaultOperatingSystemSerializationError.targetClassName == ""
        assert defaultOperatingSystemSerializationError.targetClassId == 0
        assert defaultOperatingSystemSerializationError.targetClassCode == 0
        assert defaultOperatingSystemSerializationError.eventType == "operatingSystemSerializationError"
        assert defaultOperatingSystemSerializationError.event == "operating system serialization error"
        assert defaultOperatingSystemSerializationError.eventCode == 500
        assert defaultOperatingSystemSerializationError.eventLevel == 2
        assert defaultOperatingSystemSerializationError.classType == "OperatingSystemSerializationError"
        assert defaultOperatingSystemSerializationError.className == "OperatingSystemSerializationError"
        assert defaultOperatingSystemSerializationError.isConform == True

        with self.assertRaises(OperatingSystemSerializationError):
            raise defaultOperatingSystemSerializationError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemSerializationError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemSerializationError
        with self.assertRaises(SystemComponentSerializationError):
            raise defaultOperatingSystemSerializationError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemSerializationError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemSerializationError
        with self.assertRaises(ClassSerializationError):
            raise defaultOperatingSystemSerializationError
        with self.assertRaises(ClassSerializationEvent):
            raise defaultOperatingSystemSerializationError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemSerializationError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemSerializationError
        with self.assertRaises(Error):
            raise defaultOperatingSystemSerializationError
        with self.assertRaises(Event):
            raise defaultOperatingSystemSerializationError

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
                OperatingSystemSerializationError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemSerializationError.to_dict()
        createdOperatingSystemSerializationError = OperatingSystemSerializationError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemSerializationError, OperatingSystemSerializationError)
        assert createdOperatingSystemSerializationError == self.operatingSystemSerializationError
        assert createdOperatingSystemSerializationError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemSerializationError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSerializationError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemSerializationError = OperatingSystemSerializationError.__init_from_json__(self.operatingSystemSerializationError.to_json())
        assert isinstance(createdOperatingSystemSerializationError, OperatingSystemSerializationError)
        assert createdOperatingSystemSerializationError == self.operatingSystemSerializationError

        with self.assertRaises(TypeError):
            OperatingSystemSerializationError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSerializationError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemSerializationError = OperatingSystemSerializationError.__init_from_bytes__(self.operatingSystemSerializationError.to_bytes())
        assert isinstance(createdOperatingSystemSerializationError, OperatingSystemSerializationError)
        assert createdOperatingSystemSerializationError == self.operatingSystemSerializationError

        with self.assertRaises(TypeError):
            OperatingSystemSerializationError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemSerializationError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("serializationFormat", "bytes", 123),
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
            setattr(self.operatingSystemSerializationError, attributeName, newValue)
            assert getattr(self.operatingSystemSerializationError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemSerializationError, attributeName, badValue)
            assert getattr(self.operatingSystemSerializationError, attributeName) == newValue

            self.operatingSystemSerializationError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemSerializationError, attributeName, newValue)
            self.operatingSystemSerializationError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemSerializationError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("serializationFormat", 123),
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
            value = getattr(self.operatingSystemSerializationError, attributeName)
            setattr(self.operatingSystemSerializationError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemSerializationError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemSerializationError.check_attributes_conformity() == False
            assert self.operatingSystemSerializationError.isConform == False
            assert str(self.operatingSystemSerializationError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemSerializationError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemSerializationError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemSerializationError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemSerializationError.set_target_from_instance(source) == True
        assert self.operatingSystemSerializationError.targetId == 55
        assert self.operatingSystemSerializationError.targetClassUuid == source.uuid
        assert self.operatingSystemSerializationError.targetClassName == source.className
        assert self.operatingSystemSerializationError.targetClassId == 12
        assert self.operatingSystemSerializationError.targetClassCode == 0x120
        assert self.operatingSystemSerializationError.targetComponentName == source.componentName
        assert self.operatingSystemSerializationError.targetComponentType == source.componentType
        assert self.operatingSystemSerializationError.targetSystemId == source.systemId
        assert self.operatingSystemSerializationError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSerializationError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemSerializationError.set_target_from_instance(badSource) == False
        assert self.operatingSystemSerializationError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemSerializationError.set_target_from_instance(source) == False

        self.operatingSystemSerializationError.lock()
        assert self.operatingSystemSerializationError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemSerializationError.set_target_from_component(source) == True
        assert self.operatingSystemSerializationError.targetId == 55
        assert self.operatingSystemSerializationError.targetClassUuid == source.uuid
        assert self.operatingSystemSerializationError.targetClassName == source.className
        assert self.operatingSystemSerializationError.targetClassId == 12
        assert self.operatingSystemSerializationError.targetClassCode == 0x120
        assert self.operatingSystemSerializationError.targetComponentName == source.componentName
        assert self.operatingSystemSerializationError.targetComponentType == source.componentType
        assert self.operatingSystemSerializationError.targetSystemId == source.systemId
        assert self.operatingSystemSerializationError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemSerializationError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemSerializationError.set_target_from_component(badSource) == False
        assert self.operatingSystemSerializationError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemSerializationError.set_target_from_component(source) == False

        self.operatingSystemSerializationError.lock()
        assert self.operatingSystemSerializationError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemSerializationError.update({
            "serializationFormat": "bytes",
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
        assert self.operatingSystemSerializationError.serializationFormat == "bytes"
        assert self.operatingSystemSerializationError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemSerializationError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemSerializationError.targetComponentName == "new component"
        assert self.operatingSystemSerializationError.targetComponentType == "soundCard"
        assert self.operatingSystemSerializationError.targetSystemId == 8
        assert self.operatingSystemSerializationError.targetId == 43
        assert self.operatingSystemSerializationError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemSerializationError.targetClassName == "NewTarget"
        assert self.operatingSystemSerializationError.targetClassId == 11
        assert self.operatingSystemSerializationError.targetClassCode == 257
        assert self.operatingSystemSerializationError.description == "updated"

        assert self.operatingSystemSerializationError.update({"unknownKey": 1}) == False
        assert self.operatingSystemSerializationError.update("not_a_dict") == False
        assert self.operatingSystemSerializationError.update({"readOnly": True}) == True
        assert self.operatingSystemSerializationError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemSerializationError.to_dict()
        assert data["serializationFormat"] == "json"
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
        assert data["checksum"] == self.operatingSystemSerializationError.checksum
        assert "checksum" not in self.operatingSystemSerializationError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemSerializationError(readOnly=False)
        assert target.from_dict(self.operatingSystemSerializationError.to_dict()) == True
        assert target == self.operatingSystemSerializationError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemSerializationError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemSerializationError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemSerializationError)
        assert "serializationFormat: json" in text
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
        assert self.operatingSystemSerializationError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemSerializationError.uuid == "restored-uuid"
        assert self.operatingSystemSerializationError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemSerializationError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemSerializationError.checksum
        assert self.operatingSystemSerializationError.restore_identity({}) == False
        assert self.operatingSystemSerializationError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemSerializationError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemSerializationError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemSerializationError.clone()
            assert clone.uuid != self.operatingSystemSerializationError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemSerializationError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemSerializationError = self.build_operatingSystemSerializationError(readOnly=True)
        assert lockedOperatingSystemSerializationError.unlock() == True
        assert lockedOperatingSystemSerializationError.instanceVersion == 2
        assert lockedOperatingSystemSerializationError.unlock() == False
        assert lockedOperatingSystemSerializationError.instanceVersion == 2
