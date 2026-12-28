"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileInformationErrors.failedCheckSecretKeyFileWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSecretKeyFileWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSecretKeyFileWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSecretKeyFileWritability
    target = SecretKeyFileTarget()
    mothers = (FailedCheckFileWritability, SecretKeyFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "secretKeyFileInformationError",
        "event": "failed check secret key file writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check secret key file writability error",
        "classDescription": "class contained all basic information/functinality of a failed check secret key file writability error"
    }
