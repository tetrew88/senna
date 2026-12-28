"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileTagsErrors.secretKeyFileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileTagsError
    target = SecretKeyFileTarget()
    mothers = (FileTagsError, SecretKeyFileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "secretKeyFileTagsError",
        "event": "secret key file tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key file tags error",
        "classDescription": "class contained all basic information/functinality of all secret key file tags error of the core"
    }
