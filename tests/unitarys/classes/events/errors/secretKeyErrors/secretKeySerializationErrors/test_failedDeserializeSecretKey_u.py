"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeySerializationErrors.failedDeserializeSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeySerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "secretKeySerializationError",
        "event": "failed deserialize secret key",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize secret key error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize secret key error"
    }
