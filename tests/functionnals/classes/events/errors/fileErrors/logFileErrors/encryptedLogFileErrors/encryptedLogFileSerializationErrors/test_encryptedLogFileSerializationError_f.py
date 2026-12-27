"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileSerializationErrors.encryptedLogFileSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileSerializationError
    target = EncryptedLogFileTarget()
