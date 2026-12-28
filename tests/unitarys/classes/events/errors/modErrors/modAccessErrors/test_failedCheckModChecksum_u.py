"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.failedCheckModChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckModChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckModChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckModChecksum
    target = ModTarget()
    mothers = (ModAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "modAccessError",
        "event": "failed check mod checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check mod checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check mod checksum error"
    }
