"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyFileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyFileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyFileAttributeNotConform
    target = SecretKeyFileTarget()
    mothers = (FileAttributeNotConform, SecretKeyFileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "secretKeyFileError",
        "event": "secret key file attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of secret key file attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a secret key file attribute not conform error"
    }
