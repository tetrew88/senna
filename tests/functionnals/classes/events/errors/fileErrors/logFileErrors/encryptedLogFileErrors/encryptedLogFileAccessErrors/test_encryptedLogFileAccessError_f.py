"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileAccessError
    target = EncryptedLogFileTarget()
