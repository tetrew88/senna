"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.invalidPlaceChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidPlaceChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidPlaceChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidPlaceChecksum
    target = PlaceTarget()
    mothers = (PlaceAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "placeAccessError",
        "event": "invalid place checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid place checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid place checksum error"
    }