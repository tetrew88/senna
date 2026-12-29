"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.invalidUserChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidUserChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidUserChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidUserChecksum
    target = UserTarget()
    mothers = (UserAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "userAccessError",
        "event": "invalid user checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid user checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid user checksum error"
    }
