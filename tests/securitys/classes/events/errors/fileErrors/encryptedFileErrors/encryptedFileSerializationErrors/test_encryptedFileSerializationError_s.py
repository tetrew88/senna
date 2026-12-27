"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileSerializationErrors.encryptedFileSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileSerializationError
    target = EncryptedFileTarget()
