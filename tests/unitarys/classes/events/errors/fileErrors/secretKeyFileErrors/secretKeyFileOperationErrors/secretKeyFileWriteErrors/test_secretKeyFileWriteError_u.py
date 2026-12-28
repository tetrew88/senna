"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileWriteErrors.secretKeyFileWriteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileWriteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileWriteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileWriteError
    target = SecretKeyFileTarget()
    mothers = (FileWriteError, SecretKeyFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "secretKeyFileWriteError",
        "event": "secret key file write error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key file write error",
        "classDescription": "class contained all basic information/functinality of all secret key file write error of the core"
    }
