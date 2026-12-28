"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileWriteErrors.invalidSecretKeyFileData import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidSecretKeyFileData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidSecretKeyFileData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidSecretKeyFileData
    target = SecretKeyFileTarget()
    mothers = (SecretKeyFileWriteError,)
    defaultValues = {
        "fileAction": "write",
        "eventType": "secretKeyFileWriteError",
        "event": "invalid secret key file data",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid secret key file data error",
        "classDescription": "class contained all basic information/functinality of an invalid secret key file data error"
    }
