"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileActiveError
    target = EncryptedLogFileTarget()
