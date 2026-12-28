"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyError
    target = SecretKeyTarget()
    mothers = (SecretKeyEvent, ClassError)
    defaultValues = {
        "eventType": "secretKeyError",
        "event": "secret key error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key error",
        "classDescription": "class contained all basic information/functinality of all secret key error of the core"
    }
