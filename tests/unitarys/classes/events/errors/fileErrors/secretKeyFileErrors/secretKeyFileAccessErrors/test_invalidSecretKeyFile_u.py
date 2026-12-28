"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.invalidSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (SecretKeyFileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "secretKeyFileAccessError",
        "event": "invalid secret key file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid secret key file error",
        "classDescription": "class contained all basic information/functinality of an invalid secret key file error"
    }
