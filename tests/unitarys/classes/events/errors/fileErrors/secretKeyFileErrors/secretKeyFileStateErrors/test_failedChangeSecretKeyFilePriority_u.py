"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedChangeSecretKeyFilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSecretKeyFilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSecretKeyFilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSecretKeyFilePriority
    target = SecretKeyFileTarget()
    mothers = (FailedChangeFilePriority, SecretKeyFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "secretKeyFileStateError",
        "event": "failed change secret key file priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change secret key file priority error",
        "classDescription": "class contained all basic information/functinality of a failed change secret key file priority error"
    }
