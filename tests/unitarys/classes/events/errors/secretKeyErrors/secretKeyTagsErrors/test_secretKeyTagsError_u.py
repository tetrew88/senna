"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyTagsErrors.secretKeyTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_secretKeyTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SecretKeyTagsError
    target = SecretKeyTarget()
    mothers = (ClassTagsError, SecretKeyError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "secretKeyTagsError",
        "event": "secret key tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of secret key tags error",
        "classDescription": "class contained all basic information/functinality of all secret key tags error of the core"
    }
