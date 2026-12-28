"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.secretKeyLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyLifeCycleError
    target = SecretKeyTarget()
    mothers = (ClassLifeCycleError, SecretKeyError)
    defaultValues = {
        "eventType": "secretKeyLifeCycleError",
        "event": "secret key life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key life cycle error",
        "classDescription": "class contained all basic information/functinality of all secret key life cycle error of the core"
    }
