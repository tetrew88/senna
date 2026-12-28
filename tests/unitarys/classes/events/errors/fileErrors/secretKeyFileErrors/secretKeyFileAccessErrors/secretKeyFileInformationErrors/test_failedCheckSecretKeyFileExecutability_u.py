"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileExecutability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSecretKeyFileExecutability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyFileExecutability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSecretKeyFileExecutability
    target = SecretKeyFileTarget()
    mothers = (FailedCheckFileExecutability, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "secretKeyFileInformationError",
        "event": "failed check secret key file executability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key file executability error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key file executability error"
    }
