"""extra import"""
import json
import unittest
from datetime import datetime, timezone

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemExtraData import *

class Test_failedUpdateSystemExtraData_u(unittest.TestCase):
    """
        testing class of the FailedUpdateSystemExtraData

            attribute:
                failedUpdateSystemExtraData: class to test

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

    def build_failedUpdateSystemExtraData(self, readOnly: bool = False):
        return FailedUpdateSystemExtraData(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedUpdateSystemExtraData",
            event="failed update system extra data",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemExtraData",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemExtraData",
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
            self.failedUpdateSystemExtraData = self.build_failedUpdateSystemExtraData()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_class_conformity(self):
        assert isinstance(self.failedUpdateSystemExtraData, FailedUpdateSystemExtraData)
        assert isinstance(self.failedUpdateSystemExtraData, SystemMetadataError)
        assert isinstance(self.failedUpdateSystemExtraData, SystemError)
        assert isinstance(self.failedUpdateSystemExtraData, SystemEvent)
        assert isinstance(self.failedUpdateSystemExtraData, ClassMetadataError)
        assert isinstance(self.failedUpdateSystemExtraData, ClassMetadataEvent)
        assert isinstance(self.failedUpdateSystemExtraData, ClassError)
        assert isinstance(self.failedUpdateSystemExtraData, ClassEvent)
        assert isinstance(self.failedUpdateSystemExtraData, Error)
        assert isinstance(self.failedUpdateSystemExtraData, Event)
        assert isinstance(self.failedUpdateSystemExtraData, MainClass)
        assert isinstance(self.failedUpdateSystemExtraData, Exception)

        assert self.failedUpdateSystemExtraData.id == 1
        assert self.failedUpdateSystemExtraData.metadataField == "description"
        assert self.failedUpdateSystemExtraData.modifiedKeys == ["description"]
        assert self.failedUpdateSystemExtraData.targetSystemName == "office-computer"
        assert self.failedUpdateSystemExtraData.targetSystemMachine == "AMD64"
        assert self.failedUpdateSystemExtraData.targetSystemComponentCount == 4
        assert self.failedUpdateSystemExtraData.targetId == 42
        assert self.failedUpdateSystemExtraData.targetClassUuid == "test-target-uuid-1234"
        assert self.failedUpdateSystemExtraData.targetClassName == "TestTarget"
        assert self.failedUpdateSystemExtraData.targetClassId == 10
        assert self.failedUpdateSystemExtraData.targetClassCode == 256
        assert self.failedUpdateSystemExtraData.eventType == "failedUpdateSystemExtraData"
        assert self.failedUpdateSystemExtraData.event == "failed update system extra data"
        assert self.failedUpdateSystemExtraData.classType == "FailedUpdateSystemExtraData"
        assert self.failedUpdateSystemExtraData.className == "FailedUpdateSystemExtraData"
        assert self.failedUpdateSystemExtraData.isConform == True

    def test_creation(self):
        defaultFailedUpdateSystemExtraData = FailedUpdateSystemExtraData()
        assert defaultFailedUpdateSystemExtraData.id == 0
        assert defaultFailedUpdateSystemExtraData.readOnly == True
        assert defaultFailedUpdateSystemExtraData.metadataField == "extraData"
        assert defaultFailedUpdateSystemExtraData.modifiedKeys == []
        assert defaultFailedUpdateSystemExtraData.targetSystemName == ""
        assert defaultFailedUpdateSystemExtraData.targetSystemMachine == ""
        assert defaultFailedUpdateSystemExtraData.targetSystemComponentCount == 0
        assert defaultFailedUpdateSystemExtraData.targetId == 0
        assert defaultFailedUpdateSystemExtraData.targetClassUuid == ""
        assert defaultFailedUpdateSystemExtraData.targetClassName == ""
        assert defaultFailedUpdateSystemExtraData.targetClassId == 0
        assert defaultFailedUpdateSystemExtraData.targetClassCode == 0
        assert defaultFailedUpdateSystemExtraData.eventType == "systemMetadataError"
        assert defaultFailedUpdateSystemExtraData.event == "failed update system extra data"
        assert defaultFailedUpdateSystemExtraData.eventCode == 500
        assert defaultFailedUpdateSystemExtraData.eventLevel == 2
        assert defaultFailedUpdateSystemExtraData.classType == "FailedUpdateSystemExtraData"
        assert defaultFailedUpdateSystemExtraData.className == "FailedUpdateSystemExtraData"
        assert defaultFailedUpdateSystemExtraData.isConform == True

        with self.assertRaises(FailedUpdateSystemExtraData):
            raise defaultFailedUpdateSystemExtraData
        with self.assertRaises(SystemMetadataError):
            raise defaultFailedUpdateSystemExtraData
        with self.assertRaises(SystemError):
            raise defaultFailedUpdateSystemExtraData
        with self.assertRaises(SystemEvent):
            raise defaultFailedUpdateSystemExtraData
        with self.assertRaises(ClassMetadataError):
            raise defaultFailedUpdateSystemExtraData
        with self.assertRaises(ClassMetadataEvent):
            raise defaultFailedUpdateSystemExtraData
        with self.assertRaises(ClassError):
            raise defaultFailedUpdateSystemExtraData
        with self.assertRaises(ClassEvent):
            raise defaultFailedUpdateSystemExtraData
        with self.assertRaises(Error):
            raise defaultFailedUpdateSystemExtraData
        with self.assertRaises(Event):
            raise defaultFailedUpdateSystemExtraData

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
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
                FailedUpdateSystemExtraData(**{attributeName: badValue})

    """init methods tests"""
    def test__init_from_dict__(self):
        validDict = self.failedUpdateSystemExtraData.to_dict()
        createdFailedUpdateSystemExtraData = FailedUpdateSystemExtraData.__init_from_dict__(validDict)
        assert isinstance(createdFailedUpdateSystemExtraData, FailedUpdateSystemExtraData)
        assert createdFailedUpdateSystemExtraData == self.failedUpdateSystemExtraData
        assert createdFailedUpdateSystemExtraData.checksum == validDict["checksum"]

        with self.assertRaises(TypeError):
            FailedUpdateSystemExtraData.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemExtraData.__init_from_dict__({"id": 1})

    def test__init_from_json__(self):
        createdFailedUpdateSystemExtraData = FailedUpdateSystemExtraData.__init_from_json__(self.failedUpdateSystemExtraData.to_json())
        assert isinstance(createdFailedUpdateSystemExtraData, FailedUpdateSystemExtraData)
        assert createdFailedUpdateSystemExtraData == self.failedUpdateSystemExtraData

        with self.assertRaises(TypeError):
            FailedUpdateSystemExtraData.__init_from_json__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemExtraData.__init_from_json__(json.dumps({"id": 1}))

    def test__init_from_bytes__(self):
        createdFailedUpdateSystemExtraData = FailedUpdateSystemExtraData.__init_from_bytes__(self.failedUpdateSystemExtraData.to_bytes())
        assert isinstance(createdFailedUpdateSystemExtraData, FailedUpdateSystemExtraData)
        assert createdFailedUpdateSystemExtraData == self.failedUpdateSystemExtraData

        with self.assertRaises(TypeError):
            FailedUpdateSystemExtraData.__init_from_bytes__(False)
        with self.assertRaises(KeyError):
            FailedUpdateSystemExtraData.__init_from_bytes__(json.dumps({"id": 1}).encode(BYTES_ENCODING))

    """properties tests"""
    def test_properties(self):
        for attributeName, newValue, badValue in [
            ("metadataField", "tags", 123),
            ("modifiedKeys", ["tags"], "bad_list"),
            ("targetSystemName", "new-computer", 123),
            ("targetSystemMachine", "arm64", 123),
            ("targetSystemComponentCount", 5, "bad_int"),
            ("targetId", 43, "bad_int"),
            ("targetClassUuid", "new-target-uuid", 123),
            ("targetClassName", "NewTarget", 123),
            ("targetClassId", 11, "bad_int"),
            ("targetClassCode", 257, "bad_int")
        ]:
            setattr(self.failedUpdateSystemExtraData, attributeName, newValue)
            assert getattr(self.failedUpdateSystemExtraData, attributeName) == newValue

            with self.assertRaises(TypeError):
                setattr(self.failedUpdateSystemExtraData, attributeName, badValue)
            assert getattr(self.failedUpdateSystemExtraData, attributeName) == newValue

            self.failedUpdateSystemExtraData.lock()
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemExtraData, attributeName, newValue)
            self.failedUpdateSystemExtraData.unlock()

    """check methods tests"""
    def test_check_attributes_conformity(self):
        assert self.failedUpdateSystemExtraData.check_attributes_conformity() == True

        for attributeName, badValue in [
            ("metadataField", 123),
            ("modifiedKeys", "bad_list"),
            ("targetSystemName", 123),
            ("targetSystemMachine", 123),
            ("targetSystemComponentCount", "bad_int"),
            ("targetId", "bad_int"),
            ("targetClassUuid", 123),
            ("targetClassName", 123),
            ("targetClassId", "bad_int"),
            ("targetClassCode", "bad_int")
        ]:
            value = getattr(self.failedUpdateSystemExtraData, attributeName)
            setattr(self.failedUpdateSystemExtraData, f"_{attributeName}", badValue)
            assert getattr(self.failedUpdateSystemExtraData, f"check_{attributeName}_conformity")() == False
            assert self.failedUpdateSystemExtraData.check_attributes_conformity() == False
            assert self.failedUpdateSystemExtraData.isConform == False
            assert str(self.failedUpdateSystemExtraData) == NOT_CONFORM_TEXT

            setattr(self.failedUpdateSystemExtraData, f"_{attributeName}", value)
            assert getattr(self.failedUpdateSystemExtraData, f"check_{attributeName}_conformity")() == True
            assert self.failedUpdateSystemExtraData.check_attributes_conformity() == True

    """set methods tests"""
    def test_set_target_from_instance(self):
        source = self.build_source()
        assert self.failedUpdateSystemExtraData.set_target_from_instance(source) == True
        assert self.failedUpdateSystemExtraData.targetId == 55
        assert self.failedUpdateSystemExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateSystemExtraData.targetClassName == source.className
        assert self.failedUpdateSystemExtraData.targetClassId == 12
        assert self.failedUpdateSystemExtraData.targetClassCode == 0x120
        assert self.failedUpdateSystemExtraData.targetSystemName == source.systemName
        assert self.failedUpdateSystemExtraData.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemExtraData.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystemExtraData.set_target_from_instance(badSource) == False
        assert self.failedUpdateSystemExtraData.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystemExtraData.set_target_from_instance(source) == False

        self.failedUpdateSystemExtraData.lock()
        assert self.failedUpdateSystemExtraData.set_target_from_instance(self.build_source()) == False

    def test_set_target_from_system(self):
        source = self.build_source()
        assert self.failedUpdateSystemExtraData.set_target_from_system(source) == True
        assert self.failedUpdateSystemExtraData.targetId == 55
        assert self.failedUpdateSystemExtraData.targetClassUuid == source.uuid
        assert self.failedUpdateSystemExtraData.targetClassName == source.className
        assert self.failedUpdateSystemExtraData.targetClassId == 12
        assert self.failedUpdateSystemExtraData.targetClassCode == 0x120
        assert self.failedUpdateSystemExtraData.targetSystemName == source.systemName
        assert self.failedUpdateSystemExtraData.targetSystemMachine == source.systemMachine
        assert self.failedUpdateSystemExtraData.targetSystemComponentCount == 1

        # only a system can be the target
        for badSource in [SystemComponent(), "not_a_system", None]:
            assert self.failedUpdateSystemExtraData.set_target_from_system(badSource) == False
        assert self.failedUpdateSystemExtraData.targetId == 55

        source._systemName = 123
        assert self.failedUpdateSystemExtraData.set_target_from_system(source) == False

        self.failedUpdateSystemExtraData.lock()
        assert self.failedUpdateSystemExtraData.set_target_from_system(self.build_source()) == False

    """update methods tests"""
    def test_update(self):
        assert self.failedUpdateSystemExtraData.update({
            "metadataField": "tags",
            "modifiedKeys": ["tags"],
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
        assert self.failedUpdateSystemExtraData.metadataField == "tags"
        assert self.failedUpdateSystemExtraData.modifiedKeys == ["tags"]
        assert self.failedUpdateSystemExtraData.targetSystemName == "new-computer"
        assert self.failedUpdateSystemExtraData.targetSystemMachine == "arm64"
        assert self.failedUpdateSystemExtraData.targetSystemComponentCount == 5
        assert self.failedUpdateSystemExtraData.targetId == 43
        assert self.failedUpdateSystemExtraData.targetClassUuid == "new-target-uuid"
        assert self.failedUpdateSystemExtraData.targetClassName == "NewTarget"
        assert self.failedUpdateSystemExtraData.targetClassId == 11
        assert self.failedUpdateSystemExtraData.targetClassCode == 257
        assert self.failedUpdateSystemExtraData.description == "updated"

        assert self.failedUpdateSystemExtraData.update({"unknownKey": 1}) == False
        assert self.failedUpdateSystemExtraData.update("not_a_dict") == False
        assert self.failedUpdateSystemExtraData.update({"readOnly": True}) == True
        assert self.failedUpdateSystemExtraData.update({"targetId": 99}) == False

    """trans type methods tests"""
    def test_to_dict(self):
        data = self.failedUpdateSystemExtraData.to_dict()
        assert data["metadataField"] == "description"
        assert data["modifiedKeys"] == ["description"]
        assert data["targetSystemName"] == "office-computer"
        assert data["targetSystemMachine"] == "AMD64"
        assert data["targetSystemComponentCount"] == 4
        assert data["targetId"] == 42
        assert data["targetClassUuid"] == "test-target-uuid-1234"
        assert data["targetClassName"] == "TestTarget"
        assert data["targetClassId"] == 10
        assert data["targetClassCode"] == 256
        assert data["checksum"] == self.failedUpdateSystemExtraData.checksum
        assert "checksum" not in self.failedUpdateSystemExtraData.to_dict(excludeChecksum=True).keys()

    def test_from_dict(self):
        target = FailedUpdateSystemExtraData(readOnly=False)
        assert target.from_dict(self.failedUpdateSystemExtraData.to_dict()) == True
        assert target == self.failedUpdateSystemExtraData

        checksum = target.checksum
        assert target.from_dict({}) == False
        assert target.from_dict("not_a_dict") == False
        assert target.checksum == checksum

        # the class was locked by the last value
        assert target.from_dict(self.failedUpdateSystemExtraData.to_dict() | {"readOnly": True}) == True
        assert target.from_dict(self.failedUpdateSystemExtraData.to_dict()) == False

    """base methods tests"""
    def test__str__(self):
        text = str(self.failedUpdateSystemExtraData)
        assert "metadataField: description" in text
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
        assert self.failedUpdateSystemExtraData.restore_identity({
            "uuid": "restored-uuid",
            "instantiationDatetimeIsoFormat": "2020-01-02T03:04:05+00:00",
            "lastModificationDatetimeIsoFormat": "2021-02-03T04:05:06+00:00"
        }) == True
        assert self.failedUpdateSystemExtraData.uuid == "restored-uuid"
        assert self.failedUpdateSystemExtraData.instantiationDatetimeIsoFormat == "2020-01-02T03:04:05+00:00"
        assert self.failedUpdateSystemExtraData.lastModificationDatetimeIsoFormat == "2021-02-03T04:05:06+00:00"

        checksum = self.failedUpdateSystemExtraData.checksum
        assert self.failedUpdateSystemExtraData.restore_identity({}) == False
        assert self.failedUpdateSystemExtraData.checksum == checksum

        with self.assertRaises(TypeError):
            self.failedUpdateSystemExtraData.restore_identity({"uuid": 42})
        with self.assertRaises(ValueError):
            self.failedUpdateSystemExtraData.restore_identity({"instantiationDatetimeIsoFormat": "not a date"})

    def test_clone_new_identity_same_content(self):
        with freeze_time("2026-02-02 12:00:00"):
            clone = self.failedUpdateSystemExtraData.clone()
            assert clone.uuid != self.failedUpdateSystemExtraData.uuid
            assert clone.instantiationDatetime == datetime.now(timezone.utc)

        original = self.failedUpdateSystemExtraData.to_dict(excludeChecksum=True)
        copied = clone.to_dict(excludeChecksum=True)

        for key in original.keys():
            if key != "uuid" and not key.startswith(("instantiation", "lastModification", "strInstantiation", "strLastModification")):
                assert copied[key] == original[key], key

    def test_unlock_updates_version_only_when_locked(self):
        lockedFailedUpdateSystemExtraData = self.build_failedUpdateSystemExtraData(readOnly=True)
        assert lockedFailedUpdateSystemExtraData.unlock() == True
        assert lockedFailedUpdateSystemExtraData.instanceVersion == 2
        assert lockedFailedUpdateSystemExtraData.unlock() == False
        assert lockedFailedUpdateSystemExtraData.instanceVersion == 2
