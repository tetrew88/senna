"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileTagsErrors.failedAddEncryptedLogFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddEncryptedLogFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddEncryptedLogFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddEncryptedLogFileTag
    target = EncryptedLogFileTarget()
