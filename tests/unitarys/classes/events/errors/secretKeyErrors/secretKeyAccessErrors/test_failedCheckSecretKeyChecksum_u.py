"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.failedCheckSecretKeyChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSecretKeyChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSecretKeyChecksum
    target = SecretKeyTarget()
    mothers = (SecretKeyAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "secretKeyAccessError",
        "event": "failed check secret key checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key checksum error"
    }
