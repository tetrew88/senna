"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileTagsErrors.failedAddSecretKeyFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddSecretKeyFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddSecretKeyFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddSecretKeyFileTag
    target = SecretKeyFileTarget()
    mothers = (FailedAddFileTag, SecretKeyFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "secretKeyFileTagsError",
        "event": "failed add secret key file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add secret key file tag error",
        "classDescription": "class contained all basic information/functinality of a failed add secret key file tag error"
    }
