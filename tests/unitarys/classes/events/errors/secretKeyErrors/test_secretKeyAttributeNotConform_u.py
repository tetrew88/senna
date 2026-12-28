"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyAttributeNotConform
    target = SecretKeyTarget()
    mothers = (ClassAttributeNotConform, SecretKeyError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "secretKeyError",
        "event": "secret key attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of secret key attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a secret key attribute not conform error"
    }
