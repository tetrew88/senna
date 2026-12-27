"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileTagsErrors.failedRemoveEncryptedLogFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveEncryptedLogFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveEncryptedLogFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveEncryptedLogFileTag
    target = EncryptedLogFileTarget()
