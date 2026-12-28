"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyPriorityError
    target = SecretKeyTarget()
    mothers = (SecretKeyStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "secretKeyStateError",
        "event": "secret key priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of secret key priority error",
        "classDescription": "class contained all basic information/functinality of a secret key priority error"
    }
