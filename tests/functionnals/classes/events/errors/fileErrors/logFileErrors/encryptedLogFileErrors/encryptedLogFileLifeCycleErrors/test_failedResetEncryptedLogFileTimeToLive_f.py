"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedResetEncryptedLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetEncryptedLogFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetEncryptedLogFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetEncryptedLogFileTimeToLive
    target = EncryptedLogFileTarget()
