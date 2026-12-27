"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedResetEncryptedLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetEncryptedLogFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetEncryptedLogFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetEncryptedLogFileTimeToLive
    target = EncryptedLogFileTarget()
