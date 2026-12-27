"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.encryptedLogFileInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileInformationError
    target = EncryptedLogFileTarget()
