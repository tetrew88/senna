"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyOperationErrors.differentSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_differentSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DifferentSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DifferentSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyOperationError,)
    defaultValues = {
        "secretKeyAction": "compare",
        "eventType": "secretKeyOperationError",
        "event": "different secret key",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of different secret key error",
        "classDescription": "class contained all basic information/functinality of a different secret key error"
    }
