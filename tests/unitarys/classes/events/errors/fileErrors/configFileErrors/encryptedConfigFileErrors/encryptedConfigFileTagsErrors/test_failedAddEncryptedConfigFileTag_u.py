"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileTagsErrors.failedAddEncryptedConfigFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddEncryptedConfigFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddEncryptedConfigFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddEncryptedConfigFileTag
    target = EncryptedConfigFileTarget()
    mothers = (FailedAddEncryptedFileTag, FailedAddConfigFileTag, EncryptedConfigFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "encryptedConfigFileTagsError",
        "event": "failed add encrypted config file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add encrypted config file tag error",
        "classDescription": "class contained all basic information/functinality of a failed add encrypted config file tag error"
    }
