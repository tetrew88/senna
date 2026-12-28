"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.failedCheckSennaProcessChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSennaProcessChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSennaProcessChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSennaProcessChecksum
    target = SennaProcessTarget()
    mothers = (FailedCheckProcessChecksum, SennaProcessAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "sennaProcessAccessError",
        "event": "failed check senna process checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check senna process checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check senna process checksum error"
    }
