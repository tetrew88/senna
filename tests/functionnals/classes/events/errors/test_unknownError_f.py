"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.unknownError import *

class Test_unknownError_f(unittest.TestCase):
    """
        functional testing class of the UnknownError

            test scenarios:
                1. UnknownError lifecycle (creation -> update -> treat -> untreat -> lock -> unlock)
                2. Exception raising & hierarchical catching behavior (UnknownError, UnknownEvent, Error, Event, Exception)
                3. Serialization & deserialization pipeline (dict -> json -> bytes -> instance)
                4. Data integrity & checksum verification across transfers
                5. Cloning, comparison (__eq__, __ne__) & diff tracking
    """

    def setUp(self):
        self.baseData = {
            "id": 401,
            "eventId": 8001,
            "eventType": "unknownError",
            "event": "Unrecognized critical error received",
            "subEvent": "unmappedErrorCode",
            "eventCode": 520,
            "eventLevel": 3,
            "processed": False,
            "readOnly": False,
            "classType": "UnknownError",
            "description": "Unknown error raised by dispatcher",
            "extraData": {"rawCode": 0xDEAD, "module": "core_dispatcher"},
            "classId": 50,
            "classLevel": 3,
            "classCode": 0x520,
            "className": "UnknownError",
            "isActive": True,
            "instanceVersion": 1,
            "classDescription": "Unknown error class",
            "tags": ["error", "unknown", "critical"],
            "sourceName": "error_dispatcher",
            "timeToLive": 600,
            "priority": 3
        }

    def test_scenario_unknown_error_lifecycle(self):
        with freeze_time("2026-01-01 10:00:00"):
            err = UnknownError(**self.baseData)
            assert err.isConform == True
            assert err.id == 401
            assert err.eventId == 8001
            assert err.processed == False

            assert err.treat() == True
            assert err.processed == True
            assert err.instanceVersion == 2

            assert err.untreat() == True
            assert err.processed == False
            assert err.instanceVersion == 3

        with freeze_time("2026-01-01 10:05:00"):
            assert err.update({
                "eventLevel": 3,
                "subEvent": "escalatedUnknownError",
                "processed": True
            }) == True
            assert err.eventLevel == 3
            assert err.subEvent == "escalatedUnknownError"
            assert err.processed == True

        assert err.lock() == True
        assert err.untreat() == False
        assert err.treat() == False
        assert err.update({"eventLevel": 1}) == False

        with self.assertRaises(PermissionError):
            err.processed = False

        assert err.unlock() == True
        assert err.untreat() == True
        assert err.processed == False

    def test_scenario_exception_raising_and_catching(self):
        err = UnknownError(**self.baseData)

        try:
            raise err
        except UnknownError as caughtError:
            assert caughtError.id == 401
            assert caughtError.eventId == 8001
            assert caughtError.event == "Unrecognized critical error received"
            assert caughtError.args == ("Unrecognized critical error received",)
            assert "event: Unrecognized critical error received" in str(caughtError)

        with self.assertRaises(UnknownEvent):
            raise err

        with self.assertRaises(Error):
            raise err

        with self.assertRaises(Event):
            raise err

        with self.assertRaises(Exception):
            raise err

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_serialization_pipeline(self):
        sourceErr = UnknownError(**self.baseData)

        exportedDict = sourceErr.to_dict()
        exportedJson = sourceErr.to_json()
        exportedBytes = sourceErr.to_bytes()

        fromDictErr = UnknownError.__init_from_dict__(exportedDict)
        fromJsonErr = UnknownError.__init_from_json__(exportedJson)
        fromBytesErr = UnknownError.__init_from_bytes__(exportedBytes)

        for reconstructed in (fromDictErr, fromJsonErr, fromBytesErr):
            assert isinstance(reconstructed, UnknownError)
            assert isinstance(reconstructed, UnknownEvent)
            assert isinstance(reconstructed, Error)
            assert isinstance(reconstructed, Event)
            assert reconstructed.isConform == True
            assert reconstructed.id == sourceErr.id
            assert reconstructed.eventId == sourceErr.eventId
            assert reconstructed.eventType == sourceErr.eventType
            assert reconstructed.event == sourceErr.event

        targetErr = UnknownError(readOnly=False)
        assert targetErr.from_bytes(exportedBytes) == True
        assert targetErr == sourceErr

    @freeze_time("2026-01-01 12:00:00")
    def test_scenario_checksum_integrity(self):
        err = UnknownError(**self.baseData)
        transmittedDict = err.to_dict()
        originalChecksum = transmittedDict["checksum"]

        receivedErr = UnknownError(readOnly=False)
        assert receivedErr.from_dict(transmittedDict) == True
        assert receivedErr.checksum == originalChecksum

        tamperedDict = transmittedDict.copy()
        tamperedDict["eventCode"] = 200
        tamperedErr = UnknownError(readOnly=False)
        assert tamperedErr.from_dict(tamperedDict) == True
        assert tamperedErr.checksum != originalChecksum

    def test_scenario_clone_and_diff_tracking(self):
        with freeze_time("2026-01-01 09:00:00"):
            original = UnknownError(**self.baseData)
            cloneErr = original.clone(readOnly=False)

            assert cloneErr.uuid != original.uuid
            assert cloneErr.id == original.id
            assert cloneErr != original

            cloneErr._uuid = original.uuid
            cloneErr._instantiationDatetime = original.instantiationDatetime
            cloneErr._lastModificationDatetime = original.lastModificationDatetime
            assert cloneErr == original
            assert original.diff(cloneErr) == {}

        with freeze_time("2026-01-01 09:10:00"):
            cloneErr.treat()
            cloneErr.eventCode = 500

            differences = original.diff(cloneErr)
            assert "processed" in differences
            assert differences["processed"] == {"old": False, "new": True}
            assert "eventCode" in differences
            assert differences["eventCode"] == {"old": 520, "new": 500}