"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.encryptedLogFileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileExpiredError
    target = EncryptedLogFileTarget()
