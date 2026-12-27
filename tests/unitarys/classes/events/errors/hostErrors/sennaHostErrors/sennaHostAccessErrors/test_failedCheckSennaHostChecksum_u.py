"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAccessErrors.failedCheckSennaHostChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSennaHostChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSennaHostChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSennaHostChecksum
    target = SennaHostTarget()
    mothers = (FailedCheckHostChecksum, SennaHostAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "sennaHostAccessError",
        "event": "failed check senna host checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check senna host checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check senna host checksum error"
    }
