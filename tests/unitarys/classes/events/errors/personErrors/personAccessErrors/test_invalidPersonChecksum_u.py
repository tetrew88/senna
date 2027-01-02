"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.invalidPersonChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidPersonChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidPersonChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidPersonChecksum
    target = PersonTarget()
    mothers = (PersonAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "personAccessError",
        "event": "invalid person checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid person checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid person checksum error"
    }
