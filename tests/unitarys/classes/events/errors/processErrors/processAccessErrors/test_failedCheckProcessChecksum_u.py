"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.failedCheckProcessChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProcessChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProcessChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProcessChecksum
    target = ProcessTarget()
    mothers = (ProcessAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "processAccessError",
        "event": "failed check process checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check process checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check process checksum error"
    }
