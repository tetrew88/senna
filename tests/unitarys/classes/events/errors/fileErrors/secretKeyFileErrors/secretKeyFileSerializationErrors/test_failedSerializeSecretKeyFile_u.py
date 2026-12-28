"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileSerializationErrors.failedSerializeSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedSerializeFile, SecretKeyFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "secretKeyFileSerializationError",
        "event": "failed serialize secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed serialize secret key file error"
    }
