"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedResetEncryptedLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetEncryptedLogFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetEncryptedLogFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetEncryptedLogFileTimeToLive
    target = EncryptedLogFileTarget()
    mothers = (FailedResetEncryptedFileTimeToLive, FailedResetLogFileTimeToLive, EncryptedLogFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedLogFileLifeCycleError",
        "event": "failed reset encrypted log file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset encrypted log file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset encrypted log file time to live error"
    }
