"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileLifeCycleErrors.encryptedLogFileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileExpiredError
    target = EncryptedLogFileTarget()
