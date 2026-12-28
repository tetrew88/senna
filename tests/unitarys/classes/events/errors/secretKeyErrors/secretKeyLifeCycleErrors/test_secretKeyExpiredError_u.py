"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.secretKeyExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyExpiredError
    target = SecretKeyTarget()
    mothers = (SecretKeyLifeCycleError,)
    defaultValues = {
        "eventType": "secretKeyLifeCycleError",
        "event": "secret key expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of secret key expired error",
        "classDescription": "class contained all basic information/functinality of a secret key expired error"
    }
