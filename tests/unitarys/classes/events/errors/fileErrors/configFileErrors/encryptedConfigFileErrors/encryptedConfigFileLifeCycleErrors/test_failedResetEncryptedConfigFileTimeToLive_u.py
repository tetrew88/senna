"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedResetEncryptedConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetEncryptedConfigFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetEncryptedConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetEncryptedConfigFileTimeToLive
    target = EncryptedConfigFileTarget()
    mothers = (FailedResetEncryptedFileTimeToLive, FailedResetConfigFileTimeToLive, EncryptedConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedConfigFileLifeCycleError",
        "event": "failed reset encrypted config file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset encrypted config file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset encrypted config file time to live error"
    }
