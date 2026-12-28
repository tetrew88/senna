"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileProtection import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSecretKeyFileProtection_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyFileProtection

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSecretKeyFileProtection
    target = SecretKeyFileTarget()
    mothers = (SecretKeyFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "secretKeyFileInformationError",
        "event": "failed check secret key file protection",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key file protection error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key file protection error"
    }
