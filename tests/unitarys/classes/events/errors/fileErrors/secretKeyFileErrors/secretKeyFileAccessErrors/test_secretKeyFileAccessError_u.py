"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileAccessError
    target = SecretKeyFileTarget()
    mothers = (FileAccessError, SecretKeyFileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "secretKeyFileAccessError",
        "event": "secret key file access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of secret key file access error",
        "classDescription": "class contained all basic information/functinality of all secret key file access error of the core"
    }
