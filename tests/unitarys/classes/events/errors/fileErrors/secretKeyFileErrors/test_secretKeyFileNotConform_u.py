"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileNotConform
    target = SecretKeyFileTarget()
    mothers = (FileNotConform, SecretKeyFileError)
    defaultValues = {
        "eventType": "secretKeyFileError",
        "event": "secret key file not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of secret key file not conform error",
        "classDescription": "class contained all basic information/functinality of a secret key file not conform error"
    }
