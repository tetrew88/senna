"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.operatingSystemStorageError import *

class Test_operatingSystemStorageError_u(unittest.TestCase):
    """
        testing class of the OperatingSystemStorageError

            attribute:
                operatingSystemStorageError: class to test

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

    def build_operatingSystemStorageError(self, readOnly: bool = False):
        return OperatingSystemStorageError(
            id=1,
            storageName="test storage",
            storageAction="saved",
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
            eventType="operatingSystemStorageError",
            event="operating system storage error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemStorageError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemStorageError",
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
            self.operatingSystemStorageError = self.build_operatingSystemStorageError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.operatingSystemStorageError, OperatingSystemStorageError)
        assert isinstance(self.operatingSystemStorageError, OperatingSystemError)
        assert isinstance(self.operatingSystemStorageError, OperatingSystemEvent)
        assert isinstance(self.operatingSystemStorageError, SystemComponentStorageError)
        assert isinstance(self.operatingSystemStorageError, SystemComponentError)
        assert isinstance(self.operatingSystemStorageError, SystemComponentEvent)
        assert isinstance(self.operatingSystemStorageError, ClassStorageError)
        assert isinstance(self.operatingSystemStorageError, ClassStorageEvent)
        assert isinstance(self.operatingSystemStorageError, ClassError)
        assert isinstance(self.operatingSystemStorageError, ClassEvent)
        assert isinstance(self.operatingSystemStorageError, Error)
        assert isinstance(self.operatingSystemStorageError, Event)
        assert isinstance(self.operatingSystemStorageError, MainClass)
        assert isinstance(self.operatingSystemStorageError, Exception)

        assert self.operatingSystemStorageError.id == 1
        assert self.operatingSystemStorageError.storageName == "test storage"
        assert self.operatingSystemStorageError.storageAction == "saved"
        assert self.operatingSystemStorageError.targetOperatingSystemRelease == "11"
        assert self.operatingSystemStorageError.targetOperatingSystemVersion == "10.0.26100"
        assert self.operatingSystemStorageError.targetComponentName == "test component"
        assert self.operatingSystemStorageError.targetComponentType == "graphicCard"
        assert self.operatingSystemStorageError.targetSystemId == 7
        assert self.operatingSystemStorageError.targetId == 42
        assert self.operatingSystemStorageError.targetClassUuid == "test-target-uuid-1234"
        assert self.operatingSystemStorageError.targetClassName == "TestTarget"
        assert self.operatingSystemStorageError.targetClassId == 10
        assert self.operatingSystemStorageError.targetClassCode == 256
        assert self.operatingSystemStorageError.eventType == "operatingSystemStorageError"
        assert self.operatingSystemStorageError.event == "operating system storage error"
        assert self.operatingSystemStorageError.classType == "OperatingSystemStorageError"
        assert self.operatingSystemStorageError.className == "OperatingSystemStorageError"
        assert self.operatingSystemStorageError.isConform == True

    def test_creation(self):
        defaultOperatingSystemStorageError = OperatingSystemStorageError()
        assert defaultOperatingSystemStorageError.id == 0
        assert defaultOperatingSystemStorageError.readOnly == True
        assert defaultOperatingSystemStorageError.storageName == ""
        assert defaultOperatingSystemStorageError.storageAction == ""
        assert defaultOperatingSystemStorageError.targetOperatingSystemRelease == ""
        assert defaultOperatingSystemStorageError.targetOperatingSystemVersion == ""
        assert defaultOperatingSystemStorageError.targetComponentName == ""
        assert defaultOperatingSystemStorageError.targetComponentType == ""
        assert defaultOperatingSystemStorageError.targetSystemId == 0
        assert defaultOperatingSystemStorageError.targetId == 0
        assert defaultOperatingSystemStorageError.targetClassUuid == ""
        assert defaultOperatingSystemStorageError.targetClassName == ""
        assert defaultOperatingSystemStorageError.targetClassId == 0
        assert defaultOperatingSystemStorageError.targetClassCode == 0
        assert defaultOperatingSystemStorageError.eventType == "operatingSystemStorageError"
        assert defaultOperatingSystemStorageError.event == "operating system storage error"
        assert defaultOperatingSystemStorageError.eventCode == 500
        assert defaultOperatingSystemStorageError.eventLevel == 2
        assert defaultOperatingSystemStorageError.classType == "OperatingSystemStorageError"
        assert defaultOperatingSystemStorageError.className == "OperatingSystemStorageError"
        assert defaultOperatingSystemStorageError.isConform == True

        with self.assertRaises(OperatingSystemStorageError):
            raise defaultOperatingSystemStorageError
        with self.assertRaises(OperatingSystemError):
            raise defaultOperatingSystemStorageError
        with self.assertRaises(OperatingSystemEvent):
            raise defaultOperatingSystemStorageError
        with self.assertRaises(SystemComponentStorageError):
            raise defaultOperatingSystemStorageError
        with self.assertRaises(SystemComponentError):
            raise defaultOperatingSystemStorageError
        with self.assertRaises(SystemComponentEvent):
            raise defaultOperatingSystemStorageError
        with self.assertRaises(ClassStorageError):
            raise defaultOperatingSystemStorageError
        with self.assertRaises(ClassStorageEvent):
            raise defaultOperatingSystemStorageError
        with self.assertRaises(ClassError):
            raise defaultOperatingSystemStorageError
        with self.assertRaises(ClassEvent):
            raise defaultOperatingSystemStorageError
        with self.assertRaises(Error):
            raise defaultOperatingSystemStorageError
        with self.assertRaises(Event):
            raise defaultOperatingSystemStorageError

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
                OperatingSystemStorageError(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.operatingSystemStorageError.to_dict()
        createdOperatingSystemStorageError = OperatingSystemStorageError.__init_from_dict__(validDict)
        assert isinstance(createdOperatingSystemStorageError, OperatingSystemStorageError)
        assert createdOperatingSystemStorageError == self.operatingSystemStorageError
        assert createdOperatingSystemStorageError.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            OperatingSystemStorageError.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStorageError.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdOperatingSystemStorageError = OperatingSystemStorageError.__init_from_json__(self.operatingSystemStorageError.to_json())
        assert isinstance(createdOperatingSystemStorageError, OperatingSystemStorageError)
        assert createdOperatingSystemStorageError == self.operatingSystemStorageError

        with self.assertRaises(TypeError):
            OperatingSystemStorageError.__init_from_json__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStorageError.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdOperatingSystemStorageError = OperatingSystemStorageError.__init_from_bytes__(self.operatingSystemStorageError.to_bytes())
        assert isinstance(createdOperatingSystemStorageError, OperatingSystemStorageError)
        assert createdOperatingSystemStorageError == self.operatingSystemStorageError

        with self.assertRaises(TypeError):
            OperatingSystemStorageError.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            OperatingSystemStorageError.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("storageName", "new storage", 123),
            ("storageAction", "loaded", 123),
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
            setattr(self.operatingSystemStorageError, attributeName, newValue)
            assert getattr(self.operatingSystemStorageError, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.operatingSystemStorageError, attributeName, badValue)
            assert getattr(self.operatingSystemStorageError, attributeName) == newValue

            self.operatingSystemStorageError.lock()
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemStorageError, attributeName, newValue)
            self.operatingSystemStorageError.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.operatingSystemStorageError.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("storageName", 123),
            ("storageAction", 123),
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
            value = getattr(self.operatingSystemStorageError, attributeName)
            setattr(self.operatingSystemStorageError, f"_{attributeName}", badValue)
            assert getattr(self.operatingSystemStorageError, f"check_{attributeName}_conformity")() == False
            assert self.operatingSystemStorageError.check_attributes_conformity() == False
            assert self.operatingSystemStorageError.isConform == False
            assert str(self.operatingSystemStorageError) == NOT_CONFORM_TEXT

            setattr(self.operatingSystemStorageError, f"_{attributeName}", value)
            assert getattr(self.operatingSystemStorageError, f"check_{attributeName}_conformity")() == True
            assert self.operatingSystemStorageError.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.operatingSystemStorageError.set_target_from_instance(source) == True
        assert self.operatingSystemStorageError.targetId == 55
        assert self.operatingSystemStorageError.targetClassUuid == source.uuid
        assert self.operatingSystemStorageError.targetClassName == source.className
        assert self.operatingSystemStorageError.targetClassId == 12
        assert self.operatingSystemStorageError.targetClassCode == 0x120
        assert self.operatingSystemStorageError.targetComponentName == source.componentName
        assert self.operatingSystemStorageError.targetComponentType == source.componentType
        assert self.operatingSystemStorageError.targetSystemId == source.systemId
        assert self.operatingSystemStorageError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStorageError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemStorageError.set_target_from_instance(badSource) == False
        assert self.operatingSystemStorageError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemStorageError.set_target_from_instance(source) == False

        self.operatingSystemStorageError.lock()
        assert self.operatingSystemStorageError.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_component(self):
        source = self.build_source()
        assert self.operatingSystemStorageError.set_target_from_component(source) == True
        assert self.operatingSystemStorageError.targetId == 55
        assert self.operatingSystemStorageError.targetClassUuid == source.uuid
        assert self.operatingSystemStorageError.targetClassName == source.className
        assert self.operatingSystemStorageError.targetClassId == 12
        assert self.operatingSystemStorageError.targetClassCode == 0x120
        assert self.operatingSystemStorageError.targetComponentName == source.componentName
        assert self.operatingSystemStorageError.targetComponentType == source.componentType
        assert self.operatingSystemStorageError.targetSystemId == source.systemId
        assert self.operatingSystemStorageError.targetOperatingSystemRelease == source.operatingSystemRelease
        assert self.operatingSystemStorageError.targetOperatingSystemVersion == source.operatingSystemVersion

        # only a operating system can be the target
        for badSource in [SystemComponent(), "not_an_operating_system", None]:
            assert self.operatingSystemStorageError.set_target_from_component(badSource) == False
        assert self.operatingSystemStorageError.targetId == 55

        source._componentName = 123
        assert self.operatingSystemStorageError.set_target_from_component(source) == False

        self.operatingSystemStorageError.lock()
        assert self.operatingSystemStorageError.set_target_from_component(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.operatingSystemStorageError.update({
            "storageName": "new storage",
            "storageAction": "loaded",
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
        assert self.operatingSystemStorageError.storageName == "new storage"
        assert self.operatingSystemStorageError.storageAction == "loaded"
        assert self.operatingSystemStorageError.targetOperatingSystemRelease == "12"
        assert self.operatingSystemStorageError.targetOperatingSystemVersion == "12.0.1"
        assert self.operatingSystemStorageError.targetComponentName == "new component"
        assert self.operatingSystemStorageError.targetComponentType == "soundCard"
        assert self.operatingSystemStorageError.targetSystemId == 8
        assert self.operatingSystemStorageError.targetId == 43
        assert self.operatingSystemStorageError.targetClassUuid == "new-target-uuid"
        assert self.operatingSystemStorageError.targetClassName == "NewTarget"
        assert self.operatingSystemStorageError.targetClassId == 11
        assert self.operatingSystemStorageError.targetClassCode == 257
        assert self.operatingSystemStorageError.description == "updated"

        assert self.operatingSystemStorageError.update({"unknownKey": 1}) == False
        assert self.operatingSystemStorageError.update("not_a_dict") == False
        assert self.operatingSystemStorageError.update({"readOnly": True}) == True
        assert self.operatingSystemStorageError.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.operatingSystemStorageError.to_dict()
        assert data["storageName"] == "test storage"
        assert data["storageAction"] == "saved"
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
        assert data["checksum"] == self.operatingSystemStorageError.checksum
        assert "checksum" not in self.operatingSystemStorageError.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = OperatingSystemStorageError(readOnly=False)
        assert target.from_dict(self.operatingSystemStorageError.to_dict()) == True
        assert target == self.operatingSystemStorageError

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.operatingSystemStorageError.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.operatingSystemStorageError.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.operatingSystemStorageError)
        assert "storageName: test storage" in text
        assert "storageAction: saved" in text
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
        assert self.operatingSystemStorageError.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.operatingSystemStorageError.uuid == "restored-uuid"
        assert self.operatingSystemStorageError.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.operatingSystemStorageError.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.operatingSystemStorageError.checksum
        assert self.operatingSystemStorageError.restore_identity({}) == False
        assert self.operatingSystemStorageError.checksum == checksum

        with self.assertRaises(TypeError):
            self.operatingSystemStorageError.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.operatingSystemStorageError.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.operatingSystemStorageError.clone()
            assert clone.uuid != self.operatingSystemStorageError.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.operatingSystemStorageError.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedOperatingSystemStorageError = self.build_operatingSystemStorageError(readOnly=True)
        assert lockedOperatingSystemStorageError.unlock() == True
        assert lockedOperatingSystemStorageError.instanceVersion == 2
        assert lockedOperatingSystemStorageError.unlock() == False
        assert lockedOperatingSystemStorageError.instanceVersion == 2
