"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyTagsErrors.failedUpdateSecretKeyTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeyTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeyTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeyTags
    target = SecretKeyTarget()
    mothers = (SecretKeyTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "secretKeyTagsError",
        "event": "failed update secret key tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key tags error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key tags error"
    }
