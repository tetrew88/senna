"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileLockedError
    target = EncryptedLogFileTarget()
