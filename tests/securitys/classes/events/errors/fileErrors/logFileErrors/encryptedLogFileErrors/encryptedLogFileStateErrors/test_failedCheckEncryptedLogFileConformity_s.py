"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.failedCheckEncryptedLogFileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedLogFileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedLogFileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedLogFileConformity
    target = EncryptedLogFileTarget()
