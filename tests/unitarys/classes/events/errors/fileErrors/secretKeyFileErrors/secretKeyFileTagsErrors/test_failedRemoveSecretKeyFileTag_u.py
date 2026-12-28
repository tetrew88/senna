"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileTagsErrors.failedRemoveSecretKeyFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveSecretKeyFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveSecretKeyFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveSecretKeyFileTag
    target = SecretKeyFileTarget()
    mothers = (FailedRemoveFileTag, SecretKeyFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "secretKeyFileTagsError",
        "event": "failed remove secret key file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove secret key file tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove secret key file tag error"
    }
