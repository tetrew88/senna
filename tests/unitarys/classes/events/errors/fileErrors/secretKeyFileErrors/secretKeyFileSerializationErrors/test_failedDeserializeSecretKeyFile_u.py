"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileSerializationErrors.failedDeserializeSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedDeserializeFile, SecretKeyFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "secretKeyFileSerializationError",
        "event": "failed deserialize secret key file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize secret key file error"
    }
