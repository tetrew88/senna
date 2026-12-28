"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileAlreadyExists
    target = SecretKeyFileTarget()
    mothers = (FileAlreadyExists, SecretKeyFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "secretKeyFileOperationError",
        "event": "secret key file already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of secret key file already exists error",
        "classDescription": "class contained all basic information/functinality of a secret key file already exists error"
    }
