"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileStateError
    target = SecretKeyFileTarget()
    mothers = (FileStateError, SecretKeyFileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "secretKeyFileStateError",
        "event": "secret key file state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file state error",
        "classDescription": "class contained all basic information/functinality of all secret key file state error of the core"
    }
