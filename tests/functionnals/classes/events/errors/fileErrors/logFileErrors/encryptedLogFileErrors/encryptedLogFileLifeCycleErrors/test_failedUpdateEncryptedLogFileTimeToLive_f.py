"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.failedUpdateEncryptedLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedLogFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedLogFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedLogFileTimeToLive
    target = EncryptedLogFileTarget()
