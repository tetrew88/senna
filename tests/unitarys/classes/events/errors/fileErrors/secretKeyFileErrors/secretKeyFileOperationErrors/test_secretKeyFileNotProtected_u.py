"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileNotProtected import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileNotProtected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileNotProtected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileNotProtected
    target = SecretKeyFileTarget()
    mothers = (SecretKeyFileOperationError,)
    defaultValues = {
        "fileAction": "protect",
        "eventType": "secretKeyFileOperationError",
        "event": "secret key file not protected",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of secret key file not protected error",
        "classDescription": "class contained all basic information/functinality of a secret key file not protected error"
    }
