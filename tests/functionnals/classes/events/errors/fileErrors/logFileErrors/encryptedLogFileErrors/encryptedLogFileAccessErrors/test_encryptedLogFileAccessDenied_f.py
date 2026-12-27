"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileAccessDenied
    target = EncryptedLogFileTarget()
