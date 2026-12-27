"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileLifeCycleErrors.failedUpdateEncryptedFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEncryptedFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEncryptedFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEncryptedFileTimeToLive
    target = EncryptedFileTarget()
    mothers = (FailedUpdateFileTimeToLive, EncryptedFileLifeCycleError)
    defaultValues = {
        "eventType": "encryptedFileLifeCycleError",
        "event": "failed update encrypted file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update encrypted file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update encrypted file time to live error"
    }
