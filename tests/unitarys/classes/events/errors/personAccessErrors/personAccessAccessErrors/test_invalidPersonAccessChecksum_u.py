"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.invalidPersonAccessChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidPersonAccessChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidPersonAccessChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidPersonAccessChecksum
    target = PersonAccessTarget()
    mothers = (PersonAccessAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "personAccessAccessError",
        "event": "invalid person access checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid person access checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid person access checksum error"
    }
