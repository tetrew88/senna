"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.invalidClassChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidClassChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidClassChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidClassChecksum
    target = MainClassTarget()
    mothers = (ClassAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "classAccessError",
        "event": "invalid class checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid class checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid class checksum error"
    }
