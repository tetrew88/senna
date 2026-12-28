"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileReadOnlyError
    target = SecretKeyFileTarget()
    mothers = (FileReadOnlyError, SecretKeyFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyFileStateError",
        "event": "secret key file read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of secret key file read only error",
        "classDescription": "class contained all basic information/functinality of a secret key file read only error"
    }
