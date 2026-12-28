"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyOperationErrors.invalidSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyOperationError,)
    defaultValues = {
        "secretKeyAction": "check",
        "eventType": "secretKeyOperationError",
        "event": "invalid secret key",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid secret key error",
        "classDescription": "class contained all basic information/functinality of an invalid secret key error"
    }
