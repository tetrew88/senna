"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileReadOnlyError
    target = EncryptedLogFileTarget()
