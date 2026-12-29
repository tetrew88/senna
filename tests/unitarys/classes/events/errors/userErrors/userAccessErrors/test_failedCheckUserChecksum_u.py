"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.failedCheckUserChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckUserChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckUserChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckUserChecksum
    target = UserTarget()
    mothers = (UserAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "userAccessError",
        "event": "failed check user checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check user checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check user checksum error"
    }
