"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileNotFound
    target = SecretKeyFileTarget()
    mothers = (FileNotFound, SecretKeyFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "secretKeyFileOperationError",
        "event": "secret key file not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of secret key file not found error",
        "classDescription": "class contained all basic information/functinality of a secret key file not found error"
    }
