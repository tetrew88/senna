"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.failedCheckSecretKeyFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSecretKeyFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSecretKeyFileChecksum
    target = SecretKeyFileTarget()
    mothers = (FailedCheckFileChecksum, SecretKeyFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "secretKeyFileAccessError",
        "event": "failed check secret key file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key file checksum error"
    }
