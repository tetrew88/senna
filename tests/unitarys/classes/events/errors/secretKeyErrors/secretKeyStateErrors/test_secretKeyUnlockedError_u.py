"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyUnlockedError
    target = SecretKeyTarget()
    mothers = (SecretKeyStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyStateError",
        "event": "secret key unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of secret key unlocked error",
        "classDescription": "class contained all basic information/functinality of a secret key unlocked error"
    }
