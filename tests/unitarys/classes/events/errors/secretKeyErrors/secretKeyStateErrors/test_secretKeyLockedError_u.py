"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyLockedError
    target = SecretKeyTarget()
    mothers = (SecretKeyStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyStateError",
        "event": "secret key locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of secret key locked error",
        "classDescription": "class contained all basic information/functinality of a secret key locked error"
    }
