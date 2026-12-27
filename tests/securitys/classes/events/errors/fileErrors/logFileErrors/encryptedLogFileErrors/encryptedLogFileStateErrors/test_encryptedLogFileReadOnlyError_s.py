"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileReadOnlyError
    target = EncryptedLogFileTarget()
