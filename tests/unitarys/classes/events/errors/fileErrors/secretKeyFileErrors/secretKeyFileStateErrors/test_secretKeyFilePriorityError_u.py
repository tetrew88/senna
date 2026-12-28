"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.secretKeyFilePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFilePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFilePriorityError
    target = SecretKeyFileTarget()
    mothers = (FilePriorityError, SecretKeyFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "secretKeyFileStateError",
        "event": "secret key file priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of secret key file priority error",
        "classDescription": "class contained all basic information/functinality of a secret key file priority error"
    }
