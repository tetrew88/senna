"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileInactiveError
    target = EncryptedLogFileTarget()
