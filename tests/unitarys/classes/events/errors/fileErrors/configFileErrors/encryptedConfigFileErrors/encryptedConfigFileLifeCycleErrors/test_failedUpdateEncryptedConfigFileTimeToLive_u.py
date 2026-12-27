"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedUpdateEncryptedConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedConfigFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedConfigFileTimeToLive
    target = EncryptedConfigFileTarget()
    mothers = (FailedUpdateEncryptedFileTimeToLive, FailedUpdateConfigFileTimeToLive, EncryptedConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedConfigFileLifeCycleError",
        "event": "failed update encrypted config file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted config file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted config file time to live error"
    }
