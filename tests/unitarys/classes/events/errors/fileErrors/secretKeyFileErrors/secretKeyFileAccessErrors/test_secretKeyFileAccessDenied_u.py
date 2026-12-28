"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.secretKeyFileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileAccessDenied
    target = SecretKeyFileTarget()
    mothers = (FileAccessDenied, SecretKeyFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "secretKeyFileAccessError",
        "event": "secret key file access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of secret key file access denied error",
        "classDescription": "class contained all basic information/functinality of a secret key file access denied error"
    }
