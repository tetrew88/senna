"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileTagsErrors.encryptedLogFileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileTagsError
    target = EncryptedLogFileTarget()
