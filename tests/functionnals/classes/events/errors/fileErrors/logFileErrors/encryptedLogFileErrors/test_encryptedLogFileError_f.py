"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileError
    target = EncryptedLogFileTarget()
