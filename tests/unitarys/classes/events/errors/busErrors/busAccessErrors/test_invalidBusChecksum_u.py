"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.invalidBusChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidBusChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidBusChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidBusChecksum
    target = BusTarget()
    mothers = (BusAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "busAccessError",
        "event": "invalid bus checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid bus checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid bus checksum error"
    }
