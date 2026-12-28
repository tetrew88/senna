"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileLockedError
    target = SecretKeyFileTarget()
    mothers = (FileLockedError, SecretKeyFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyFileStateError",
        "event": "secret key file locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of secret key file locked error",
        "classDescription": "class contained all basic information/functinality of a secret key file locked error"
    }
