"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileSerializationErrors.encryptedLogFileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileSerializationError
    target = EncryptedLogFileTarget()
