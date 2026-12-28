"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.failedInspectSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedInspectFile, SecretKeyFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "secretKeyFileAccessError",
        "event": "failed inspect secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed inspect secret key file error"
    }
