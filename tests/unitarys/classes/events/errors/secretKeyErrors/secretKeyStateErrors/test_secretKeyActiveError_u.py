"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyActiveError
    target = SecretKeyTarget()
    mothers = (SecretKeyStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyStateError",
        "event": "secret key active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of secret key active error",
        "classDescription": "class contained all basic information/functinality of a secret key active error"
    }
