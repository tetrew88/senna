"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAccessErrors.invalidPlaceMonitorChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidPlaceMonitorChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidPlaceMonitorChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidPlaceMonitorChecksum
    target = PlaceMonitorTarget()
    mothers = (InvalidMonitorChecksum, PlaceMonitorAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "placeMonitorAccessError",
        "event": "invalid place monitor checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid place monitor checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid place monitor checksum error"
    }