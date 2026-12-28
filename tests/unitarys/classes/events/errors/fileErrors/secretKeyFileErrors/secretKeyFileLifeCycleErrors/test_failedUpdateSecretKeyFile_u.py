"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedUpdateSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedUpdateFile, SecretKeyFileLifeCycleError)
    defaultValues = {
        "eventType": "secretKeyFileLifeCycleError",
        "event": "failed update secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key file error"
    }
