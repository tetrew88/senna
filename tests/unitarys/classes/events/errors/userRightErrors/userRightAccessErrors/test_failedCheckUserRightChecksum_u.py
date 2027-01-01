"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.failedCheckUserRightChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckUserRightChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckUserRightChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckUserRightChecksum
    target = UserRightTarget()
    mothers = (UserRightAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "userRightAccessError",
        "event": "failed check user right checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check user right checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check user right checksum error"
    }
