"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyNotConform
    target = SecretKeyTarget()
    mothers = (ClassNotConform, SecretKeyError)
    defaultValues = {
        "eventType": "secretKeyError",
        "event": "secret key not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of secret key not conform error",
        "classDescription": "class contained all basic information/functinality of a secret key not conform error"
    }
