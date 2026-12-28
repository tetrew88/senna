"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileSerializationErrors.secretKeyFileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileSerializationError
    target = SecretKeyFileTarget()
    mothers = (FileSerializationError, SecretKeyFileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "secretKeyFileSerializationError",
        "event": "secret key file serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key file serialization error",
        "classDescription": "class contained all basic information/functinality of all secret key file serialization error of the core"
    }
