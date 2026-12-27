"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileStateError
    target = EncryptedLogFileTarget()
