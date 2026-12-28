"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileUnlockedError
    target = SecretKeyFileTarget()
    mothers = (FileUnlockedError, SecretKeyFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyFileStateError",
        "event": "secret key file unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of secret key file unlocked error",
        "classDescription": "class contained all basic information/functinality of a secret key file unlocked error"
    }
