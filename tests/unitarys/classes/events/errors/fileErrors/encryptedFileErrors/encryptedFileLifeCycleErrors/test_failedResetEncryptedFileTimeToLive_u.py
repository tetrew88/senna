"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedResetEncryptedFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetEncryptedFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetEncryptedFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetEncryptedFileTimeToLive
    target = EncryptedFileTarget()
    mothers = (FailedResetFileTimeToLive, EncryptedFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedFileLifeCycleError",
        "event": "failed reset encrypted file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset encrypted file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset encrypted file time to live error"
    }
