"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileError
    target = SecretKeyFileTarget()
    mothers = (SecretKeyFileEvent, FileError)
    defaultValues = {
        "eventType": "secretKeyFileError",
        "event": "secret key file error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of secret key file error",
        "classDescription": "class contained all basic information/functinality of all secret key file error of the core"
    }
