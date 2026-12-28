"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyReadOnlyError
    target = SecretKeyTarget()
    mothers = (SecretKeyStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyStateError",
        "event": "secret key read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of secret key read only error",
        "classDescription": "class contained all basic information/functinality of a secret key read only error"
    }
