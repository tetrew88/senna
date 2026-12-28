"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyTagsErrors.failedRemoveSecretKeyTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveSecretKeyTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveSecretKeyTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveSecretKeyTag
    target = SecretKeyTarget()
    mothers = (SecretKeyTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "secretKeyTagsError",
        "event": "failed remove secret key tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove secret key tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove secret key tag error"
    }
