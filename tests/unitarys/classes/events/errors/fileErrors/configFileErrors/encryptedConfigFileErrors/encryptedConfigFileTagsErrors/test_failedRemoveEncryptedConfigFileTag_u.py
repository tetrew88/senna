"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileTagsErrors.failedRemoveEncryptedConfigFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveEncryptedConfigFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveEncryptedConfigFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveEncryptedConfigFileTag
    target = EncryptedConfigFileTarget()
    mothers = (FailedRemoveEncryptedFileTag, FailedRemoveConfigFileTag, EncryptedConfigFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "encryptedConfigFileTagsError",
        "event": "failed remove encrypted config file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove encrypted config file tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove encrypted config file tag error"
    }
