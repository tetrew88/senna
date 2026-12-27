"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedUpdateEncryptedLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedLogFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedLogFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedLogFileTimeToLive
    target = EncryptedLogFileTarget()
    mothers = (FailedUpdateEncryptedFileTimeToLive, FailedUpdateLogFileTimeToLive, EncryptedLogFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedLogFileLifeCycleError",
        "event": "failed update encrypted log file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted log file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted log file time to live error"
    }
