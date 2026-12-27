"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileTagsErrors.failedUpdateEncryptedConfigFileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedConfigFileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedConfigFileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedConfigFileTags
    target = EncryptedConfigFileTarget()
    mothers = (FailedUpdateEncryptedFileTags, FailedUpdateConfigFileTags, EncryptedConfigFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "encryptedConfigFileTagsError",
        "event": "failed update encrypted config file tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted config file tags error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted config file tags error"
    }
