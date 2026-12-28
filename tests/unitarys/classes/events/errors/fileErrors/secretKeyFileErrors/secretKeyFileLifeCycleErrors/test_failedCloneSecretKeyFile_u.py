"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedCloneSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedCloneFile, SecretKeyFileLifeCycleError)
    defaultValues = {
        "eventType": "secretKeyFileLifeCycleError",
        "event": "failed clone secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed clone secret key file error"
    }
