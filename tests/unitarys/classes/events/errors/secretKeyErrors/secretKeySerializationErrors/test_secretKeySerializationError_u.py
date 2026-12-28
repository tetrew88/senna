"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeySerializationErrors.secretKeySerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeySerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeySerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeySerializationError
    target = SecretKeyTarget()
    mothers = (ClassSerializationError, SecretKeyError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "secretKeySerializationError",
        "event": "secret key serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key serialization error",
        "classDescription": "class contained all basic information/functinality of all secret key serialization error of the core"
    }
