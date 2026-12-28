"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyInactiveError
    target = SecretKeyTarget()
    mothers = (SecretKeyStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyStateError",
        "event": "secret key inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of secret key inactive error",
        "classDescription": "class contained all basic information/functinality of a secret key inactive error"
    }
