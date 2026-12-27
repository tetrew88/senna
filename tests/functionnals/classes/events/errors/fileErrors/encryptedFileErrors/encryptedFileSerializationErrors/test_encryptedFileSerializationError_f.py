"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileSerializationErrors.encryptedFileSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileSerializationError
    target = EncryptedFileTarget()
