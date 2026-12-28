"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileInactiveError
    target = SecretKeyFileTarget()
    mothers = (FileInactiveError, SecretKeyFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyFileStateError",
        "event": "secret key file inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of secret key file inactive error",
        "classDescription": "class contained all basic information/functinality of a secret key file inactive error"
    }
