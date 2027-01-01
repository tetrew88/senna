"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.invalidUserRightChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidUserRightChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidUserRightChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidUserRightChecksum
    target = UserRightTarget()
    mothers = (UserRightAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "userRightAccessError",
        "event": "invalid user right checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid user right checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid user right checksum error"
    }
