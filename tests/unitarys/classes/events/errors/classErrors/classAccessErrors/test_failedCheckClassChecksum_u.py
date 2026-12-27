"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.failedCheckClassChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckClassChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckClassChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckClassChecksum
    target = MainClassTarget()
    mothers = (ClassAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "classAccessError",
        "event": "failed check class checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check class checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check class checksum error"
    }
