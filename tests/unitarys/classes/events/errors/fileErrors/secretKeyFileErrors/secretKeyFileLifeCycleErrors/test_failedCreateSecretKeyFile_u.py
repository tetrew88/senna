"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedCreateSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedCreateFile, SecretKeyFileLifeCycleError)
    defaultValues = {
        "eventType": "secretKeyFileLifeCycleError",
        "event": "failed create secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed create secret key file error"
    }
