"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileOperationError
    target = SecretKeyFileTarget()
    mothers = (FileOperationError, SecretKeyFileError)
    defaultValues = {
        "fileAction": "",
        "eventType": "secretKeyFileOperationError",
        "event": "secret key file operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file operation error",
        "classDescription": "class contained all basic information/functinality of all secret key file operation error of the core"
    }
