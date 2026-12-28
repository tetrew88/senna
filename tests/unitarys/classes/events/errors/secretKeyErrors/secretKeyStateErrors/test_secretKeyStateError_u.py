"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyStateError
    target = SecretKeyTarget()
    mothers = (ClassStateError, SecretKeyError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "secretKeyStateError",
        "event": "secret key state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key state error",
        "classDescription": "class contained all basic information/functinality of all secret key state error of the core"
    }
