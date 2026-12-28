"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSecretKeyFileReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyFileReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSecretKeyFileReadability
    target = SecretKeyFileTarget()
    mothers = (FailedCheckFileReadability, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "secretKeyFileInformationError",
        "event": "failed check secret key file readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key file readability error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key file readability error"
    }
