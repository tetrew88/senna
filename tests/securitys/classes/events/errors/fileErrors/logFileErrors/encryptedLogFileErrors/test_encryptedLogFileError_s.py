"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileError
    target = EncryptedLogFileTarget()
