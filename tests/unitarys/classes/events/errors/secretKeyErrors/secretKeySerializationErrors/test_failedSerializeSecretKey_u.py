"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeySerializationErrors.failedSerializeSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeySerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "secretKeySerializationError",
        "event": "failed serialize secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize secret key error",
        "classDescription": "class contained all basic information/functinality of a failed serialize secret key error"
    }
