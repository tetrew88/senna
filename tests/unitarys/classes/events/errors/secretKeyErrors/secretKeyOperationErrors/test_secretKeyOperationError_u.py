"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyOperationErrors.secretKeyOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyOperationError
    target = SecretKeyTarget()
    mothers = (SecretKeyOperationEvent, SecretKeyError)
    defaultValues = {
        "secretKeyAction": "",
        "eventType": "secretKeyOperationError",
        "event": "secret key operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key operation error",
        "classDescription": "class contained all basic information/functinality of all secret key operation error of the core"
    }
