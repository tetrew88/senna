"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyOperationErrors.secretKeyNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyNotFound
    target = SecretKeyTarget()
    mothers = (SecretKeyOperationError,)
    defaultValues = {
        "secretKeyAction": "search",
        "eventType": "secretKeyOperationError",
        "event": "secret key not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of secret key not found error",
        "classDescription": "class contained all basic information/functinality of a secret key not found error"
    }
