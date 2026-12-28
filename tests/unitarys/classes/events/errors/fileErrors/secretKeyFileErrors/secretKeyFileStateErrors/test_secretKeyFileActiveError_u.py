"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileActiveError
    target = SecretKeyFileTarget()
    mothers = (FileActiveError, SecretKeyFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyFileStateError",
        "event": "secret key file active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of secret key file active error",
        "classDescription": "class contained all basic information/functinality of a secret key file active error"
    }
