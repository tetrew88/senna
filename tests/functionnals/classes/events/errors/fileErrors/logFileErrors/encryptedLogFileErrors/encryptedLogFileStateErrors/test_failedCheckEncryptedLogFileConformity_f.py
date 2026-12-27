"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedCheckEncryptedLogFileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedLogFileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedLogFileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEncryptedLogFileConformity
    target = EncryptedLogFileTarget()
