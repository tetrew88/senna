"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileTagsErrors.failedUpdateSecretKeyFileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeyFileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeyFileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeyFileTags
    target = SecretKeyFileTarget()
    mothers = (FailedUpdateFileTags, SecretKeyFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "secretKeyFileTagsError",
        "event": "failed update secret key file tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key file tags error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key file tags error"
    }
