"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedChangeSecretKeyPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSecretKeyPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSecretKeyPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSecretKeyPriority
    target = SecretKeyTarget()
    mothers = (SecretKeyStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "secretKeyStateError",
        "event": "failed change secret key priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change secret key priority error",
        "classDescription": "class contained all basic information/functinality of a failed change secret key priority error"
    }
