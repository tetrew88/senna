"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyTagsErrors.failedAddSecretKeyTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddSecretKeyTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddSecretKeyTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddSecretKeyTag
    target = SecretKeyTarget()
    mothers = (SecretKeyTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "secretKeyTagsError",
        "event": "failed add secret key tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add secret key tag error",
        "classDescription": "class contained all basic information/functinality of a failed add secret key tag error"
    }
