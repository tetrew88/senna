"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.invalidRamChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidRamChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidRamChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidRamChecksum
    target = RamTarget()
    mothers = (InvalidSystemStockageChecksum, RamAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "ramAccessError",
        "event": "invalid ram checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid ram checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid ram checksum error"
    }
