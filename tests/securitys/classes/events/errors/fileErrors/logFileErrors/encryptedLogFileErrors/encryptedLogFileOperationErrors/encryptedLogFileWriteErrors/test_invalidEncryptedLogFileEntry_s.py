"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileWriteErrors.invalidEncryptedLogFileEntry import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidEncryptedLogFileEntry_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidEncryptedLogFileEntry

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidEncryptedLogFileEntry
    target = EncryptedLogFileTarget()
