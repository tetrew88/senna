"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileActiveError
    target = EncryptedLogFileTarget()
